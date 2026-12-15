"""Vertaa kahta A71-vuotta: uudet, poistuneet, muuttuneet yksiköt ja summat tyypeittäin. python3 vertaa.py tilannekuva.json V1 V2"""
import json, sys, collections
d = json.load(open(sys.argv[1]))["vuodet"]; a, b = d[sys.argv[2]]["units"], d[sys.argv[3]]["units"]
A = {u["resource_mrid"]: u for u in a}; B = {u["resource_mrid"]: u for u in b}
def summa(us):
    c = collections.Counter()
    for u in us: c[u["psrType"]] += u["installed_mw"] or 0
    return dict(sorted(c.items()))
print(json.dumps({
  "uudet": [(B[k]["resource_name"], B[k]["psrType"], B[k]["installed_mw"]) for k in B if k not in A],
  "poistuneet": [(A[k]["resource_name"], A[k]["psrType"], A[k]["installed_mw"]) for k in A if k not in B],
  "muuttuneet": [(B[k]["resource_name"], A[k]["installed_mw"], B[k]["installed_mw"]) for k in B if k in A and A[k]["installed_mw"] != B[k]["installed_mw"]],
  "summa_" + sys.argv[2]: summa(a), "summa_" + sys.argv[3]: summa(b)}, ensure_ascii=False, indent=1))
