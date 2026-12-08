# K-PÄÄTÖS — poikkeama 11: tulokset

**8.12.2026** · [poikkeama 11](K-PAATOS-poikkeama-11.md), lukittu yhdistämällä #80 ennen ajoa · ajo `k_paatos/v11.py` (main 582eb43) · tulokset `k_paatos/tulokset/k-paatos-p11.json` · parametrien SHA256 `52dad1ea…28e9`

**Herkkyysajo, ei lukittu tulos.** 288 yhdistelmää × 4 solmutilaa. Menetelmä A.

## 1. Fyysinen varmuus

Lämpövajetta ja öljylämpöä ei ole yhdessäkään tilassa. Kaikki linkit ovat fyysisesti valinnaisia: KE:n oma kalusto (HP3, hakekattila, moottorit, varasto) kattaa kysynnän ilman kumpaakin solmua.

## 2. Pudotuksen hinta KE:lle (M€/v, positiivinen = KE:n kustannus nousee)

| VolagHyn lämmön hinta | Hankeyhtiö pois | VolagHy pois | Molemmat pois |
|---|---|---|---|
| 5 €/MWh | −0,1…+1,7 | +10,9…+31,3 | +12,0…+33,8 |
| 15 €/MWh | −0,1…+1,7 | +4,8…+25,3 | +5,9…+27,7 |
| 25 €/MWh | −0,1…+1,7 | −1,3…+19,2 | −0,2…+21,6 |

## 3. Havainnot

1. **VolagHy on ekosysteemin painavin solmu.** Se toimittaa noin 608 GWh/v, eli noin 60 % KE:n lämmöstä. Sen poisjäänti maksaa KE:lle 5–31 M€/v, jos lämpö on halpaa (5–15 €/MWh). Fyysisesti linkki on valinnainen, mutta taloudellisesti KE tulee siitä riippuvaiseksi. Riippuvuuden hinta on se, mitä KE menettää, jos VolagHy lopettaa.
2. **Hankeyhtiö on kevyt solmu.** Sen poisjäänti maksaa KE:lle enintään 1,7 M€/v. KE:n kannalta se on matalan riskin linkki.
3. **VolagHy kilpailee hankeyhtiön kanssa, ja hankeyhtiö häviää.** Kun VolagHy on mukana, hankeyhtiöltä jää ottamatta 11–45 GWh/v, eli 37–48 % sen lämmöstä, ja lämpötulo pienenee samassa suhteessa. Mallissa VolagHyn lämpö otetaan vastaan ennen hankeyhtiön lämpöä (`v04.simulate`: ulkoinen lämpö ennen PtX:ää). Tämä järjestys on koodin oletus, ei sopimus, ja se kallistaa tulosta hankeyhtiötä vastaan.
4. **Kesällä lämpöä on jo liikaa.** VolagHyltä jää ottamatta 34 GWh/v samaan aikaan, kun hankeyhtiö menettää 11–45 GWh/v. Lämmön ylitarjonta kesällä on ekosysteemin rajoite, ei putkien.

## 4. Mitä tämä tarkoittaa

- Ekosysteemin riski KE:lle ei ole fyysinen vaan taloudellinen riippuvuus VolagHystä. Jos KE suunnittelee lämmön hinnan VolagHyn varaan, VolagHyn lopettaminen nostaa kustannusta kymmeniä miljoonia vuodessa. Kalustoa ei pidä purkaa VolagHyn takia, ja sopimukseen tarvitaan pituus ja irtautumisehdot.
- Hankeyhtiön ja VolagHyn kesken pitää sopia, kumpi saa kesällä toimittaa lämpöä. Muuten hankeyhtiön lämpötulo on epävarma. Vaihtoehtoja ovat kausivarasto, kesäkuorman lisääminen tai se, että hankeyhtiö ajaa vähemmän kesällä.
- CO₂- ja sähköverkkolinkin pudotukset osuvat hankeyhtiöön (ennakkokirjaus § 3). CO₂:lle hankeyhtiö tarvitsee toisen lähteen, esimerkiksi Gasumin biokaasulaitoksen tai ostetun CO₂:n.

## 5. Rajaukset

VolagHyn lämpö on vakioteho ympäri vuoden, mikä yliarvioi kesän kilpailua, jos VolagHy joustaa. Ulkoisen lämmön vastaanottojärjestys on koodin oletus. Pudotus kestää koko vuoden. Varaston tasetta ei seurata.
