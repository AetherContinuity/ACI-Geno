"""Tulli rajaliikennetilasto: syntaksikokeet. Ajetaan Actionsissa."""
import json, urllib.request, urllib.parse
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?"
F = "/DATABASE/02 LOGISTIIKKATILASTOT/09 RAJALIIKENNE/ULJAS_RAJALIIKENNE"
def get(params):
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    r = urllib.request.Request(B + q, headers={"User-Agent": "aci-geno uljas"})
    try:
        t = urllib.request.urlopen(r, timeout=180).read().decode("utf-8-sig")
    except Exception as e:
        return "VIRHE " + str(e)
    return t[:400]
base = {"lang": "fi", "atype": "data", "konv": "json", "ifile": F}
kokeet = {
 "yksi": {"Liikenneväline": "3", "Aika": "=FIRST*;12", "Rajanylityspaikka": "HKI", "1 Rekisteröintimaa": "EE", "Liikenteen suunta": "1", "Indikaattorit": "V1"},
 "puolipiste": {"Liikenneväline": "3;5", "Aika": "=FIRST*;12", "Rajanylityspaikka": "HKI;OLU", "1 Rekisteröintimaa": "EE;FI", "Liikenteen suunta": "1;2", "Indikaattorit": "V1"},
 "pilkku": {"Liikenneväline": "3,5", "Aika": "=FIRST*;12", "Rajanylityspaikka": "HKI,OLU", "1 Rekisteröintimaa": "EE,FI", "Liikenteen suunta": "1,2", "Indikaattorit": "V1"},
 "ilman_ind": {"Liikenneväline": "3", "Aika": "202510", "Rajanylityspaikka": "HKI", "1 Rekisteröintimaa": "EE", "Liikenteen suunta": "1"},
}
print(json.dumps({k: get({**base, **v}) for k, v in kokeet.items()}, ensure_ascii=False, indent=1))
