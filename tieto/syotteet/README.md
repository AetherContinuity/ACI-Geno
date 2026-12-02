# Syötekerros

Julkaistavat syötteet mallille (tieto/CONTRACT.md §3). Jokaisella aineistolla on manifesti
`<aineisto_id>.json` (skeema `tn025-syote/1`) ja tarvittaessa data `<aineisto_id>.csv`.

- Manifestin `haku_id` löytyy hakulokista `tieto/loki/haut.jsonl`.
- `sha256` on CSV-tiedoston tiiviste; validaattori laskee sen uudelleen.
- `provenienssi.aineistolaji` erottaa havainnon, reanalyysin, lasketun ja ennusteen.
  Reanalyysi paikallisen havainnon sijaisena on luokkaa A, ei O.
- Syöte ei kytkeydy malliin automaattisesti. Mallin käyttöönotto on erillinen, katselmoitava muutos,
  jossa kuluttaja nimeää `aineisto_id`:n ja manifestin tiivisteen.
- Ei UMM-aineistoa, ei off-record-aineistoa, ei talvimerenkulun yksittäistapahtumia.

Tarkistus: `python3 tieto/tools/validoi_tieto.py --repo-juuri .`
