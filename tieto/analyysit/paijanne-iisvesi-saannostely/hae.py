#!/usr/bin/env python3
"""Hakee ennakkokirjauksen sarjat SYKE Hydrologiarajapinnasta aci-nve-proxyn kautta data/-kansioon.
Vain standardikirjasto. Ajo: python3 hae.py
"""
import datetime as dt
import json
import pathlib
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
PROXY = 'https://aci-nve-proxy.ruotsalainen-marko.workers.dev/syke'
UA = {'User-Agent': 'ACI-research/1.0 (aethercontinuity.org)'}
SARJAT = [('Vedenkorkeus', 1966), ('Vedenkorkeus', 2029), ('Vedenkorkeus', 2030),
          ('Virtaama', 1006), ('Virtaama', 1005), ('Virtaama', 1032), ('Virtaama', 1034), ('Virtaama', 1033)]


def page(entity, paikka, skip, top=10000):
    q = urllib.parse.urlencode({'entity': entity, '$filter': f'Paikka_Id eq {paikka}', '$orderby': 'Aika asc',
                                '$select': 'Aika,Arvo', '$top': str(top), '$skip': str(skip)})
    req = urllib.request.Request(f'{PROXY}?{q}', headers=UA)
    for yritys in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r).get('value', [])
        except Exception:
            if yritys == 3:
                raise
            time.sleep(5 * (yritys + 1))


def main():
    out = ROOT / 'data'
    out.mkdir(exist_ok=True)
    for entity, paikka in SARJAT:
        rows, skip = [], 0
        while True:
            v = page(entity, paikka, skip)
            rows += v
            if not v:
                break
            skip += len(v)
            time.sleep(1)
        path = out / f'syke_{entity.lower()}_{paikka}.json'
        path.write_text(json.dumps({'entity': entity, 'Paikka_Id': paikka,
                                    '_haettu': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'),
                                    '_lahde': PROXY, 'value': rows}, ensure_ascii=False, separators=(',', ':')))
        print(entity, paikka, len(rows), rows[0]['Aika'][:10] if rows else '-', rows[-1]['Aika'][:10] if rows else '-')


if __name__ == '__main__':
    main()
