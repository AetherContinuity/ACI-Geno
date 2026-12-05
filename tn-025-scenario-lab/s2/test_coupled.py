import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"malli"))
from core.types import HeatOffer, Provenance
from heat_balance.types import HeatBalanceConfig
from coupled import coupled_step
from loads import Load

class CoupledTests(unittest.TestCase):
    def test_zero_import(self):
        # Use existing provenance enum/value contract from S1.
        from s1_hourly import kuopio_upper_bound_offers
        from dataclasses import replace
        seed=kuopio_upper_bound_offers()[0]
        boiler=replace(seed,source="boiler",available_mwth=60.,electricity_mw_per_mwth=1.,
                       coupled_electricity_mw=0.,fuel_mw_lhv=0.)
        r=coupled_step(heat_demand_mwth=60,offers=[boiler],heat_priority=["boiler"],
            config=HeatBalanceConfig(None,None),opening_storage_mwhth=0,duration_h=1,
            loads=[Load("critical",40,0)],heat_load_priorities={"boiler":1},
            independent_generation_mw=0,import_limit_mw=0,export_limit_mw=0,heat_first=False)
        self.assertEqual(r["heat"].unmet_heat_mwth,60)
        self.assertEqual(r["power"].unmet_mw,40)
