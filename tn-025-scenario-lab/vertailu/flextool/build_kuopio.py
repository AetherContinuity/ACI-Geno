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

alts = ["kuopio"] + [f"varasto_{s:g}" for s in SIZES] + ["invest_uusi", "invest_vanha"]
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
# skenaariot
for s in SIZES:
    db.add_scenario(name=f"koko_{s:g}")
    for r, a in enumerate((A, f"varasto_{s:g}"), 1): db.add_scenario_alternative(scenario_name=f"koko_{s:g}", alternative_name=a, rank=r)
for a in ("invest_uusi", "invest_vanha"):
    db.add_scenario(name=a)
    for r, x in enumerate((A, a), 1): db.add_scenario_alternative(scenario_name=a, alternative_name=x, rank=r)
db.commit_session("Kuopio 2024 TN-025 vertailu"); db.close()
print("ok", N, "tuntia; öljy", round(oil_fuel_price, 2), "€/MWh polttoainetta; r", R)
