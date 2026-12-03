import sys, unittest
from datetime import date, datetime, timezone
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/"tools"))
import fmi_savilahti as fmi

STATION=b'''<wfs:FeatureCollection xmlns:wfs="http://www.opengis.net/wfs/2.0" xmlns:gml="http://www.opengis.net/gml/3.2"><wfs:member><om:EnvironmentalMonitoringFacility xmlns:om="http://www.opengis.net/om/2.0"><gml:identifier>http://xml.fmi.fi/namespace/om/2.0/station/101586</gml:identifier><gml:name>Kuopio Savilahti</gml:name></om:EnvironmentalMonitoringFacility></wfs:member></wfs:FeatureCollection>'''
def xml(rows):
    parts=[f"<wfs:member><bs:BsWfsElement><bs:Time>{t}</bs:Time><bs:ParameterName>TA_PT1H_AVG</bs:ParameterName><bs:ParameterValue>{v}</bs:ParameterValue></bs:BsWfsElement></wfs:member>" for t,v in rows]
    return ('<wfs:FeatureCollection xmlns:wfs="http://www.opengis.net/wfs/2.0" xmlns:bs="http://xml.fmi.fi/schema/wfs/2.0">'+''.join(parts)+'</wfs:FeatureCollection>').encode()

class FmiTests(unittest.TestCase):
    def test_station_mapping(self):
        self.assertEqual(fmi.verify_station(STATION)["fmisid"],"101586")
        with self.assertRaises(ValueError): fmi.verify_station(STATION.replace(b"101586",b"101587"))
    def test_hour_end_shift(self):
        self.assertEqual(fmi.parse_observations(xml([("2024-01-01T01:00:00Z","-12.3")])),
                         {datetime(2024,1,1,tzinfo=timezone.utc):-12.3})
    def test_nan_is_gap(self):
        self.assertEqual(fmi.parse_observations(xml([("2024-01-01T01:00:00Z","NaN")])),{})
    def test_empty_collection_is_gap(self):
        self.assertEqual(fmi.parse_observations(b'<wfs:FeatureCollection xmlns:wfs="http://www.opengis.net/wfs/2.0"/>'),{})
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError): fmi.parse_observations(xml([("2024-01-01T01:00:00Z","1"),("2024-01-01T01:00:00Z","2")]))
    def test_wrong_parameter_rejected(self):
        with self.assertRaises(ValueError): fmi.parse_observations(xml([("2024-01-01T01:00:00Z","1")]).replace(b"TA_PT1H_AVG",b"T2M"))
    def test_non_hour_time_rejected(self):
        with self.assertRaises(ValueError): fmi.parse_observations(xml([("2024-01-01T01:30:00Z","1")]))
    def test_query_params_and_hour_end(self):
        u=fmi.observation_url(datetime(2024,1,1,tzinfo=timezone.utc),datetime(2024,1,8,tzinfo=timezone.utc))
        self.assertIn("fmisid=101586",u); self.assertIn("parameters=TA_PT1H_AVG",u)
        self.assertIn("starttime=2024-01-01T01%3A00%3A00Z",u); self.assertIn("endtime=2024-01-08T00%3A00%3A00Z",u)
    def test_sequential_fetch_reports_gap(self):
        calls=[]
        def fake(u):
            calls.append(u)
            if "fmi%3A%3Aef%3A%3Astations" in u: return 200,STATION
            return 200,xml([(f"2024-01-01T{h:02d}:00:00Z","-5") for h in range(1,24)])
        station,data,missing,attempts=fmi.fetch_series(date(2024,1,1),date(2024,1,2),fetch=fake,pause=0)
        self.assertEqual(station["fmisid"],"101586"); self.assertEqual(len(data),23)
        self.assertEqual(len(missing),1); self.assertEqual(len(calls),2); self.assertEqual(len(attempts),2)

if __name__=="__main__": unittest.main()
