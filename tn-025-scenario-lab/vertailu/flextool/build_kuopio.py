"""Rakentaa Kuopio 2024 -FlexTool-tietokannan TN-025-mallin syötteistä (vertailuajo).

EI OSA MALLIA eikä vakiokirjaston piirissä: ajetaan erillisessä FlexTool-ympäristössä (pip install flextool==4.8.0,
tuo spinedb_api:n). Käyttö: python build_kuopio.py <tyhjä_flextool.sqlite> <tulos.sqlite>
Tyhjä tietokanta: python -m flextool.cli.cmd_extensions new <tyhjä_flextool.sqlite>
"""
import sys, shutil
from pathlib import Path
MALLI = Path(__file__).resolve().parents[2] / "malli"
sys.path.insert(0, str(MALLI)); sys.path.insert(0, str(MALLI / "../parametrit"))
from demand.temperature_demand import calibrate_demand, calculate_demand
from run_buffer_2024 import FMI, SPOT, read_spot
from test_s1_annual_integration import read_fmi_inputs
from resolveri import Registry
from saantely import Saantely
from spinedb_api import DatabaseMapping, Map, Array, to_database

reg, sa = Registry(), Saantely()
yi = read_fmi_inputs(FMI); year = calculate_demand(yi, calibrate_demand(yi)); spot = read_spot(SPOT, year)
adder = sa.sahkokattila_lisa([p.step.start_utc for p in year], verkko_talviarkipaiva_eur_mwh=reg.get("grid_energy_fee_eur_mwh", "high"),
                             verkko_muu_eur_mwh=reg.get("grid_energy_fee_eur_mwh", "low"))
N = len(year); T = [f"t{i+1:04d}" for i in range(N)]
from s1_annual_buffer import HAAPANIEMI_POWER_TO_HEAT_2024 as R
oil_fuel_price = reg.get("lfo_eur_mwh_2024") + reg.get("eua_eur_t_2024") * reg.get("lfo_co2_t_per_mwh")
SIZES = [0.8, 2.5, 6, 12.5, 30]
SMR_MW = 95.0                      # 2 × LDR-50, verkko-osuus 0,95 (kuten run_buffer_2024 --smr 95)
PTX_PRICES = [60, 100, 140, 200]   # €/MWh CH4, herkkyys: tuotteen hinta on rekisterissä avoin [?]
# Liikenteen RFNBO-arvo Suomessa (laki 446/2007, 11 § 1 mom 3 k, muutos 841/2024): vähimmäisosuusvelvoitteen
# seuraamusmaksu 0,055 €/MJ = 198 €/MWh. 255 = maakaasu 2024 (57,44) + 198. 450 = jos jakelu-, lisä- ja
# vähimmäisosuusvelvoitteen maksut (0,04 + 0,03 + 0,055 €/MJ) kertyvät samasta vajeesta [H].
PTX_PRICES_LIIKENNE = [255, 450]
# VolagHy: hukkalämpö 640 GWh/v tasaisena tehona (rekisteri, S), hinta-arvaus 15 €/MWh (5–25) [H]
VH_MW = reg.get("volaghy_heat_mwh") / N
VH_PRICES = {"vh5": reg.get("volaghy_heat_price_guess_eur_mwh", "low"), "vh15": reg.get("volaghy_heat_price_guess_eur_mwh"),
             "vh25": reg.get("volaghy_heat_price_guess_eur_mwh", "high")}
PTX_EL_MW = reg.get("satama_electrolysis_mw")
PTX_CH4 = reg.get("ptx_chain_eff_ch4_per_el")
PTX_HEAT = reg.get("methanation_heat_per_el")
# Oma käyttö: e-metaani korvaa maakaasun päästöoikeuksineen (RFNBO nollataan päästökaupassa, säädösrekisteri rfnbo_ets_nollaus)
CH4_OWN_USE = reg.get("natural_gas_eur_mwh_2024") + reg.get("eua_eur_t_2024") * reg.get("natural_gas_co2_t_per_mwh")

out = Path(sys.argv[2]); shutil.copy(sys.argv[1], out)
db = DatabaseMapping(f"sqlite:///{out}")

def ent(cls, name=None, byname=None):
    if byname: db.add_entity(entity_class_name=cls, entity_byname=byname)
    else: db.add_entity(entity_class_name=cls, name=name)

def pv(alt, cls, byname, param, value):
    v, t = to_database(value)
    db.add_parameter_value(entity_class_name=cls, entity_byname=byname if isinstance(byname, tuple) else (byname,),
                           parameter_definition_name=param, alternative_name=alt, value=v, type=t)

def active(alt, cls, byname):
    db.add_entity_alternative(entity_class_name=cls, entity_byname=byname if isinstance(byname, tuple) else (byname,),
                              alternative_name=alt, active=True)

def tmap(vals, name="time"):
    return Map(T, [float(x) for x in vals], index_name=name)

alts = (["kuopio"] + [f"varasto_{s:g}" for s in SIZES] + ["invest_uusi", "invest_vanha", "smr", "ptx"]
        + [f"ch4_{p}" for p in PTX_PRICES + PTX_PRICES_LIIKENNE] + ["ch4_kaasu", "ptx_luokka_i", "volaghy"] + list(VH_PRICES)
        + ["ilman_hp2", "puu_ets", "smr_inv", "smr_foak", "hob_inv"])
for a in alts: db.add_alternative(name=a)
A = "kuopio"
# aika
ent("model", "flexTool"); pv(A, "model", "flexTool", "solves", Array(["kuopio_2024"], index_name="sequence_index"))
ent("timeline", "y2024"); pv(A, "timeline", "y2024", "timestep_duration", Map(T, [1.0] * N, index_name="timestep"))
ent("timeset", "full"); pv(A, "timeset", "full", "timeline", "y2024"); pv(A, "timeset", "full", "timeset_duration", Map(["t0001"], [float(N)], index_name="x"))
ent("solve", "kuopio_2024")
pv(A, "solve", "kuopio_2024", "solve_mode", "single_solve")
pv(A, "solve", "kuopio_2024", "period_timeset", Map(["p2024"], ["full"], index_name="period"))
pv(A, "solve", "kuopio_2024", "realized_periods", Array(["p2024"], index_name="period"))
for a in ("invest_uusi", "invest_vanha"):
    pv(a, "solve", "kuopio_2024", "invest_periods", Array(["p2024"], index_name="period"))
    pv(a, "solve", "kuopio_2024", "realized_invest_periods", Array(["p2024"], index_name="period"))
# solmut ja hyödykkeet
for n, typ in (("heat", "balance"), ("elec", "commodity"), ("wood", "commodity"), ("oil", "commodity")):
    ent("node", n); active(A, "node", n); pv(A, "node", n, "node_type", typ)
pv(A, "node", "heat", "inflow", tmap([-p.heat_demand_mwth for p in year]))
pv(A, "node", "heat", "penalty_up", 10000.0); pv(A, "node", "heat", "penalty_down", 10000.0)
for c, n, price in (("electricity", "elec", tmap(spot)), ("woodchip", "wood", reg.get("woodchip_eur_mwh_2024")), ("lfo", "oil", oil_fuel_price)):
    ent("commodity", c); pv(A, "commodity", c, "price", price); ent("commodity__node", byname=(c, n))
# yksiköt
def unit(name, ins, outs, eff, cap):
    ent("unit", name); active(A, "unit", name)
    pv(A, "unit", name, "conversion_method", "constant_efficiency"); pv(A, "unit", name, "efficiency", eff); pv(A, "unit", name, "existing", cap)
    for i in ins: ent("unit__inputNode", byname=(name, i))
    for o in outs: ent("unit__outputNode", byname=(name, o))
unit("haapaniemi", ["wood"], ["heat", "elec"], 0.9, 300.0 * (1 + R))
unit("lampokeskukset", ["oil"], ["heat"], reg.get("reserve_boiler_eff"), reg.get("reserve_boilers_mwth"))
unit("sahkokattila", ["elec"], ["heat"], 1.0, reg.get("electric_boiler_mw"))
pv(A, "unit__inputNode", ("sahkokattila", "elec"), "other_operational_cost", tmap(adder))
ent("constraint", "vastapaine"); pv(A, "constraint", "vastapaine", "sense", "equal"); pv(A, "constraint", "vastapaine", "constant", 0.0)
pv(A, "unit__outputNode", ("haapaniemi", "elec"), "constraint_flow_coeff", Map(["vastapaine"], [1.0], index_name="constraint"))
pv(A, "unit__outputNode", ("haapaniemi", "heat"), "constraint_flow_coeff", Map(["vastapaine"], [-R], index_name="constraint"))
# varasto (sisäänrakennettu): purku 200 MW, lataus enintään 120 MW
ent("storage", "lampovarasto"); active(A, "storage", "lampovarasto"); ent("storage__node", byname=("lampovarasto", "heat"))
S = ("lampovarasto",)
pv(A, "storage", S, "storage_method", "round_trip_combined_limit"); pv(A, "storage", S, "efficiency", 1.0)
pv(A, "storage", S, "unit_size_flow", 200.0)
pv(A, "storage", S, "self_discharge_loss", 1e-5)
pv(A, "storage", S, "storage_binding_method", "bind_within_period"); pv(A, "storage", S, "storage_start_end_method", "fix_nothing")
ent("constraint", "lataus_max"); pv(A, "constraint", "lataus_max", "sense", "less_than"); pv(A, "constraint", "lataus_max", "constant", 120.0)
pv(A, "storage", S, "constraint_charge_coeff", Map(["lataus_max"], [1.0], index_name="constraint"))
for s in SIZES:
    pv(f"varasto_{s:g}", "storage", S, "unit_size_energy", s * 1000.0)
    pv(f"varasto_{s:g}", "storage", S, "number_of_existing_storages", 1.0)
for a, capex in (("invest_uusi", reg.get("cavern_tes_capex_eur_per_gwh", "high")), ("invest_vanha", reg.get("cavern_tes_capex_eur_per_gwh", "low"))):
    pv(a, "storage", S, "invest_method", "invest_no_limit"); pv(a, "storage", S, "invest_cost_energy", capex / 1e6)  # €/kWh
    pv(a, "storage", S, "lifetime_technical", float(reg.get("cavern_tes_lifetime_y"))); pv(a, "storage", S, "discount_rate", reg.get("discount_rate"))
    pv(a, "storage", S, "lifetime_method", "reinvest_automatic"); pv(a, "storage", S, "number_of_existing_storages", 0.8)
    pv(a, "storage", S, "tie_energy_power_ratio_method", "not_tied"); pv(a, "storage", S, "unit_size_energy", 1000.0)
    pv(a, "storage", S, "constraint_flow_capacity_coeff", Map(["purku_max"], [1.0], index_name="constraint"))
ent("constraint", "purku_max")
for a in ("invest_uusi", "invest_vanha"):
    pv(a, "constraint", "purku_max", "sense", "less_than"); pv(a, "constraint", "purku_max", "constant", 200.0)
# SMR: tasainen 95 MW lämpöä ilman muuttuvaa kustannusta; käyttämätön teho = oman mallin "hylätty" lämpö
ent("node", "smr_fuel"); active("smr", "node", "smr_fuel"); pv("smr", "node", "smr_fuel", "node_type", "commodity")
ent("commodity", "smr_heat"); pv("smr", "commodity", "smr_heat", "price", 0.0); ent("commodity__node", byname=("smr_heat", "smr_fuel"))
ent("unit", "smr"); active("smr", "unit", "smr")
pv("smr", "unit", "smr", "conversion_method", "constant_efficiency"); pv("smr", "unit", "smr", "efficiency", 1.0)
pv("smr", "unit", "smr", "existing", SMR_MW)
ent("unit__inputNode", byname=("smr", "smr_fuel")); ent("unit__outputNode", byname=("smr", "heat"))
# VolagHy: hukkalämpö ostetaan hinnalla h; käyttämätön lämpö jäähdytetään pois (myyjän vaihtoehto)
ent("node", "vh_source"); active("volaghy", "node", "vh_source"); pv("volaghy", "node", "vh_source", "node_type", "commodity")
ent("commodity", "volaghy_heat"); ent("commodity__node", byname=("volaghy_heat", "vh_source"))
for a, h in VH_PRICES.items():
    pv(a, "commodity", "volaghy_heat", "price", float(h))
ent("unit", "volaghy"); active("volaghy", "unit", "volaghy")
pv("volaghy", "unit", "volaghy", "conversion_method", "constant_efficiency"); pv("volaghy", "unit", "volaghy", "efficiency", 1.0)
pv("volaghy", "unit", "volaghy", "existing", VH_MW)
ent("unit__inputNode", byname=("volaghy", "vh_source")); ent("unit__outputNode", byname=("volaghy", "heat"))
# PtX: elektrolyysi + metanointi yhtenä yksikkönä; CH4 myydään hinnalla p, reaktiolämpö verkkoon (kiinteä suhde)
ent("node", "ch4"); active("ptx", "node", "ch4"); pv("ptx", "node", "ch4", "node_type", "commodity")
ent("commodity", "biomethane"); ent("commodity__node", byname=("biomethane", "ch4"))
for p in PTX_PRICES:
    pv(f"ch4_{p}", "commodity", "biomethane", "price", float(p))
pv("ch4_kaasu", "commodity", "biomethane", "price", CH4_OWN_USE)
for p in PTX_PRICES_LIIKENNE:
    pv(f"ch4_{p}", "commodity", "biomethane", "price", float(p))
ent("unit", "ptx"); active("ptx", "unit", "ptx")
pv("ptx", "unit", "ptx", "conversion_method", "constant_efficiency"); pv("ptx", "unit", "ptx", "efficiency", PTX_CH4 + PTX_HEAT)
pv("ptx", "unit", "ptx", "existing", PTX_EL_MW * (PTX_CH4 + PTX_HEAT))  # kapasiteetti = lähtöjen summa
ent("unit__inputNode", byname=("ptx", "elec")); ent("unit__outputNode", byname=("ptx", "ch4")); ent("unit__outputNode", byname=("ptx", "heat"))
pv("ptx", "unit__inputNode", ("ptx", "elec"), "other_operational_cost", tmap(adder))  # veroluokka II (säädösrekisteri sahkovero_elektrolyysi [H])
adder_i = sa.sahkokattila_lisa([p.step.start_utc for p in year], verkko_talviarkipaiva_eur_mwh=reg.get("grid_energy_fee_eur_mwh", "high"),
                               verkko_muu_eur_mwh=reg.get("grid_energy_fee_eur_mwh", "low"), luokka_i=True)
pv("ptx_luokka_i", "unit__inputNode", ("ptx", "elec"), "other_operational_cost", tmap(adder_i))
ent("constraint", "ptx_lampo"); pv("ptx", "constraint", "ptx_lampo", "sense", "equal"); pv("ptx", "constraint", "ptx_lampo", "constant", 0.0)
pv("ptx", "unit__outputNode", ("ptx", "heat"), "constraint_flow_coeff", Map(["ptx_lampo"], [1.0], index_name="constraint"))
pv("ptx", "unit__outputNode", ("ptx", "ch4"), "constraint_flow_coeff", Map(["ptx_lampo"], [-PTX_HEAT / PTX_CH4], index_name="constraint"))
# skenaariot
for s in SIZES:
    db.add_scenario(name=f"koko_{s:g}")
    for r, a in enumerate((A, f"varasto_{s:g}"), 1): db.add_scenario_alternative(scenario_name=f"koko_{s:g}", alternative_name=a, rank=r)
for a in ("invest_uusi", "invest_vanha"):
    db.add_scenario(name=a)
    for r, x in enumerate((A, a), 1): db.add_scenario_alternative(scenario_name=a, alternative_name=x, rank=r)
# yhdistelmät: varasto 0,8 / 6 GWh × SMR 0 / 95 × PtX ei / hinnat
for v in (0.8, 6):
    for smr in (False, True):
        for p in [None] + PTX_PRICES:
            name = f"v{v:g}_s{95 if smr else 0}_p{p or 0}"
            chain = [A, f"varasto_{v:g}"] + (["smr"] if smr else []) + (["ptx", f"ch4_{p}"] if p else [])
            if name in ("v0.8_s0_p0", "v6_s0_p0"):
                continue  # = koko_0.8 / koko_6
            db.add_scenario(name=name)
            for r, a in enumerate(chain, 1): db.add_scenario_alternative(scenario_name=name, alternative_name=a, rank=r)
for name, chain in (("v0.8_s0_pkaasu", [A, "varasto_0.8", "ptx", "ch4_kaasu"]),
                    ("v0.8_s95_pkaasu", [A, "varasto_0.8", "smr", "ptx", "ch4_kaasu"]),
                    ("v0.8_s0_p140_tI", [A, "varasto_0.8", "ptx", "ch4_140", "ptx_luokka_i"]),
                    ("v0.8_s0_p200_tI", [A, "varasto_0.8", "ptx", "ch4_200", "ptx_luokka_i"]),
                    ("v0.8_s0_p255", [A, "varasto_0.8", "ptx", "ch4_255"]),
                    ("v0.8_s0_p255_tI", [A, "varasto_0.8", "ptx", "ch4_255", "ptx_luokka_i"]),
                    ("v0.8_s0_p450", [A, "varasto_0.8", "ptx", "ch4_450"]),
                    ("v0.8_s0_p450_tI", [A, "varasto_0.8", "ptx", "ch4_450", "ptx_luokka_i"])):
    db.add_scenario(name=name)
    for r, a in enumerate(chain, 1): db.add_scenario_alternative(scenario_name=name, alternative_name=a, rank=r)
for vh in VH_PRICES:
    combos = [("v0.8_s0", ["varasto_0.8"]), ("invest_uusi", ["invest_uusi"])]
    if vh == "vh15":
        combos += [("v6_s0", ["varasto_6"]), ("v0.8_s95", ["varasto_0.8", "smr"]), ("v6_s95", ["varasto_6", "smr"]),
                   ("invest_vanha", ["invest_vanha"])]
    for tag, chain in combos:
        name = f"{vh}_{tag}"
        db.add_scenario(name=name)
        for r, a in enumerate([A] + chain + ["volaghy", vh], 1):
            db.add_scenario_alternative(scenario_name=name, alternative_name=a, rank=r)
# SMR:lle suotuisin tila: HP2 suljettu (jäljelle HP3 100 MWth / 50 MWe), puun nollaluokitus pois, ei VolagHyta.
# Investointivaihtoehdot: yksi LDR-50 (enintään 50 MW), biomassalämpökattila, lämpövarasto (uusi louhinta).
HP3_HEAT, HP3_EL, HP3_FUEL = reg.get("hp3_rated_heat_mwth"), reg.get("hp3_rated_electric_mw"), reg.get("hp3_rated_fuel_mw")
pv("ilman_hp2", "unit", "haapaniemi", "existing", HP3_HEAT + HP3_EL)
pv("ilman_hp2", "unit", "haapaniemi", "efficiency", (HP3_HEAT + HP3_EL) / HP3_FUEL)
pv("ilman_hp2", "unit__outputNode", ("haapaniemi", "heat"), "constraint_flow_coeff",
   Map(["vastapaine"], [-HP3_EL / HP3_HEAT], index_name="constraint"))
pv("puu_ets", "commodity", "woodchip", "price",
   sa.chp_polttoaine(reg.get("woodchip_eur_mwh_2024"), nollaluokitus_pois=True, eua_eur_t=reg.get("eua_eur_t_2024"),
                     puu_co2_t_per_mwh=reg.get("wood_co2_t_per_mwh_fuel")))
r, life_smr = reg.get("discount_rate"), float(reg.get("smr_lifetime_y"))
pv("smr_inv", "unit", "smr", "existing", 0.0)
pv("smr_inv", "unit", "smr", "invest_method", "invest_total"); pv("smr_inv", "unit", "smr", "invest_max_total", 50.0)
pv("smr_inv", "unit", "smr", "invest_cost", reg.get("smr_series_capex_eur", "low") / 50e3)  # €/kW, sarjayksikön alaraja
pv("smr_inv", "unit", "smr", "lifetime_technical", life_smr); pv("smr_inv", "unit", "smr", "discount_rate", r)
pv("smr_inv", "unit", "smr", "lifetime_method", "reinvest_automatic")
pv("smr_inv", "unit__outputNode", ("smr", "heat"), "other_operational_cost", reg.get("smr_om_eur_mwh", "low"))
pv("smr_foak", "unit", "smr", "invest_cost", reg.get("smr_foak_capex_eur", "low") / 50e3)
ent("unit", "hob"); active("hob_inv", "unit", "hob")
ent("unit__inputNode", byname=("hob", "wood")); ent("unit__outputNode", byname=("hob", "heat"))
pv("hob_inv", "unit", "hob", "conversion_method", "constant_efficiency"); pv("hob_inv", "unit", "hob", "efficiency", reg.get("biomass_hob_eff"))
pv("hob_inv", "unit", "hob", "existing", 0.0); pv("hob_inv", "unit", "hob", "invest_method", "invest_no_limit")
pv("hob_inv", "unit", "hob", "invest_cost", reg.get("biomass_hob_capex_eur_per_mwth") / 1e3)
pv("hob_inv", "unit", "hob", "fixed_cost", reg.get("biomass_hob_fom_eur_per_mwth_y") / 1e3)
pv("hob_inv", "unit", "hob", "lifetime_technical", float(reg.get("chp_lifetime_y"))); pv("hob_inv", "unit", "hob", "discount_rate", r)
pv("hob_inv", "unit", "hob", "lifetime_method", "reinvest_automatic")
pv("hob_inv", "unit__outputNode", ("hob", "heat"), "other_operational_cost", reg.get("biomass_hob_vom_eur_mwh"))
base_chain = [A, "invest_uusi", "ilman_hp2", "hob_inv"]
for name, extra in (("smr50_suotuisa", ["smr", "smr_inv", "puu_ets"]),
                    ("smr50_suotuisa_foak", ["smr", "smr_inv", "smr_foak", "puu_ets"]),
                    ("smr50_nollaluok", ["smr", "smr_inv"]),
                    ("ilman_smr_puu_ets", ["puu_ets"]),
                    ("ilman_smr_nollaluok", [])):
    db.add_scenario(name=name)
    for rr, a in enumerate(base_chain + extra, 1):
        db.add_scenario_alternative(scenario_name=name, alternative_name=a, rank=rr)
# Sama yksi LDR-50, mutta HP2 jatkaa (Gemini-katselmointi A4, 22.12.2026): ei ilman_hp2-vaihtoehtoa
hp2_chain = [A, "invest_uusi", "hob_inv"]
for name, extra in (("smr50_hp2_puu_ets", ["smr", "smr_inv", "puu_ets"]),
                    ("smr50_hp2_nollaluok", ["smr", "smr_inv"]),
                    ("ilman_smr_hp2_puu_ets", ["puu_ets"]),
                    ("ilman_smr_hp2_nollaluok", [])):
    db.add_scenario(name=name)
    for rr, a in enumerate(hp2_chain + extra, 1):
        db.add_scenario_alternative(scenario_name=name, alternative_name=a, rank=rr)
db.commit_session("Kuopio 2024 TN-025 vertailu"); db.close()
print("ok", N, "tuntia; öljy", round(oil_fuel_price, 2), "€/MWh polttoainetta; r", R, "; CH4 oma käyttö", round(CH4_OWN_USE, 2))
