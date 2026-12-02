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
3. DeepSeek lukee reposta mutta ei kirjoita: valvoja välittää sen vastauksen, ja tarkastaja tallentaa sen muuttumattomana ennen testejä. Jokainen rakentaja saa oman moduulinsa; samaa moduulia ei rakenneta kahdesti.
4. Kimillä ei ole repoa eikä ajoympäristöä: sen rakentamat moduulit tarkastaa Claude tai ChatGPT, joka ajaa testit. Kimin työ kulkee ogas3:n katselmointi-workflown kautta; pyyntö, raakavastaus ja käsittely tallennetaan erikseen ja muuttumattomina.
5. Raakatulos säilytetään sellaisenaan. Korjaukset tehdään omana committinaan perusteluineen.
6. Jokainen testitapaus kertoo käyttöjärjestyksen ja oletukset. Testi, joka ei kerro niitä, testaa arvausta.
7. Moduulin on ilmoitettava, mitä se ei laske.
8. Rakentaja kysyy vain sen, mikä estää työn. Muut aukot se ratkaisee itse [A]-oletuksina ja listaa ne vastauksessaan; arkkitehti hyväksyy tai korjaa ne jälkikäteen.
9. Rakennetta laajennetaan vasta tarpeen mukaan: osa erotetaan omaksi moduulikseen, kun sille tulee toinen käyttäjä.

## Kierto

| Kierros | Arkkitehti | Rakentaja | Tarkastaja | Moduuli |
|---|---|---|---|---|
| 1 | ChatGPT | Kimi | Claude | yhteiset tietotyypit, tuntitaseen koordinaattori, lämpöpumppu (ei sähköä hylättyyn lämpöön) |
| 1 | ChatGPT | DeepSeek | Claude | kysyntämoduuli: lämmön ja Kuopion peruskuorman kalibrointi (v0.2:n menetelmä) |
| 2 | Claude | ChatGPT | Kimi | tuntitaseen koordinaattori ja S1-skenaariokonfiguraatio (`runner/CONTRACT.md`) |
| 2 | Claude | Kimi | ChatGPT | polttoainevarasto (`fuel/CONTRACT.md`) |
| 3 | Kimi | ChatGPT | Claude | `heat_balance`: lämpövarasto, verkon vastaanottoraja, hylätty lämpö ja vaje tunneittain |
| 3 | Kimi | Claude | ChatGPT | tietomoduuli `tieto/`: proxyopas, säästeliään käytön säännöt, hakuloki |

Kierroksen jälkeen järjestys alkaa alusta.

## Lähtötila

S1-tuntitasemalli v0.2 (`malli/`, PR #16) säilyy muuttumattomana vertailukohtana. Kierros 1 tehdään omalla haarallaan sen pohjalta.

## Kierros 1, tila

Hyväksytty ja yhdistetty 2.12.2026 (PR:t #15–#18). Avoin: `TimeStep` hyväksyy keston `nan` (core, ChatGPT).

## Kierros 2, sovitut käytännöt

- Kaksi rakentajaa, eri moduulit, ei päällekkäistä työtä. Tarkastus ristiin: kukaan ei tarkasta omaa työtään.
- Testit ajetaan Actions-työnkulussa `tn025-testit`; tarkastaja saa ajon tulosteen. Kimi ei aja koodia itse.
- S1 v0.2 -vertailutestin kirjoittaa arkkitehti, kun molemmat moduulit on yhdistetty.
- DeepSeek ei rakenna tällä kierroksella.

## Kierros 3, sovittu 2.12.2026 (valvoja, ChatGPT, Claude)

- Alkaa vasta, kun PR #21 on korjattu (löydökset 1–7), testattu, Kimin uusintatarkastama ja yhdistetty, ja S1 v0.2 -vertailutesti on kirjoitettu.
- Kimi kirjoittaa sopimukset ja hyväksymistestit ogas3:n katselmointi-workflown kautta. Valvoja välittää ja hyväksyy fyysiset oletukset. Kimi ratkaisee hylkäyksen jälkeiset arkkitehtuurikysymykset.
- Rakentaja ei muuta sopimusta. Ristiriita, puute tai mahdottomuus kirjataan erikseen; toteutus sopimuksen mukaan.
- `heat_balance` laajentaa `heat.dispatch_heat`ia ja `demand`ia eikä kopioi niiden vastuita. Varaston, verkon rajan ja Haapaniemen yksiköiden luvuille lähde ja paikannin, muuten [A]. Kasvihuone [H], oletuksena pois.
- Rakentajien ehdotukset arkkitehdille (Kimi päättää): lämpövarasto on tilallinen, lataus ja purku eivät samanaikaisesti, häviöt, tehorajat ja kapasiteetti erillisinä; tunnit käsitellään aikajärjestyksessä, varaston tila siirtyy tunnilta seuraavalle (kirjataan INTERFACE-CONTRACTiin).
- Tietomoduuli laajentaa `S0-S1-aineistorekisteri.md`:tä eikä kopioi sitä. Rajatuista lähteistä (UMM) lokiin vain haun tekeminen, ei sisältöä. Ensimmäinen käyttötapaus: Kuopion todellinen lämpötilasarja Actions-haulla.
- Lähdedata ei muuta mallin sopimusta eikä sopimus lähdedataa; ne kohtaavat vain eksplisiittisessä syötekerroksessa.
- Sähkö, CO₂/metaaniketju ja skenaariovertailu: kierros 4.
