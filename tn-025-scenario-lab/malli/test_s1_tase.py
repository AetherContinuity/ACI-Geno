# test_s1_tase.py
import unittest
from datetime import datetime, timedelta, timezone
from s1_tase import Parametrit, aja, aja_tunti, tee_skenaario, tunneiksi

ALOITUS = datetime(2025, 1, 1, tzinfo=timezone.utc)

def tee_sarja(kylmia=2190):
    return [{
        "aika_utc": (ALOITUS + timedelta(hours=i)).isoformat(),
        "lampotila_c": -3.0 if i < kylmia else 20.0,
        "hinta_eur_mwh": 50.0,
    } for i in range(8760)]

def tee_tila(lng=25020.0):
    return {"lng": lng, "loppui": None, "kayntitunnit": 0.0,
            "perus_a": 0.0, "perus_b": 0.0}

def tee_tunti(lampotila, hinta, siirtyma=0):
    return {"aika_utc": ALOITUS + timedelta(hours=siirtyma),
            "lampotila_c": lampotila, "hinta_eur_mwh": hinta}

class TaseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sarja = tee_sarja()
        cls.s0, cls.y0 = aja(Parametrit(), cls.sarja)

    def test_kalibrointi(self):
        energia = sum(r["kysynta_mw"] for r in self.s0) / 1000.0
        huippu = max(r["kysynta_mw"] for r in self.s0)
        self.assertAlmostEqual(energia, 1015.6, delta=1015.6 * 0.001)
        self.assertEqual(self.y0["kalibrointi"]["q0_mw"], 35.0)
        self.assertAlmostEqual(self.y0["lampo_huippu_mw"], huippu)
        self.assertGreater(huippu, 300.0)
        self.assertTrue(self.y0["huippu_ylittaa_kapasiteetin"])
        perus = self.y0["kuopion_peruskuorma"]
        self.assertAlmostEqual(perus["vuosi_gwh"], 606.7, delta=1e-6)
        self.assertAlmostEqual(
            self.y0["nettosahko_gwh"],
            self.y0["nettosahko_uudet_gwh"] - 606.7, delta=1e-6)

    def test_lampotase_joka_tunti(self):
        for r in self.s0:
            self.assertAlmostEqual(
                r["kysynta_mw"],
                r["tuotanto_mw"] - r["hylatty_mw"] + r["vaje_mw"],
                delta=1e-6)

    def test_s0_ei_vajetta(self):
        self.assertEqual(self.y0["vajetunnit"], 0)
        self.assertAlmostEqual(self.y0["vaje_gwh"], 0.0, delta=1e-9)

    def test_s1c_hylkaa_lampoa_kesalla(self):
        tul, y = aja(tee_skenaario("S1c"), self.sarja)
        self.assertGreater(y["hylatty_lampo_gwh"], 0.0)
        self.assertTrue(any(
            datetime.fromisoformat(r["aika_utc"]).month == 7
            and r["hylatty_mw"] > 0.0 for r in tul))

    def test_lng_ei_negatiivinen_ja_moottori_pysahtyy(self):
        p = tee_skenaario("S1a")
        p.ve2_kynnys = 0.0
        p.lng_rekat_h = 0.0  # Säilytetään alkuperäinen varaston tyhjennystesti.
        tul, y = aja(p, self.sarja)
        self.assertTrue(all(r["lng_mwh"] >= 0.0 for r in tul))
        self.assertIsNotNone(y["kaasumoottori"]["lng_loppumishetki_utc"])
        loppu = next(i for i, r in enumerate(tul) if r["lng_mwh"] == 0.0)
        self.assertTrue(all(r["ve2_sahko_mwh"] == 0.0
                            for r in tul[loppu + 1:]))
        self.assertAlmostEqual(y["kaasumoottori"]["kayntitunnit"],
                               25020.0 / 490.0, delta=1e-9)

    def test_leuto_vuosi_toimii_ja_q0_energiaraja_nostaa_virheen(self):
        _, y = aja(Parametrit(), tee_sarja(kylmia=4380))
        self.assertEqual(y["kalibrointi"]["q0_mw"], 35.0)
        self.assertFalse(y["huippu_ylittaa_kapasiteetin"])
        with self.assertRaises(ValueError):
            aja(Parametrit(q0_mw=200.0), self.sarja)

    def test_vartit_aggregoidaan_keskiarvona(self):
        rivit = [{
            "aika_utc": (ALOITUS + timedelta(minutes=15 * i)).isoformat(),
            "lampotila_c": float(i), "hinta_eur_mwh": float(10 * i),
        } for i in range(4)]
        tunnit = tunneiksi(rivit)
        self.assertEqual(len(tunnit), 1)
        self.assertEqual(tunnit[0]["lampotila_c"], 1.5)
        self.assertEqual(tunnit[0]["hinta_eur_mwh"], 15.0)

class KasinLasketutTunnit(unittest.TestCase):
    def test_s0_miinus_20_ja_hinta_50(self):
        # Käsin: x=17-(-20)=37 °C, q=35+2*37=109 MW.
        # Pitkalahti=3,5 MW; sähkökattila ei käy, koska 50>20;
        # CHP=min(250,109-3,5)=105,5 MW ja varakattilat=0.
        # CHP-sähkö=105,5*0,199=20,9945 MWh.
        r = aja_tunti(tee_skenaario("S0"), 35.0, 2.0, tee_tila(),
                      tee_tunti(-20.0, 50.0))
        self.assertEqual(r["lampo_mw"], {
            "pitkalahti": 3.5, "pienydinvoimala": 0.0, "volaghy": 0.0,
            "datakeskus": 0.0, "sahkokattila": 0.0, "chp": 105.5,
            "varakattilat": 0.0})
        self.assertAlmostEqual(r["chp_sahko_mwh"], 20.9945)

    def test_s1c_plus_15_ja_hinta_10(self):
        # Käsin: q=35 MW ja Volaghy=640000/8760=73,05936073 MW.
        # Ennen sähkökattilaa: 3,5+35+73,05936073+100=211,55936073 MW.
        # Hylätty=211,55936073-35=176,55936073 MW. Kattilalle ei jää
        # lämpötarvetta, joten sen teho ja sähkökuorma ovat 0.
        r = aja_tunti(tee_skenaario("S1c"), 35.0, 0.0, tee_tila(),
                      tee_tunti(15.0, 10.0))
        odotettu = 3.5 + 35.0 + 640000.0 / 8760.0 + 100.0 - 35.0
        self.assertAlmostEqual(r["hylatty_mw"], odotettu)
        self.assertEqual(r["lampo_mw"]["sahkokattila"], 0.0)
        self.assertEqual(r["sahkokattila_kuorma_mwh"], 0.0)
        # Lämpöpumput: 100 MW / 3,0 = 33,333... MWh tunnissa.
        self.assertAlmostEqual(r["dc_lampopumput_kuorma_mwh"], 100.0 / 3.0)

    def test_lng_300_mwh_ilman_rekkoja_kaksi_tuntia(self):
        # Käsin: 200>=100 €/MWh, joten moottori yrittää käynnistyä.
        # Täydennys=0. Ensimmäinen käyntiaika=min(1,300/490)=300/490 h;
        # kulutus=490*(300/490)=300 MWh, joten varasto on nolla.
        # Toisella tunnilla polttoainetta ei ole: käynti ja sähkö ovat 0.
        p = tee_skenaario("S1a")
        p.lng_rekat_h = 0.0
        tila = tee_tila(300.0)
        eka = aja_tunti(p, 35.0, 0.0, tila, tee_tunti(20.0, 200.0))
        toka = aja_tunti(p, 35.0, 0.0, tila, tee_tunti(20.0, 200.0, 1))
        self.assertAlmostEqual(eka["ve2_kaynti_h"], 300.0 / 490.0)
        self.assertAlmostEqual(eka["ve2_sahko_mwh"], 200.0 * 300.0 / 490.0)
        self.assertEqual(eka["lng_mwh"], 0.0)
        self.assertEqual(toka["ve2_kaynti_h"], 0.0)
        self.assertEqual(toka["ve2_sahko_mwh"], 0.0)

if __name__ == "__main__":
    unittest.main()
