# Aether Continuity Institute

Work Package · SM-024-RP / TP 1.3 · OM-10-P4 · Alueellinen tutkimusohjelma

| | |
|---|---|
| Status | Independence analysis, working version 0.1 |
| Language | FI |
| Date | 2026-11-30 |
| Parent | SM-024-RP-TP13-OM10-P2-CASE-01-labour-vs-infrastructure.md (§ 7 ESN) |
| Relates to | SM-024-RP-TP13-OM10-P1-pilot.md; OM10-P2 (dependency register); OM10-P3 (capacity check); SM-024 (Working Draft v0.4) |
| Method | Common-mode analysis: three parallel external substitution connections × shared failure factors. The question is not how many routes exist but how many disruption classes cut more than one of them simultaneously. |
| Research question | Moniko häiriöluokista katkaisee enemmän kuin yhden kolmesta rinnakkaisesta yhteydestä samanaikaisesti? |

# OM-10-P4 — Kolmen rinnakkaisen yhteyden riippumattomuusanalyysi

Tutkittava joukko on CASE-01:n § 7:n nimeämät rinnakkaiset yhteydet:

* **Y1 — Suomenlahden ylitys** (Suomen satamat + lauttaliikenne Tallinnaan/Muugaan, jatko Via Balticaa)
* **Y2 — Merenkurkku** (Wasaline/Aurora Botnia Vaasa–Uumaja, jatko Ruotsin rataverkkoon)
* **Y3 — Ruotsin maantieyhteys** (Pohjois-Suomi–Haaparanta–Ruotsi, jatko Ruotsin rataverkkoon tai E4/E18 etelään)

Tarkastelu nojaa CASE-01:n ESN-määritelmään: Suomen logistinen redundanssi on osittain ulkoistettu kansainvälisille markkinoille, joten riippumattomuus on arvioitava niiden yhteyksien varassa, joita tämä ulkoinen korvausverkko käyttää.

## § 1 Jaetut vikatekijät (common-mode)

| Jaettu tekijä | Y1 | Y2 | Y3 | Näyttö |
|---|---|---|---|---|
| Perämeren ja Suomenlahden jäätilanne (jäänmurtajaresurssit) | Osittain (Suomenlahti jäässä ankarampina talvina) | Kyllä (Merenkurkun jää) | Ei (maasilta) | Väylävirasto asettaa avustusrajoitukset **Tornion, Kemin ja Oulun satamiin samanaikaisesti** talven 2025–2026 ensimmäisissä rajoituksissa; jäänmurtaja-apu keskimäärin 4 tunnin sisällä; ruotsalaiset murtajat avustavat samaa merialuetta [M] |
| GNSS- ja AIS-häiriöt | Kyllä | Kyllä | Ei (maantie) | Traficom: häiriöt jatkuneet keväästä 2024, erityisesti itäinen Suomenlahti, kasvaneet 2026; Suomen–Viron yhteinen merivaroitus [M] |
| Itämeren turvallisuustilanne (iskut, kaapelivauriot, varjolaivasto) | Kyllä | Osittain (Pohjanlahdi/Selkämeri eri merialue, mutta sama operatiivinen ympäristö) | Ei | Sparta II -alusisku Suomenlahdella 11/2026 [M]; CASE-01 § 8 |
| Sähköjärjestelmä (SE1 + Suomen pohjoinen) | Välillinen | Kyllä (Uumajan ympäristö SE1:ssä; Aurora Linen riippuvuus molempiin suuntiin) | Kyllä (samoihin sähköalueisiin nojaava rata) | SM-024 § 07: SE1 ylijäämä 14 → −1 TWh 2030 [M]; Aurora Line ~800/900 MW [M] |
| Työvoimahäiriöt (suomalainen työtaistelu) | Kyllä (satamat) | Osittain (satamat Vaskiluodossa) | Osittain (terminaalit, ei ruotsalainen puoli) | 2023–2024 tapaukset [M] |
| Ruotsin rataverkon kapasiteetti (Malmbanan/Boden–Vännäs) | Välillinen | Kyllä (jatko Uumajasta pohjoiseen) | Kyllä (Haaparanta–Boden) | P3: 2 h -ikkuna >80 %; ei vaihtoreittiä Vännäs–Luleå; 91 junaa/vrk Luleå–Boden 2030 [M] |

## § 2 Riippumattomuusmatrix häiriöluokittain (CASE-01 § 7:n luokat)

| Häiriöluokka | Y1 | Y2 | Y3 | Selviydytetäänkö jollain yhteydellä? |
|---|---|---|---|---|
| Suomen satamien lakko | Katkos | Osittain käytettävissä | Osittain käytettävissä | Kyllä (2024 todistettu; Via Baltica + Pohjoinen) |
| Suomenlahden paikallinen turvallisuushäiriö | Rajoitettu | Käytettävissä (eri merialue) | Käytettävissä | Kyllä, jos GNSS-häiriöt eivät ulotu |
| Suomenlahden ylitysten laaja keskeytys | Katkos | Käytettävissä (jäätilanteen salliessa) | Käytettävissä (ruotsalainen ketju) | Kyllä rajatusti: Y3:n pohjoisketjun kapasiteetti osoitettu olemattomaksi (P3), Y2:n vapaat kaistametrit tuntemattomat [—] |
| Talvihäiriö + jäänmurtajaresurssien niukkuus | Rajoitettu | Rajoitettu | Käytettävissä | Osittain: vain Y3 on jääriippumaton, mutta sen ketjukapasiteetti on P3:n mukaan täynnä |
| Sähköjärjestelmän häiriö SE1/pohjoinen | Välillinen | Rajoitettu | Rajoitettu (rata sähköistetty) | Epäselvä [—] |
| Ruotsin rataverkon katko (Boden-ketju) | Osittain (ei ratayhteyttä Y1:ssä) | Rajoitettu | Katkos | Osittain: Y1 ja Y2 toimivat merellisesti |

## § 3 Havainnot

1. **Yhteyksien lukumäärä on kolme, mutta täysin riippumattomia yhteyksiä on enintään yksi.** Y1 ja Y2 jakavat jäänmurtajaresurssit, GNSS-häiriöt ja Itämeren operatiivisen ympäristön eriasteisesti; Y2 ja Y3 jakavat Ruotsin rataverkon pohjoisketjun; Y3 on ainoa, joka on jääriippumaton, mutta juuri sen ketjukapasiteetti on P3:n mukaan sidottu (Malmbanan 2 h -ikkuna, ei vaihtoreittiä Vännäs–Luleå).
2. **Talvihäiriö on tähän mennessä kattavin yksittäinen yhteisvikatekijä:** se rajoittaa sekä Y1:tä (Suomenlahden jää, T1-ennakkokirjaus SM-024:ssä) että Y2:tä (Merenkurkun jää), ja vapautuu vain Y3, jonka kapasiteetti on muuten sidottu. Tämä on konkreettinen muoto havainnolle, jonka mukaan redundanssi voi olla nimellisesti olemassa mutta käyttökelvoton juuri silloin kun sitä tarvitaan (P2 § E).
3. **Vuoden 2024 lakko testasi vain luokkaa 1.** Se ei testannut talvihäiriötä, sähköhäiriötä eikä Ruotsin rataverkon katkoa. Siksi vuoden 2024 sopeutumiskyky ei ole suora näyttö järjestelmän yleisestä redundanssista.
4. **Päätösvalta jaetuissa tekijöissä puuttuu.** Jäänmurtajaresurssit ovat Väyläviraston ja Sjöfartsverketin koordinoimia, GNSS-häiriötilanne viranomaistiedonantoin hallittua, Ruotsin rataverkon kapasiteetti Trafikverketin hallinnassa — mikään toimija ei arvioi näiden yhteisvaikutusta Suomen ulkoiseen korvauskykyyn. Tämä on OM-4/OM-9:n (SM-024-RP) kolmitasoisen omistajuusmallin suora ilmentymä.

## § 4 Johtopäätös (työversio)

Kolmen rinnakkaisen yhteyden olemassaolo ei takaa redundanssia, koska jaetut vikatekijät (jää, GNSS, Ruotsin rataverkon pohjoisketju, sähköjärjestelmä) leikkaavat yhteyksien riippumattomuutta häiriöluokittain. Kussakin häiriöluokassa käytettävissä olevien yhteyksien todellinen määrä on 1–2, ei 3, ja käytettävissä olevan kapasiteetin osuus alkuperäisestä virrasta on tuntematon kaikissa luokissa paitsi luokassa 1 (2024: osittainen, mutta osittain tuotannon pysäytykseen perustuva, CASE-01 § 9).

Tämä on OM-10:n ensimmäinen kvantifioitavissa oleva tulos: **riippumattomien yhteyksien todellinen lukumäärä häiriöluokittain on mitattava suure, joka eroaa reittien nimellismäärästä.** Ehdotettu mittarimuoto OM-10E: "effective independent alternatives per disruption class" — jokaiselle häiriöluokalle lasketaan, montako yhteyttä säilyttää toimintakykynsä ja montako niistä on kapasiteetiltaan vapaa.

## § 5 Lähteet

* Väylävirasto — talven 2025–2026 jäänmurtoraportointi: ensimmäiset avustusrajoitukset Tornio, Kemi, Oulu (24.11. alkaen), Zeus of Finland, jääluokka II ja dwt-minimit; talvimerenkulun ohje 2025–2026
* Arctia — jäänmurtajakausi 2024–2025 (479 operatiivipäivää, viisi murtajaa Perämerellä; apu keskimäärin 4 tunnin sisällä, Yle)
* Traficom — GNSS- ja AIS-häiriöt Suomenlahdella (tiedonannot merenkulkijoille 2026; Suomen–Viron yhteinen merivaroitus; läheltä piti -tilanteet)
* Reuters — Sparta II -alusisku Suomenlahdella (11/2026)
* SM-024 (v0.4) — § 02 (jaettu väylä), § 07 (Aurora Line, SE1, Ruotsin rataverkon rajoitteet), T1-ennakkokirjaus (talvimeri)
* OM-10-P1–P3, CASE-01 — aiemmin kirjatut havainnot ja lähteet

*Merkinnät: [M]/[L]/[A]/[—] SM-024-RP:n käytännön mukaisesti. Matrixin "rajoitettu/käytettävissä"-luokat ovat [A]-tason arvioita jaettujen tekijöiden näytön perusteella, eivät mittaustuloksia; OM-10E-mittarin kehittäminen on seuraava askel. Tämä työpaperi ei muuta SM-024:n emomuistion todetuiksi johtopäätöksiksi.*
