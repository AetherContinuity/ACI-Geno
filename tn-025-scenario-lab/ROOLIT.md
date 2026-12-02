# TN-025-laboratorio — roolit ja kierto

**Hyväksytty:** 2.12.2026 (valvoja)

## Roolit

| Rooli | Tehtävä |
|---|---|
| **Valvoja** (Marko) | Hyväksyy fyysiset ja toiminnalliset oletukset, käsin lasketut vertailut ja liittämisen. Ainoa, joka yhdistää PR:t. |
| **Arkkitehti** | Määrittelee kierroksen moduulin rajapinnan, syötteet ja tulokset yksiköineen sekä testitapaukset käyttöjärjestyksineen. |
| **Rakentaja** | Kirjoittaa moduulin ja sen testit arkkitehdin määrittelyn mukaan. |
| **Tarkastaja** | Ajaa testit, laskee testitapaukset itse uudelleen ja kirjaa havainnot erilliseen tiedostoon. Ei muokkaa rakentajan koodia hiljaa. |

## Säännöt

1. Sama malli ei ole samassa moduulissa kahdessa roolissa.
2. Roolit kiertävät kierroksittain alla olevan taulukon mukaan.
3. Kimillä ei ole repoa eikä ajoympäristöä: sen rakentamat moduulit tarkastaa Claude tai ChatGPT, joka ajaa testit. Kimin työ kulkee ogas3:n katselmointi-workflown kautta; pyyntö, raakavastaus ja käsittely tallennetaan erikseen ja muuttumattomina.
4. Raakatulos säilytetään sellaisenaan. Korjaukset tehdään omana committinaan perusteluineen.
5. Jokainen testitapaus kertoo käyttöjärjestyksen ja oletukset. Testi, joka ei kerro niitä, testaa arvausta.
6. Moduulin on ilmoitettava, mitä se ei laske.
7. Rakennetta laajennetaan vasta tarpeen mukaan: osa erotetaan omaksi moduulikseen, kun sille tulee toinen käyttäjä.

## Kierto

| Kierros | Arkkitehti | Rakentaja | Tarkastaja | Moduuli |
|---|---|---|---|---|
| 1 | ChatGPT | Kimi | Claude | yhteiset tietotyypit, tuntitaseen koordinaattori, lämpöpumppu (ei sähköä hylättyyn lämpöön) |
| 2 | Claude | ChatGPT | Kimi | sovitaan kierroksen 1 jälkeen |
| 3 | Kimi | Claude | ChatGPT | sovitaan kierroksen 2 jälkeen |

Kierroksen jälkeen järjestys alkaa alusta.

## Lähtötila

S1-tuntitasemalli v0.2 (`malli/`, PR #16) säilyy muuttumattomana vertailukohtana. Kierros 1 tehdään omalla haarallaan sen pohjalta.
