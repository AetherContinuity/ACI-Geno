# Polttoainevaraston tarkastus — PR #20

**Tarkastaja:** ChatGPT  
**Päivä:** 2026-12-02  
**Kohde:** malli/fuel/CONTRACT.md, storage.py, test_storage.py  
**Rajaus:** Tarkastuskirjaus; rakentajan koodia ei muutettu.

## 1. Testiajo

PR #20:n commit 9afc705c1111d136d6c3dcdfb89f4e473e05143c ei palauttanut omaa tn025-testit-workflow-ajoa tarkastushetkellä. Mainin viimeisin tn025-testit-ajo (run 46941916226, commit 21b61b9327172ee61bdbe8cce9bf8365132ff09f) on onnistunut, mutta se ei sisällä PR #20:n polttoainekoodia.

Koodi ja testit suoritettiin lisäksi eristetyssä paikallisessa Python-harnessissa PR:stä luettujen lähteiden ja testitapausten perusteella. Tulos: **9/9 testimetodia läpäisi**. Tämä ei ole sama asia kuin GitHub Actions -ajon onnistuminen; virallinen PR-ajo on edelleen vahvistamatta.

## 2. Käsinlaskenta F-01–F-05

| Tapaus | Laskenta | Odotettu tulos | Tarkastus |
|---|---|---|---|
| F-01 | 25 020 + 0 − 490 | loppu 24 530 MWh; served 1,0 | Täsmää |
| F-02 | 24 530 + 490 − 490 | loppu 24 530 MWh | Täsmää |
| F-03, tunnit 1–51 | 25 020 − 51 × 490 | loppu 30 MWh | Täsmää |
| F-03, tunti 52 | 30 / 490 MW | käyttö 0,0612244898 h; loppu 0; served 0,0612244898 | Täsmää |
| F-03, tunti 53 | varasto 0 | kulutus 0; served 0; offset None | Täsmää |
| F-04 | 490 × 0,25 = 122,5; toimitus 490 × 0,25 = 122,5 | loppu 1 000 MWh | Täsmää |
| F-05 | kapasiteettivara 25 020 − 24 800 | toimitus 220 MWh; loppu 25 020 MWh | Täsmää |

F-03:n kokonaiskesto on 51 + 0,0612244898 = **51,0612244898 tuntia**. Varasto ei kestä 52 täyttä tuntia.

## 3. Koodin ja sopimuksen tarkastus

- Täydennys tehdään ennen kulutusta, kuten sopimus määrää.
- Täydennys rajataan kapasiteetin vapaaseen tilaan.
- Kulutus rajataan käytettävissä olevaan polttoaine-energiaan.
- Osittainen toimitus palautuu served_fraction-arvona.
- Tyhjenemishetki palautuu aikavälin sisäisenä tuntipoikkeamana.
- Nollavarasto, nollapyyntö ja saarto käsitellään sopimuksen mukaisesti.
- FuelState.residual_mwh säilyy nollassa testatuissa tapauksissa.
- StorageConfig on frozen-dataclass; sisäinen provenance-mapping ei kuitenkaan muutu syväjäädytetyksi. Tämä ei vaikuta nykyiseen puhtaaseen laskentaan, koska moduuli ei muokkaa mappingia.

## 4. Ei-estävä reunahuomio

Syötteet tarkistetaan äärellisiksi ennen kertolaskua, mutta äärellisten liukulukujen tulo voi silti ylivuotaa äärettömäksi (esimerkiksi poikkeuksellisen suuret delivery_rate_mwh_per_h ja duration_h). Sopimus ei määrittele numeerisia ylärajoja. Käytännön TN-025-arvoilla tämä ei ole realistinen käyttötilanne; jos moduulia myöhemmin käytetään yleiskäyttöisenä kirjastona, myös laskettujen välitulosten äärellisyys kannattaa tarkistaa.

## 5. Johtopäätös

**F-01–F-05 täsmäävät käsin laskettuna.** Tarkastetuissa normaali- ja saartotapauksissa ei löytynyt sopimuksen vastaista laskentavirhettä. Koodi voidaan hyväksyä toiminnallisen tarkastuksen osalta, kunhan virallinen tn025-testit-ajo PR #20:n commitille vahvistetaan. Rakentajan tiedostoja ei muutettu.
