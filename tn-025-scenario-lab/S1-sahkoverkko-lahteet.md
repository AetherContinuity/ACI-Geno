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
