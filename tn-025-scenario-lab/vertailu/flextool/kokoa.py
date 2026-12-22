"""Kokoaa FlexTool-ajojen CSV-tulokset yhdeksi JSONiksi (vain vakiokirjasto).

Käyttö: python3 kokoa.py <output_csv-hakemisto> <tulos.json> <skenaario> [...]
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

KUSTANNUKSET = ("investment", "commodity_cost", "commodity_sales", "other operational",
                "upward slack penalty", "downward slack penalty", "fixed cost pre-existing", "fixed cost invested")


def lue(p: Path) -> list[list[str]]:
    with p.open(encoding="utf-8") as h:
        return list(csv.reader(h))


def kokoa(juuri: Path, skenaario: str) -> dict:
    d = juuri / skenaario
    h, v = lue(d / "annualized_costs__d.csv")[:2]
    c = {k: float(x) for k, x in zip(h, v) if k in KUSTANNUKSET}
    r = lue(d / "unit__outputNode__d.csv")
    lampo = {f"{a}:{b}": round(float(x), 1) for a, b, x in zip(r[0][2:], r[1][2:], r[2][2:])}
    r = lue(d / "unit__inputNode__d.csv")
    otto = {f"{a}:{b}": round(float(x), 1) for a, b, x in zip(r[0][2:], r[1][2:], r[2][2:])}
    st = dict(zip(*lue(d / "storage_capacity__d.csv")[:2]))
    kap = {r[0]: {"olemassa": float(r[3] or 0), "investoitu": float(r[4] or 0)}
           for r in lue(d / "unit_capacity__d.csv")[1:] if r}
    return {
        "kustannukset_meur_v": c,
        "kayttokulu_meur_v": c["commodity_cost"] + c["commodity_sales"] + c["other operational"],
        "lampo_mwh": lampo,
        "otto_mwh": otto,
        "yksikot_mw": kap,
        "kokonaiskulu_meur_v": sum(c.get(k, 0.0) for k in KUSTANNUKSET if "slack" not in k),
        "varasto_mwh": {"olemassa": float(st["existing"] or 0), "investoitu": float(st["invested"] or 0),
                        "yht": float(st["total"] or 0)},
        "sha256_annualized_costs": hashlib.sha256((d / "annualized_costs__d.csv").read_bytes()).hexdigest(),
    }


def main() -> None:
    juuri, out, *skenaariot = sys.argv[1:]
    tulos = {s: kokoa(Path(juuri), s) for s in skenaariot}
    Path(out).write_text(json.dumps(tulos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({s: round(t["kayttokulu_meur_v"], 3) for s, t in tulos.items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
