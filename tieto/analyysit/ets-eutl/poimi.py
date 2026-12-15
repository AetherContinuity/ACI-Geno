"""EUTL-datapaketti (euets.info, Abrell) Zenodosta: Suomen laitosten compliance- ja laitosrivit.

Ajetaan GitHub Actionsissa (työtila ei pääse Zenodoon). Vain vakiokirjasto.
Käyttö: python3 poimi.py TIETUE [TIETUE ...]   (esim. 21414185 = v2, 24013118 = v4)
Tulos: tieto/analyysit/ets-eutl/<versio>/fi-compliance.csv, fi-installations.csv, manifesti.json
Koko pakettia ei tallenneta. Aineiston lisenssi CC BY 4.0 (Abrell, euets.info), koodi MIT.
"""
import csv, hashlib, io, json, os, sys, tempfile, urllib.request, zipfile

UA = "ACI-Geno/1.0 (aethercontinuity.org)"
OUT = os.path.dirname(os.path.abspath(__file__))
csv.field_size_limit(10**8)

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=300)

def poimi(tietue):
    meta = json.load(get(f"https://zenodo.org/api/records/{tietue}"))
    versio = meta.get("metadata", {}).get("version") or tietue
    zips = [f for f in meta["files"] if f["key"].endswith(".zip")]
    if len(zips) != 1:
        raise SystemExit(f"{tietue}: odotettiin yksi zip, löytyi {[f['key'] for f in meta['files']]}")
    f = zips[0]
    url = f["links"]["self"]
    h = hashlib.sha256()
    with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp, get(url) as r:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            h.update(b); tmp.write(b)
        polku = tmp.name
    sha = h.hexdigest()
    zenodo_md5 = f.get("checksum", "")
    if zenodo_md5.startswith("md5:"):
        md5 = hashlib.md5(open(polku, "rb").read()).hexdigest()
        if md5 != zenodo_md5[4:]:
            raise SystemExit(f"{tietue}: md5 ei täsmää Zenodon tarkisteeseen")
    kohde = os.path.join(OUT, f"v{versio}")
    os.makedirs(kohde, exist_ok=True)
    rivit = {}
    with zipfile.ZipFile(polku) as z:
        jasenet = z.namelist()
        for taulu in ("compliance", "installations"):
            nimi = next((n for n in jasenet if os.path.basename(n) == f"{taulu}.csv"), None)
            if not nimi:
                raise SystemExit(f"{tietue}: {taulu}.csv puuttuu ({jasenet[:20]})")
            with z.open(nimi) as raw:
                rd = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8"))
                fi = [r for r in rd if (r.get("registry_id") or "").upper() == "FI"]
            with open(os.path.join(kohde, f"fi-{taulu}.csv"), "w", newline="", encoding="utf-8") as o:
                w = csv.DictWriter(o, fieldnames=rd.fieldnames); w.writeheader(); w.writerows(fi)
            rivit[taulu] = len(fi)
    os.unlink(polku)
    man = {"zenodo_tietue": tietue, "versio": versio, "doi": meta.get("doi"), "julkaistu": meta.get("metadata", {}).get("publication_date"),
           "tiedosto": f["key"], "koko_tavua": f.get("size"), "sha256": sha, "zenodo_tarkiste": zenodo_md5,
           "fi_rivit": rivit, "lisenssi": "CC BY 4.0, Jan Abrell, euets.info", "huom": "Vain registry_id = FI. Koko pakettia ei tallennettu."}
    json.dump(man, open(os.path.join(kohde, "manifesti.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(man, ensure_ascii=False))
    return kohde

def vertaa(a, b):
    """Kahden version erot compliance-riveissä (installation_id, year) kentissä allocated_free, verified, surrendered."""
    def lue(d):
        return {(r["installation_id"], r["year"]): r for r in csv.DictReader(open(os.path.join(d, "fi-compliance.csv"), encoding="utf-8"))}
    A, B = lue(a), lue(b)
    kentat = ("allocated_free", "verified", "surrendered")
    erot = [{"installation_id": k[0], "year": k[1], "kentta": c, os.path.basename(a): A[k].get(c), os.path.basename(b): B[k].get(c)}
            for k in sorted(A.keys() & B.keys()) for c in kentat if (A[k].get(c) or "") != (B[k].get(c) or "")]
    tulos = {"vain_" + os.path.basename(a): len(A.keys() - B.keys()), "vain_" + os.path.basename(b): len(B.keys() - A.keys()),
             "yhteiset": len(A.keys() & B.keys()), "erot": len(erot), "eroluettelo": erot[:2000]}
    json.dump(tulos, open(os.path.join(OUT, f"vertailu-{os.path.basename(a)}-{os.path.basename(b)}.json"), "w"), ensure_ascii=False, indent=1)
    print({k: v for k, v in tulos.items() if k != "eroluettelo"})

if __name__ == "__main__":
    kohteet = [poimi(t) for t in sys.argv[1:]]
    if len(kohteet) == 2:
        vertaa(*kohteet)
