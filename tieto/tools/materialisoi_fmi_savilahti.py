#!/usr/bin/env python3
"""Materialisoi ja tarkistaa TN-025:n FMI Savilahti 2024 -aineiston PR-haaraan."""
from __future__ import annotations
import csv, hashlib, json, os, shutil, sys, zipfile
from pathlib import Path

ROOT = Path(".")
D = ROOT / "tieto" / "syotteet"
PACKAGE = D / "kuopio-savilahti-fmi-2024-taydennetty.zip"
AINEISTO = "kuopio-savilahti-fmi-2024"
HID = "actions:47068419387:1"
ARTIFACT_ID = 15700847088
RUN_ID = "47068419387"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def canonical(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

def candidate_hash(row):
    x = json.loads(json.dumps(row))
    x.pop("ihmistarkastus", None)
    a = x.get("ajotodiste")
    if isinstance(a, dict):
        a.pop("pr", None)
        a.pop("ehdokas_sha256", None)
    return hashlib.sha256(canonical(x).encode("utf-8")).hexdigest()

def require(ok, msg):
    if not ok:
        raise SystemExit("FMI materialisointi: " + msg)

def main(artifact_zip):
    D.mkdir(parents=True, exist_ok=True)
    require(PACKAGE.is_file(), "siirtopaketti puuttuu")
    with zipfile.ZipFile(PACKAGE) as z:
        names = set(z.namelist())
        expected = {
            f"{AINEISTO}-raaka-osittainen.csv",
            f"{AINEISTO}.csv",
            f"{AINEISTO}.json",
            f"{AINEISTO}-taydennys.json",
        }
        require(names == expected, "ZIP-paketin tiedostojoukko ei täsmää")
        for name in sorted(expected):
            require(Path(name).name == name, "ZIP sisältää polun")
            (D / name).write_bytes(z.read(name))

    raw = D / f"{AINEISTO}-raaka-osittainen.csv"
    data = D / f"{AINEISTO}.csv"
    manifest_path = D / f"{AINEISTO}.json"
    report_path = D / f"{AINEISTO}-taydennys.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    report = json.loads(report_path.read_text(encoding="utf-8"))

    require(report["lahdeajo"]["haku_id"] == HID, "lähdehaun tunniste")
    require(report["lahdeajo"]["artifact_id"] == ARTIFACT_ID, "Actions-artifaktin tunniste")
    require(report["raaka_aineisto"]["rivit"] == 8776, "raaka-aineiston rivimäärä")
    require(report["taydennetty_aineisto"]["rivit"] == 8784, "täydennetyn aineiston rivimäärä")
    require(sha(raw) == report["raaka_aineisto"]["csv_sha256"], "raaka-aineiston SHA-256")
    require(sha(data) == report["taydennetty_aineisto"]["csv_sha256"], "täydennetyn CSV:n SHA-256")
    require(manifest["sha256"] == sha(data), "manifestin CSV-tiiviste")
    require(manifest["haku_id"] == HID and manifest["data"] == data.name, "manifestin lähdeviite")

    with raw.open(encoding="utf-8", newline="") as f:
        raw_rows = list(csv.DictReader(f))
    with data.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    require(len(raw_rows) == 8776 and len(rows) == 8784, "CSV-rivimäärät")
    times = [r["aika_utc"] for r in rows]
    require(len(set(times)) == 8784 and times == sorted(times), "aikaleimojen yksikäsitteisyys/järjestys")
    interpolations = report["interpolaatiot"]
    require(len(interpolations) == 8 and report["interpoloituja"] == 8, "interpolointien määrä")
    by_time = {r["aika_utc"]: r["lampotila_c"] for r in rows}
    for item in interpolations:
        require(by_time.get(item["aika_utc"]) == str(item["interpoloitu_c"]), "interpoloitu arvo ei täsmää raporttiin")

    # 8.7. puuttuu viisi tuntihavaintoa (21:00–01:00); havaintojen väli on 6 h.
    caveat = ("Sekasarja: 8776 O-havaintoa + 8 A-laskettua arvoa. "
              "Ei puhdas havaintosarja. 8.7.2024–9.7.2024 havaintoaukossa puuttuu "
              "viisi peräkkäistä tuntia (21:00–01:00; ympäröivät havainnot 20:00 ja 02:00); "
              "lineaarinen interpolointi tasoittaa mahdollisen lyhytaikaisen lämpötilavaihtelun.")
    report["kayttorajoite"] = caveat
    manifest["provenienssi"]["epavarmuus"] = (
        "Interpolointi olettaa lämpötilan muuttuvan lineaarisesti havaittujen tuntien välillä. "
        "8.7.2024–9.7.2024 havaintoaukossa puuttuu viisi peräkkäistä tuntia (21:00–01:00; "
        "ympäröivät havainnot 20:00 ja 02:00), joten lineaarinen interpolointi voi tasoittaa "
        "lyhytaikaisia muutoksia. Täydennetyt arvot eivät ole FMI-havaintoja."
    )
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Palauta alkuperäinen Actions-ajon täydellinen 54 pyynnön lokirivi artifactista.
    require(Path(artifact_zip).is_file(), "alkuperäisen Actions-artifaktin ZIP puuttuu")
    with zipfile.ZipFile(artifact_zip) as z:
        candidates = [n for n in z.namelist() if n.endswith("tieto/loki/haut.jsonl")]
        require(len(candidates) == 1, "Actions-artifaktin hakulokia ei löydy yksikäsitteisesti")
        log_lines = z.read(candidates[0]).decode("utf-8").splitlines()
    matches = [json.loads(line) for line in log_lines if line.strip()
               and json.loads(line).get("haku_id") == HID]
    require(len(matches) == 1, "Actions-ajon lokirivi puuttuu tai ei ole yksikäsitteinen")
    row = matches[0]
    require(len(row["yritykset"]) == 54, "54 WFS-pyynnön todistetta ei löydy")
    require(all(x["http_tila"] == 200 and x["runko"] == "ok" for x in row["yritykset"]),
            "kaikki 54 WFS-pyyntöä eivät ole onnistuneita")
    row["tila"] = "ok"  # kaikki haut onnistuivat; kahdeksan havaintoaukkoa kuvataan erikseen.
    row["valmis_haku"]["perustelu"] = (
        "54/54 FMI WFS -pyyntöä palautti HTTP 200. Aineistossa 8776 tuntihavaintoa ja "
        "8 puuttuvaa tuntia; puuttuvat arvot täydennettiin erillisessä johdannaisvaiheessa "
        "lineaarisesti. Alkuperäinen osittainen CSV säilytetään muuttamattomana."
    )
    row["tulos"] = {
        "tyyppi": "repo-polku",
        "paikannin": f"tieto/syotteet/{data.name}",
        "sha256": sha(data),
        "manifesti_sha256": sha(manifest_path),
    }
    row["ajotodiste"]["pr"] = None
    row["ajotodiste"]["ehdokas_sha256"] = None
    row["ihmistarkastus"] = {
        "tarkistaja": None, "aika_utc": None,
        "runko_ja_ansat": None, "julkaisu_ja_salaisuus": None,
    }
    row["ajotodiste"]["ehdokas_sha256"] = candidate_hash(row)

    log_path = ROOT / "tieto" / "loki" / "haut.jsonl"
    existing = log_path.read_text(encoding="utf-8").splitlines()
    require(not any(json.loads(x).get("haku_id") == HID for x in existing if x.strip()),
            "haku_id on jo lokissa; ei ylikirjoiteta")
    existing.append(canonical(row))
    log_path.write_text("\n".join(existing) + "\n", encoding="utf-8")

    # Poista vain päällekkäinen siirtopaketti; alkuperäinen sisältöpaketti säilyy todisteena.
    duplicate = D / "kuopio-savilahti-fmi-2024-github-siirto.zip"
    if duplicate.exists():
        duplicate.unlink()
    print("OK: raw=8776, derived=8784, interpolated=8, WFS requests=54/54 HTTP 200")
    print("CSV_SHA256=" + sha(data))
    print("MANIFEST_SHA256=" + sha(manifest_path))
    print("LOG_CANDIDATE_SHA256=" + row["ajotodiste"]["ehdokas_sha256"])

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("käyttö: materialisoi_fmi_savilahti.py ACTIONS_ARTIFACT.zip")
    main(sys.argv[1])
