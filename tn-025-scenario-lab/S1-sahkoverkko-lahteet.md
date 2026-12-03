# Kuopion sähköverkko — lähtörekisteri 2026-12-03

Lähde: https://aethercontinuity.org/supplements/tn-025-hiilenkierron-oppimisalusta.html (L23, L44).
Hankekuormat: Mustakorpi 500 MW (IT 385 MW), VolagHy noin 250 MW, Haapaniemen sähkökattila 60 MW. Mustakorven VE2 kaasumoottorit 200 MWe; ei oleteta käytettävissä olevaksi. Nykyinen kunnallinen jakeluverkon huippu noin 121 MW; ei koko alueen kulutus. Lämpöpumput erillinen skenaariokuorma vain jos eivät sisälly ilmoitettuun kokonaiskuormaan.

## Tarkistettavat havainnot (ei varmennettu tässä työvaiheessa)
- Polarnoden hankesivulla ilmoitettu 200 MW / 2028; ei osoitus 500 MW sitovasta liittymästä.
- Sorsasalo–Toivala 110 kV, 4,6 km, noin 3 M€, tavoite joulukuu 2026; korvaava johto. Ei päätellä lisäkapasiteettia.
- Fingridin 400 kV liittymisohje suurille kuormille; tarkka soveltuvuus tarkistettava.

## Topologia ja tiedon puute
Mallin solmut: ulkoinen kantaverkko, kunnallinen jakeluverkko, Sorsasalon teollisuus, Mustakorpi. Nämä ovat laskennallisia rajapintoja, eivät vahvistettuja fyysisiä kytkentöjä. Toivala ja Sorsasalo kirjataan fyysisinä kohteina vasta lähdevarmennuksen jälkeen. Liittymisrajat, siirtorajat, yhteiset pullonkaulat, N-1 rajat ja valmistumisajat tuntemattomia. Ei oletusarvoista kapasiteettia. Hae Fingridin ja verkkoyhtiöiden kehittämissuunnitelmat sekä YVA-ohjelmat ennen fyysisen topologian kalibrointia.

Ensimmäinen moduuli tarkastaa annetun tuntitaseen ja rajapintakohtaiset tuontirajat. Ei AC/DC-tehonjakoa, jännite- tai loisteholaskentaa eikä todellista N-1-analyysiä. N-1 rajat ulkoisia skenaariosyötteitä. Eri rajapintojen rajoja ei summata kantaverkon kapasiteetiksi.


## Lähdevarmennus 2026-12-03
Alla olevat tiedot korvaavat aiemmat tarkistamattomat havainnot soveltuvin osin. Kaikki MW-siirtorajat edelleen tuntemattomia.
- Fingrid Honkapuro–Iloharju 110 kV, 27 km (17 uutta, 10 johdinvaihtoa), suunnittelu 2026–27, tavoite 2029: https://www.fingrid.fi/kantaverkko/rakentaminen/hankkeet/honkapuro-iloharju/
- Kuopion Sähköverkko Honkapuro–Hepomäki 110 kV, noin 8 km, rakentaminen 2027–29, nykykapasiteetti ei riitä tulevaan tarpeeseen: https://www.kuopionenergia.fi/ajankohtaista/110-kv-voimajohto-honkapuro-hepomaki-valille/
- SVV Sorsasalo–Toivala 110 kV, 4,6 km, noin 3 M€, tavoite 12/2026, vanha Vuorela–Toivala puretaan myöhemmin: https://savonvoima.fi/savon-voima-verkko-rakentaa-uuden-110-kv-voimajohdon-sorsasalon-ja-toivalan-valille/
- Mustakorpi YVA 16.10.2026: mahdollinen SVV:n suunniteltu Mustakorven sähköasema, 500 MW hankekuorma: https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/mustakorven-datakeskus-kuopio
- Polarnode ilmoittaa 200 MW ja 2028, ei varmennettu sopimus: https://www.polarnode.fi/projects/
- VolagHy YVA-kuulutus 20.2.2026: uusi 110 kV johto, tarkka liittymispiste avoin: https://www.ymparisto.fi/sites/default/files/documents/LVV_Kuulutus_YVAO_eSAF_Sorsasalo_FINAL.pdf
- SVV SMR-lausunto 26.5.2026: Sorsasalo omakäyttöliittymä vaatii selvitystä, Hepomäki ei SVV:n alueella: https://www.lausuntopalvelu.fi/SV/Proposal/ShowAllProposalAnswers?proposalId=f2197b26-78ec-4698-96fb-afbca0a927a3
- SVV kehittämissuunnitelma 29.4.2026 s.26: suurjänniteverkon ja asemien investointitarve 2,5–5 M€/v koko verkkoalueella, kapasiteettikartta viitattu: https://savonvoima.fi/wp-content/uploads/2025/11/SVV_Kehittamissuunnitelma_2026.pdf
- Fingrid kehittämissuunnitelma 2026–35 julkaistu 2.12.2025: https://www.fingrid.fi/ajankohtaista/tiedotteet/2025/kantaverkon-kehittamissuunnitelma-paivitetty-kantaverkon-vahvistaminen-luo-kasvun-edellytyksia-koko-maahan/
Kuopion Sähköverkon koko kehittämissuunnitelmaa ja kapasiteettikarttaa ei vielä tarkastettu. Ei päätellä 110 kV jännitetasosta MW-kapasiteettia.
