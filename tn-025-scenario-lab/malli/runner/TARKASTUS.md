# Koordinaattorin tarkastus, kierros 2

Rakentaja: ChatGPT. Arkkitehti: Claude. Tarkastaja: Kimi (ogas3 katselmointi-ajo 46947393640, 2.12.2026).
Tarkastettu commit 4ff80db; testiajo Actions 46947069864: 59/59 OK.
Kimin lausunto muuttumattomana: `raaka/kimi-tarkastus-2026-12-02.md` (sha256 `d35dfcc6…894f08b9`).
Lausunto ei ole mittaus; alla jokainen löydös on tarkistettu koodia vasten (Claude, arkkitehti).

## Tarkastajan arvio

EI HYVÄKSYTTÄVISSÄ. Käsinlaskut R-01, R-02, R-03 ja R-05 täsmäävät sopimukseen ja testeihin.
`s1_v02_scenario` vastaa v0.2:n arvoja kaikissa käytössä olevissa kentissä.

## Löydökset, tarkistettu

| Nro | Kimi | Tarkistus | Korjaus |
|---|---|---|---|
| 1 | ESTÄVÄ | Vahvistettu. `hour.py:86–87` vertaa hintaa myös `enabled=False`-lähteelle; hinta `None` → `TypeError`. S1-skenaarioissa ei laukea (sähkökattila vaatii hinnan aina). | Vertailu vain, kun lähde on käytössä. Testi. |
| 2 | EI-ESTÄVÄ | Vahvistettu. R-03 ajaa `run_hour`ia käsin; `run_series`in varastonsiirto, offset ja `first_depletion_utc` jäävät testaamatta. | R-03 myös `run_series`illä; assertoi offset 0,2244897959 h ja aikaleima. |
| 3 | EI-ESTÄVÄ | Vahvistettu. R-05:ssä polttoainevirrat ovat nollia, joten kestoskaalaus ei näy. | Lisätapaus, jossa VE2 käy kestolla 0,25 h. |
| 4 | EI-ESTÄVÄ | Vahvistettu, ja se on sopimuspoikkeama: sopimus R-06 vaatii S1a:n, testi käyttää `_scenario()`a. `s1_v02_scenario`a ei kutsuta missään testissä. | R-06 S1a:lla. |
| 5 | EI-ESTÄVÄ | Vahvistettu. `linked_load_mw` ja `<lähde>_sahko`-erät ilman omaa assertia. | Assertit R-01:een; linked_load-testi. |
| 6 | EI-ESTÄVÄ | Vahvistettu. Oletuspolku `fuel.step_storage` ilman runner-testiä. | Yksi testi ilman injektiota. |
| 7 | EI-ESTÄVÄ | Vahvistettu. R-04 kattaa vain `None`n. | NaN ja inf. |
| 8 | HUOMIO | Vahvistettu, ei vaikutusta: pois kytketyn VolagHyn kentät 0/None. | Ei vaadita. |

Arkkitehdin luokitus: löydös 1 ja 4 ovat sopimusrikkoja ja estävät. 2, 3, 5, 6 ja 7 ovat testiaukkoja,
jotka korjataan samalla, koska ne ovat halpoja ja juuri niissä rikkinäinen koodi menisi läpi.
Korjaus rakentajalta (ChatGPT) uutena committina; tämän jälkeen testiajo ja tarkastajan uusinta löydösten 1–7 osalta.
