# Aether Continuity Institute

Work Package · SM-024-RP / TP 1.3 · OM-10E · Alueellinen tutkimusohjelma

| | | |
|---|---|---|
| Status | Meter definition, working version 0.1 | |
| Language | FI | |
| Date | 2026-12-01 | |
| Parent | SM-024-RP-TP13-OM10-P4-independence-analysis.md (§ 4) | |
| Relates to | OM10-P1–P3; OM10-P2 CASE-01; SM-024 (Working Draft v0.4) | |
| Method | Metric definition: two-level count per disruption class, with an explicit capacity-freeness test and fill-in protocol. | |

# OM-10E — Effective independent alternatives per disruption class (työversio 0.1)

## § 1 Määritelmä

OM-10E on häiriöluokittain laskettava kaksitasoinen suure. Yhdelle häiriöluokalle H:

* **EIC(H)** — *effective independent connections*: niiden yhteyksien määrä, jotka häiriöluokassa H säilyttävät toimintakykynsä (reitti kulkee, operaatio suoritetaan).
* **EIC-free(H)** — niiden EIC(H)-yhteyksien määrä, joiden on lisäksi näytetty olevan **kapasiteettiltaan vapaita** häiriöhetkellä: kykenevät ottamaan vastaan lisävirtaa siirtyvää liikennettä aikatauluikkunoissa.

Nimellismäärä N = 3 (Y1 Suomenlahti, Y2 Merenkurkku, Y3 Haaparanta) ei ole mittaustulos. Raportointimuoto on aina `N / EIC(H) / EIC-free(H)`, jolloin nimellisredundanssi ja todellinen redundanssi näkyvät samalla rivillä.

## § 2 Kapasiteettivapauden testi (P2 § D, viisiosainen)

EIC-free-lukuun otetaan yhteys vain, kun seuraavat on näytetty:

1. **Fyysinen kapasiteetti** — reitti ja kalusto olemassa [M].
2. **Ajallinen kapasiteetti** — vapaa kapasiteetti juuri häiriöhetken aikatauluikkunoissa; mittayksikkö Trafikverketin max 2 timmar -kirjanpito, ei 24 h -keskiarvo.
3. **Kaupallinen kapasiteetti** — kapasiteetti varattavissa, ei sopimussidottu.
4. **Operatiivinen kapasiteetti** — kalusto, henkilöstö ja käsittelykyky häiriöhetkellä.
5. **Yhteisvikautuminen** — ei altistu samalle häiriölle (P4 § 1:n jaetut vikatekijät).

Jos kohta 2–5:stä kukaan puuttuu, yhteys laskee EIC(H):een muttei EIC-free(H):een ja puuttuva kohta kirjataan [—].

## § 3 Alkuarvot häiriöluokittain (P4 § 2:sta, täydennettäväksi)

| Häiriöluokka | N | EIC | EIC-free | Avoin kohta (blokkaa EIC-freen) |
|---|---|---|---|---|
| Suomen satamien lakko | 3 | 2 [M, CASE-01 2024] | 1 [A] | Y3-ketjun kaupallinen kapasiteetti; Y2:n vapaat kaistametrit |
| Suomenlahden paikallinen turvallisuushäiriö | 3 | 2 [A] | [—] | GNSS-häiriöiden maantieteellinen kattavuus; Y2/Y3-kapasiteetti |
| Suomenlahden ylitysten laaja keskeytys | 3 | 2 [A] | [—] | Y2:n vapaat kaistametrit [—]; Y3-ketju P3:n mukaan täynnä |
| Talvihäiriö + murtajaresurssien niukkuus | 3 | 1 [M, Väylävirasto 2025–2026] | [—] | Y3-ketjukapasiteetti; murtaja-avun ajallinen ikkuna |
| Sähköjärjestelmän häiriö SE1/pohjoinen | 3 | [—] | [—] | Selviytymiskysymys epäselvä P4:ssä; ratasähköistysriippuvuus |
| Ruotsin rataverkon katko (Boden-ketju) | 3 | 2 [A] | [—] | Merellinen jatko (satamakapasiteetti) näyttämättä |

Luku [A] on arvio jaetun tekijän näytön perusteella; [—] tarkoittaa, ettei näyttöä ole eikä EIC-freen laskeminen ole perusteltua ennen EIC:n vahvistamista.

## § 4 Täyttöprotokolla ja tietovaatimukset

EIC-freen täyttö vaatii per häiriöluokka ja per yhteys:

* **Y2 (Merenkurkku):** Wasalinen kaistametrikirjanpito häirikausittain (varautumiskapasiteetti), aikatauluikkunajakauma.
* **Y3 (Haaparanta-ketju):** Trafikverketin tågplan- ja kapacitetsmodellirivit Boden–Haparanda–Tornio (tågplan 45691-osuus vahvistettu TRV008:sta, P3-REF); Kapacitetsstrategi Tågplan 2029:n avoimien TCR:ien rivit (osaviite 3.2.9 edelleen avoin, P3-REF); vapaan kaupallisen kapasiteetin näyttö rajanylityksessä (avoin).
* **Y1 (Suomenlahti):** satamien häiriökapasiteetti (Hanko/Vuosaari-ketjut) ja CASE-01:n 2024-jälkitarkistus.

Täyttö tehdään riviviitteillä alkuperäis-PDF:istä; raakadatapätkät tallennetaan analyysikansioon (työpöytäsovelluksessa, kun se on saatavilla järjestelmässä).

## § 5 Raportointi ja kynnys

* Mittaririvin esitys: `H: N=3, EIC=x [merkintä], EIC-free=y [merkintä]`; avoimet kohdat listataan samalla rivillä.
* **Kriittinen kynnys (työoletus, [A]):** EIC-free(H) = 0 tarkoittaa, että redundanssi on häiriöluokassa H nimellistä: reitit olemassa mutta lisävirta ei mahdu. Talvihäiriöluokka on P4:n perusteella lähimpänä tätä kynnystä (EIC = 1 ja sen ketjukapasiteetti P3:n mukaan sidottu).
* OM-10E ei tuoda SM-024:n emomuistioon ennen kuin EIC-free on täytetty vähintään kahdessa häiriöluokassa [M]-näytöllä (sama sääntö kuin P2→P4-esityksessä).

## § 6 Lähteet

* OM-10-P4 § 2 ja § 4 (riippumattomuusmatrix, mittariehdotus); OM-10-P2 § D (viisiosainen testi); OM-10-P3 ja P3-REF 2026-11-30 (kapasiteettinäytöt ja lähdeviitteet; tågplan 45691 vahvistettu TRV008:sta; kaksituntinen mittari Trafikverketille atribuoitu, New North WP4 tukeva lähde)
* CASE-01 § 7 ja § 9 (häiriöluokitus; 2024-lakon todistettu selviytyminen)
* Väylävirasto (jäänmurtoraportointi 2025–2026), Traficom (GNSS/AIS-häiriöt), Wasaline (kaistametrit), Trafikverket (tågplan, Kapacitetsstrategi T29, max 2 timmar -kirjanpito)

*Merkinnät: [M]/[L]/[A]/[—] SM-024-RP:n käytännön mukaisesti. Tämä paperi määrittelee mittarin, ei mittaa mitään lopullisesti; § 3:n alkuarvot ovat perintää P4:stä ja korvautuvat täyttöprotokollan tuloksilla.*