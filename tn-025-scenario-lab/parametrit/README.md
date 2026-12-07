# TN-025 parametrirekisteri

`rekisteri-v0.1.json` on K-PÄÄTÖKSEN ([ennakkokirjaus](../K-PAATOS-ennakkokirjaus-v0.1.md)) lukujen ainoa lähde. `resolveri.py` lukee sen.

- Jokaisella luvulla on yksikkö, luokka (O/P/S/A/H/?) ja lähde. Luokan `?` luvulla ei ole arvoa eikä lähdettä.
- `get(id, variant)` on pakollinen luku: rekisteröimätön tunnus, luokka `?` tai puuttuva variantti on virhe.
- `optional(id)` palauttaa luokan `?` luvulle `None`; kutsuja raportoi tuloksen osasummana eikä korvaa puutetta nollalla.
- Vaihteluvälin parametrilta (esim. `smr_foak_capex_eur`) on pyydettävä `low` tai `high`. Keskikohta ei ole odotusarvo.
- `snapshot()` palauttaa ajossa käytetyt luvut ja niiden SHA256:n; tallennetaan ajon tuloksen mukana.

Vanhoja S1/S2-moduuleja ei ole vielä siirretty rekisteriin; niiden kovakoodatut luvut on lueteltu [S2:n parametrikatselmuksessa](../s2/PARAMETER-INTEGRATION-AUDIT-2026-12-07.md). Uudet K-PÄÄTÖS-ajot käyttävät vain rekisteriä.

Avoimet (`?`): HP2:n modernisoinnin CAPEX ja läpimenoaika, SMR:n rakentamislupavuosi, HaaS-lämmön hinta. Ne on täytettävä tai kirjattava vaihteluväleinä ennen K-PÄÄTÖKSEN ajoa.
