import unittest
from s1_electrochemistry import Cell
from s1_mass_storage import MassStorage
from s1_synthesis import Synthesis
from s1_chemical_storage import engine_output

class SatamaIntegration(unittest.TestCase):
    def test_week(self):
        cell=Cell("ALK",100,1,353.15,1.18,1.48,.0001,.1,.001,.95,100,3000)
        for product,lhv in (("CH3OH",5.53),("CH4",13.89)):
            h=MassStorage("H2","synthetic",1000,0,100,100,0,0,0,0)
            c=MassStorage("CO2","synthetic",10000,0,1000,1000,0,0,0,0)
            p=MassStorage(product,"synthetic",10000,0,1000,1000,0,0,0,0)
            reactor=Synthesis(product,30,.2,.5,1)
            hs=cs=ps=0.
            total_h=total_c=used_h=used_c=water=made=burned=0.
            for hour in range(168):
                generated=cell.point(2000 if hour%24<12 else 0,temperature_k=353.15)["hydrogen_kg_h"]
                # Preview accepted feeds; commit only actual reactor withdrawals.
                ha=h.step(opening_kg=hs,incoming_kg=generated,requested_kg=0,duration_h=1)
                ca=c.step(opening_kg=cs,incoming_kg=100,requested_kg=0,duration_h=1)
                r=reactor.step(hydrogen_kg=min(ha["closing_kg"],100),
                    co2_kg=min(ca["closing_kg"],1000),product_headroom_kg=min(1000,10000-ps),
                    requested_kg=30,duration_h=1)
                hr=h.step(opening_kg=hs,incoming_kg=generated,requested_kg=r["hydrogen_used_kg"],duration_h=1)
                cr=c.step(opening_kg=cs,incoming_kg=100,requested_kg=r["co2_used_kg"],duration_h=1)
                pr=p.step(opening_kg=ps,incoming_kg=r["produced_kg"],requested_kg=20 if hour>=144 else 0,duration_h=1)
                hs,cs,ps=hr["closing_kg"],cr["closing_kg"],pr["closing_kg"]
                total_h+=hr["accepted_kg"]; total_c+=cr["accepted_kg"]
                used_h+=hr["supplied_kg"]; used_c+=cr["supplied_kg"]
                water+=r["water_kg"]; made+=r["produced_kg"]; burned+=pr["supplied_kg"]
                self.assertAlmostEqual(pr["rejected_kg"],0)
                self.assertAlmostEqual(hr["unmet_kg"]+cr["unmet_kg"],0)
            self.assertAlmostEqual(total_h,hs+used_h)
            self.assertAlmostEqual(total_c,cs+used_c)
            self.assertAlmostEqual(used_h+used_c,made+water)
            self.assertAlmostEqual(made,ps+burned)
            self.assertGreater(burned,0)
            self.assertAlmostEqual(sum(engine_output(burned*lhv/1000,.45,.4).values()),burned*lhv/1000)
