"""Poimii Suomen (FI00) kulutus- ja kapasiteettioletukset ERAA:n Dashboard Raw Data -paketista.

Lahde: ENTSO-E, ERAA 2025 modelling data, ERAA_2025_Dashboard_RawData.zip
https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/sdc-documents/ERAA/ERAA_2025_Dashboard_RawData.zip
Kaytto: python3 -I poimi.py <zip> > fi-oletukset.json
"""
import csv, io, json, sys, zipfile, hashlib

polku = sys.argv[1]
sha = hashlib.sha256(open(polku, "rb").read()).hexdigest()
z = zipfile.ZipFile(polku)
def lue(nimi):
    n = [i for i in z.namelist() if i.endswith(nimi)][0]
    return csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))

kulutus = [r for r in lue("Aggregated_Demand.csv") if r["Market_Node"] == "FI00"]
kapasiteetti = [r for r in lue("GenerationCapacities.csv") if r["Market_Node"] == "FI00"]
json.dump({
    "_lahde": "ENTSO-E ERAA 2025 Dashboard Raw Data (ERAA_2025_Dashboard_RawData.zip)",
    "_zip_sha256": sha,
    "_huom": "Syoteoletuksia (National Trends), ei EVA:n jalkeisia kapasiteetteja.",
    "kulutus": [{"versio": r["data version"], "vuosi": int(r["Target_Year"]), "suure": r["Measure"],
                 "tyyppi": r["Measure_Type"], "arvo": round(float(r["Value"]), 2)} for r in kulutus],
    "kapasiteetti_mw": [{"versio": r["data_version"], "vuosi": int(r["Target year"]), "tekniikka": r["Technology"],
                         "ryhma": r["Technology_Simplified"], "tila": r["Operational_Status"],
                         "mw": float(r["Value"])} for r in kapasiteetti],
}, sys.stdout, ensure_ascii=False, indent=1)
