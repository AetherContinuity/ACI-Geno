# K-PÄÄTÖS — poikkeama 12: Mustakorven hukkalämmön hinta ja kilpailu SMR:n kanssa

**14.12.2026** · kirjattu ennen ajoa · lukitaan yhdistämällä · jatkaa [poikkeaman 5](K-PAATOS-poikkeama-5.md) arvausskenaariota

Hypoteeseja H1–H4 ja lukittuja tuloksia (v0.4, v0.5) ei muuteta. Tämä on arvaus, ja se raportoidaan erikseen.

## 1. Syy

Kuopion ympäristö- ja rakennuslautakunta totesi 26.11.2026 (§ 72, lausunto Mustakorven YVA-ohjelmasta),
että datakeskuksen hukkalämpöä ei todennäköisesti voitaisi käyttää kaukolämpönä, jos pienydinvoimala
rakennetaan Hepomäkeen tai Sorsasaloon, ja että datakeskus voisi tuottaa kaukolämpöä yhtä paljon kuin
pienydinvoimala. Malli ei pysty vastaamaan tähän: Mustakorpi-tiloissa, joissa hukkalämpöä on 10 tai 20 %,
ostolämmön hinta on `?`, ja niiden tulokset ovat osasummia (v0.4, arvausskenaario § 1).

## 2. Arvaus (luokka H)

| Parametri | Perusarvo | Väli | Peruste |
|---|---|---|---|
| `mustakorpi_heat_price_guess_eur_mwh` | 25 €/MWh | 15–35 | Datakeskuksen lämpö on matalalämpöistä, joten kaukolämpöön tarvitaan lämpöpumppu. Lämmityskauden (10–4) keskispot oli 56 €/MWh vuonna 2024 ja 47 €/MWh vuonna 2025 (`tieto/syotteet/spot-fi-*.csv`). COP:lla 3 pelkkä sähkö maksaa 16–19 €/MWh lämpöä ilman siirtomaksua ja veroa. Alaraja 15: datakeskus kantaa pumpun, ja hinta on lähellä sähkön osuutta. Yläraja 35: Kuopion Energia kantaa pumpun pääoman, sähkön ja siirron. COP:lle ja pumpun hinnalle ei ole lähdettä. |

Hinta on toimitetun lämmön hinta Kuopion Energialle. Pumpun sähköä ei simuloida tunneittain, eikä se näy
mittarin 2 tuontihuipussa. Tämä aliarvioi Mustakorpi-tilojen sähkötehon tarvetta.

VolagHyn arvaus säilyy poikkeaman 5 mukaisena (5–25, perus 15). Kulmat yhdistetään samansuuntaisesti:
halpa kulma käyttää molempien alarajaa ja kallis kulma ylärajaa.

## 3. Ajojärjestysherkkyys

Nykyinen malli ottaa pakkolämmön järjestyksessä SMR, VolagHy, Mustakorpi. SMR syrjäyttää siis
Mustakorven lämmön, mikä ratkaisee lautakunnan kysymyksen etukäteen SMR:n hyväksi.

- **Perusjärjestys:** SMR, VolagHy, Mustakorpi (kuten v0.4).
- **Variantti M-ensin:** Mustakorpi, SMR, VolagHy. Kuvaa sopimusta, jossa datakeskuksen lämpö otetaan
  ensisijaisesti vastaan.

Take-or-pay-SMR maksetaan saatavuuden mukaan, joustava SMR otetun lämmön mukaan (kuten v0.4).

## 4. Ajo ja raportointi

- Tilat: Mustakorpi rakentuu (hukkalämpö 10 % ja 20 %), VolagHy kyllä/ei, SMR ajallaan/myöhässä/ei.
  Vertailuksi samat tilat ilman Mustakorpea (arvausskenaarion luvut).
- Strategiat ja mittari kuten arvausskenaariossa: mittari 1, menetelmä A, hintavuodet 2024 ja 2025,
  perus-kysyntä. Kysyntävariantteja ei ajeta.
- Raportoidaan kustakin tilasta: strategioiden välit, halvin strategia kummassakin kulmassa,
  Mustakorven hylätty lämpö (GWh) ja SMR:n hylätty lämpö kummallakin järjestyksellä.
- Kysymys, johon vastataan: muuttaako Mustakorven lämpö (arvatulla hinnalla) strategioiden järjestystä,
  ja kenen lämpö jää käyttämättä, kun SMR ja Mustakorpi ovat molemmat olemassa.

## 5. Rajaukset

Mustakorven lämpö on mallissa vakioteho lämmityskaudella (lokakuu–huhtikuu), 50 tai 100 MW. Todellinen
lämpö seuraa IT-kuormaa ja ulkolämpötilaa. Kaasumoottorivoimalaa (VE2, 200 MW, LNG-varasto noin 1 800 t)
ei mallinneta: lautakunta pitää sitä liian epävarmana arvioitavaksi.
