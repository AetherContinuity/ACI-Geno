"""K-PÄÄTÖS v0.3: mittari 1 (poikkeama 2).

Tunneittainen ajojärjestys muuttuvan kustannuksen mukaan (menetelmä A:n
lämmön rajakustannus), sama ajo kummallekin kohdistusmenetelmälle:
  A  hyvitys: CHP:n ja moottoreiden sähkö vähennetään tuntihinnalla
  B  hyödynjako: CHP:n ja moottoreiden kustannus jaetaan lämmölle osuudella
     (Q/eta_l) / (Q/eta_l + E/eta_s), ei sähkötuloa
Kaikki luvut rekisteristä. Puuttuva kustannuserä kirjataan listaan 'missing',
ja silloin tulos on alaraja (osasumma).

Rajaukset: lämpöjohtoinen ajo (moottorit eivät aja pelkän sähkön takia),
VolagHy- ja Mustakorpi-lämpö otetaan ensin hinnatta (?), SMR ensin,
olemassa olevan CHP:n ja varakattiloiden kiinteät kulut ja pääoma puuttuvat
kaikista strategioista samalla tavalla (paitsi P1:n modernisointi), PtX:n
lämmöntalteenotto ei mukana. Kysyntä 2024-säällä (huippusovitus v0.2);
hintavuosi 2025 käyttää samaa kysyntää.
"""
from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

import run_k_paatos as k

LAB = Path(__file__).resolve().parents[1]


def read_prices(path):
    with open(path) as f:
        return {datetime.fromisoformat(r["timestamp_utc"].replace("Z", "+00:00")): float(r["price_eur_mwh"]) for r in csv.DictReader(f)}


def annuity(reg, years):
    r = reg.get("discount_rate")
    return r / (1 - (1 + r) ** -years)


def grid_fee(reg, t):
    lo, hi = reg.get("grid_energy_fee_eur_mwh", "low"), reg.get("grid_energy_fee_eur_mwh", "high")
    # talviarkipäivä 7–21 Suomen aikaa (UTC+2): joulu–helmi, ma–pe, 5–19 UTC
    return hi if t.month in (12, 1, 2) and t.weekday() < 5 and 5 <= t.hour < 19 else lo


def heat_share(q, e, reg):
    a = q / reg.get("benefit_alloc_eta_heat")
    b = e / reg.get("benefit_alloc_eta_power")
    return a / (a + b)


def evaluate(reg, strategy, state, pts, prices, year, corner):
    """Palauttaa vuosikustannuksen kummallakin menetelmällä (EUR) ja puuttuvat erät."""
    if strategy == "P4b" and not state["volaghy"]:
        return None
    u = k.units(reg, strategy, state)
    season = {int(m) for m in reg.get("mustakorpi_heat_months").split(",")}
    v = corner  # "low" / "high"
    wood = reg.get(f"woodchip_eur_mwh_{year}")
    lfo = reg.get(f"lfo_eur_mwh_{year}")
    gas = reg.get(f"natural_gas_eur_mwh_{year}") + reg.get("lng_delivery_premium_eur_mwh", v) + reg.get("gas_chp_tax_eur_mwh")
    eua = reg.get(f"eua_eur_t_{year}")
    gas_eff = gas + eua * 0.2016 if strategy in ("P6",) else gas  # LNG fossiilinen: 56,1 t/TJ ≈ 0,2016 t/MWh
    tax2 = reg.get("electricity_tax_class2_eur_mwh")
    el_eff, heat_eff = reg.get("engine_el_eff"), reg.get("engine_heat_eff")
    vom = reg.get("engine_vom_eur_per_mwh_el")
    fuel_of = {"HP2": reg.get("hp2_rated_fuel_mw"), "HP3": reg.get("hp3_rated_fuel_mw")}
    missing = []
    A = B = 0.0
    engine_fuel = 0.0
    smr_th = sum(x["th"] for x in u.values() if x["kind"] == "smr")
    smr_absorbed = 0.0
    for t, h, _ in pts:
        p = prices[t]
        rest = h
        for name, x in u.items():  # ottopakko: SMR ja ulkoinen lämpö
            if x["kind"] in ("smr", "ext") or (x["kind"] == "ext_season" and t.month in season):
                q = min(x["th"], rest); rest -= q
                if x["kind"] == "smr":
                    smr_absorbed += q
        offers = []
        for name, x in u.items():
            if x["kind"] == "chp":
                f = fuel_of[name] / x["th"]
                c = wood * f - p * x["el"] / x["th"]
                offers.append((c, name, x, wood * f, x["el"] / x["th"]))
            elif x["kind"] == "engine":
                fuel_price = gas_eff if strategy in ("P4", "P6") else None
                if fuel_price is None:  # P4b metanoli
                    c = -p * el_eff / heat_eff + vom * el_eff / heat_eff
                    offers.append((c, name, x, None, el_eff / heat_eff))
                else:
                    c = fuel_price / heat_eff + vom * el_eff / heat_eff - p * el_eff / heat_eff
                    offers.append((c, name, x, fuel_price / heat_eff + vom * el_eff / heat_eff, el_eff / heat_eff))
            elif x["kind"] == "eboiler":
                c = (p + grid_fee(reg, t) + tax2) / reg.get("eboiler_eff")
                offers.append((c, name, x, c, 0.0))
            elif x["kind"] == "reserve":
                c = lfo / reg.get("reserve_boiler_eff")
                offers.append((c, name, x, c, 0.0))
        for c, name, x, gross, el_per_th in sorted(offers, key=lambda o: o[0]):
            if rest <= 0:
                break
            q = min(x["th"], rest); rest -= q
            if x["kind"] == "chp":
                A += q * c
                B += q * gross * heat_share(x["th"], x["el"], reg)
            elif x["kind"] == "engine":
                engine_fuel += q / heat_eff
                credit = p * el_per_th
                if gross is None:
                    A += q * (vom * el_per_th - credit)
                    B += q * vom * el_per_th * heat_share(x["th"], x["el"], reg)
                else:
                    A += q * (gross - credit)
                    B += q * gross * heat_share(x["th"], x["el"], reg)
            else:
                A += q * c; B += q * c
        if rest > 1e-6:
            missing.append("lämpövaje")
    if any(x["kind"] in ("ext", "ext_season") for x in u.values()):
        missing.append("ostolämmön hinta (VolagHy/Mustakorpi)")
    if strategy == "P4b" and engine_fuel > 0:
        missing.append("metanolin hinta")
    # Pääoma ja kiinteät
    cap = 0.0
    eng_kw = sum(x["el"] for x in u.values() if x["kind"] == "engine") * 1000
    life = reg.get("asset_lifetime_y")
    ann = annuity(reg, life)
    eng_share = heat_share(1.0, el_eff / heat_eff, reg) if eng_kw else 0.0
    eng_fixed = (reg.get("engine_capex_eur_per_kwe", v) * ann + reg.get("engine_fom_eur_per_kw_y")) * eng_kw
    lng_m3 = reg.get("satama_storage_mwh") / 13.89 / 0.45 / 0.85
    capA = capB = 0.0
    if strategy in ("P4", "P6"):
        tank = reg.get("lng_tank_capex_eur_per_m3", v) * lng_m3 * ann
        capA += eng_fixed + tank; capB += (eng_fixed + tank) * eng_share
    if strategy == "P4b":
        tank = reg.get("methanol_tank_capex_eur_per_gwh") * reg.get("satama_storage_mwh") / 1000 * ann
        capA += eng_fixed + tank; capB += (eng_fixed + tank) * eng_share
    if strategy == "P4":
        ely = reg.get("electrolysis_capex_eur_per_kw", v) * reg.get("satama_electrolysis_mw") * 1000
        meth = reg.get("methanation_capex_eur_per_kw_ch4", v) * reg.get("satama_methanation_kg_ch4_h") * 13.89
        cc = reg.get("co2_capture_capex_eur", v)
        chain = (ely + meth + cc) * ann
        # oma polttoaine halvimmilla tunneilla: korvaa ostetun LNG:n polttoainekulun
        need_el = engine_fuel / reg.get("ptx_chain_eff_ch4_per_el")
        cap_mw = reg.get("satama_electrolysis_mw")
        hours = sorted(prices.values())
        n = int(need_el // cap_mw) + 1
        own = min(need_el, cap_mw * len(hours))
        el_cost = sum(hours[:n]) / max(n, 1) * own + (reg.get("grid_energy_fee_eur_mwh", "low") + tax2) * own
        fuel_saved = engine_fuel * gas  # P4: ei ostettua LNG:tä
        delta = chain + el_cost - fuel_saved
        capA += chain + el_cost - fuel_saved
        capB += (chain + el_cost - fuel_saved) * eng_share
        missing.append("nesteytyslaitos")
    if strategy == "P2" and smr_th:
        smr = reg.get("smr_foak_capex_eur", v) * annuity(reg, reg.get("smr_lifetime_y"))
        capA += smr; capB += smr
        missing.append("SMR:n käyttö- ja polttoainekulut")
    if strategy in ("P3", "P5a", "P5b") and smr_th:
        floor = {"low": reg.get("smr_series_capex_eur", "low"), "high": reg.get("smr_foak_capex_eur", "high")}[v]
        price = floor * annuity(reg, reg.get("smr_lifetime_y")) / reg.get("ldr50_unit_mwh_per_y")
        vol = smr_th * len(pts) if strategy in ("P3", "P5a") else smr_absorbed
        capA += price * vol; capB += price * vol
        missing.append("HaaS-hinnasta vain pääoman alaraja")
    if strategy == "P1":
        missing.append("HP2:n modernisointi")
    return dict(A=A + capA, B=B + capB, missing=sorted(set(missing)), engine_fuel_mwh=round(engine_fuel))


def run(reg, pts, price_files):
    states = []
    for m in (True, False):
        for vv in (True, False):
            for s in k.SMR_STATES:
                for rec in k.HEAT_RECOVERY:
                    if not m and rec != 0.0:
                        continue
                    states.append(dict(mustakorpi=m, volaghy=vv, smr=s, recovery=rec))
    demand = sum(h for _, h, _ in pts)
    out = {}
    for year, path in price_files.items():
        prices = read_prices(path)
        shifted = {}
        for t, _, _ in pts:  # kysyntä 2024-säällä, hinta samasta kalenteriajasta hintavuonna
            try:
                tt = t.replace(year=year)
            except ValueError:
                tt = t.replace(year=year, day=28)
            shifted[t] = prices.get(tt, prices.get(tt.replace(hour=0)))
        for st in states:
            sk = f"M{int(st['mustakorpi'])}-V{int(st['volaghy'])}-R{st['smr']}-h{st['recovery']}"
            for p in k.STRATEGIES:
                res = {}
                for corner in ("low", "high"):
                    r = evaluate(reg, p, st, pts, shifted, year, corner)
                    if r is None:
                        break
                    res[corner] = r
                if not res:
                    continue
                out.setdefault(str(year), {}).setdefault(sk, {})[p] = dict(
                    A_eur_mwh=[round(res["low"]["A"] / demand, 2), round(res["high"]["A"] / demand, 2)],
                    B_eur_mwh=[round(res["low"]["B"] / demand, 2), round(res["high"]["B"] / demand, 2)],
                    missing=res["low"]["missing"], engine_fuel_mwh=res["low"]["engine_fuel_mwh"])
    return out


def verdicts(m1):
    """H2 ja H4 mittarilla 1 kummallakin menetelmällä. Osasumma = alaraja (yläraja ääretön)."""
    res = {}
    for meth in ("A", "B"):
        best_by_state, p5 = {}, {}
        for year, states in m1.items():
            for sk, strat in states.items():
                iv = {}
                for p, r in strat.items():
                    lo, hi = r[f"{meth}_eur_mwh"]
                    if r["missing"] and any(x != "lämpövaje" for x in r["missing"]):
                        hi = float("inf")
                    iv[p] = (lo, hi)
                winner = [p for p in iv if all(iv[p][1] < iv[q][0] for q in iv if q != p)]
                best_by_state[f"{year}/{sk}"] = winner[0] if winner else None
                a, b = iv.get("P5a"), iv.get("P5b")
                if a and b:
                    p5[f"{year}/{sk}"] = ("sama" if a == b else "P5b<P5a" if b[1] < a[0] else "P5a<P5b" if a[1] < b[0] else "määrittämätön")
        determined = {s: w for s, w in best_by_state.items() if w}
        dominant = None
        if determined and len(determined) == len(best_by_state) and len(set(determined.values())) == 1:
            dominant = next(iter(determined.values()))
        res[meth] = dict(
            h2_states_with_determined_best=len(determined), h2_states_total=len(best_by_state),
            h2_best_counts={w: list(determined.values()).count(w) for w in set(determined.values())},
            h2_dominant=dominant,
            h2_verdict=("kumoutuu" if dominant else "vahvistuu" if len(set(determined.values())) > 1 else "ratkaisematon"),
            h4_order_counts={o: list(p5.values()).count(o) for o in set(p5.values())},
            h4_verdict=("vahvistuu" if any(o in ("P5b<P5a", "P5a<P5b") for o in p5.values())
                        else "kumoutuu" if all(o == "sama" for o in p5.values()) else "ratkaisematon"))
    return res


def main():
    import argparse, json
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); a = ap.parse_args()
    reg = k.Registry()
    cal, _ = k.read_weather(LAB.parent / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    pts, _ = k.demand_series(reg, cal, cal, k.peak_matched_base(reg, cal))
    files = {y: LAB / f"tieto/syotteet/spot-fi-{y}.csv" for y in (2024, 2025)}
    m1 = run(reg, pts, files)
    out = dict(experiment="K-PÄÄTÖS v0.3 mittari 1", preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-1.md", "K-PAATOS-poikkeama-2.md"],
               unit="EUR/MWh verkkoon toimitettua lämpöä, [kulma low, kulma high]", m1=m1, verdicts=verdicts(m1),
               limitations=[l.strip() for l in __doc__.split("Rajaukset:")[1].split("\n") if l.strip()],
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "k-paatos-v0.3-m1.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out["verdicts"], ensure_ascii=False, indent=1)); print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
