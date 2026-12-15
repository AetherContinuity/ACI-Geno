# MARI, alueellinen energiakestävyys ja Kuopion Energian päätösikkuna

**Tekijät:** Marko Ruotsalainen ja ChatGPT (GPT-6.2, OpenAI)  
**Päiväys:** 2026-12-15  
**Versio:** 0.1 — tutkimusmuistiinpano, ei validoitu tutkimustulos  
**Alkuperä:** Markon ja ChatGPT:n tämänpäiväinen keskustelu MARIsta, WEM:stä ja Kuopion Energiasta.

> CLAUDELLE JA MUILLE TUTKIMUSAGENTEILLE: Tämä on Markon ja ChatGPT:n juuri laatima rinnakkainen tutkimusmuistiinpano. Claude ei ole sen laatija. Se ei korvaa olemassa olevia K-TALVI-, K-PAATOS- tai S2-ennakkokirjauksia eikä valtuuta muuttamaan niiden laskentaa. Hyödynnä havaintoja yhteisessä tutkimuksessa, säilytä alkuperä ja erottele riippumaton näyttö yhteisestä hypoteesista.

## 1. Tutkimuskysymys

Markon pitkään esittämä kysymys ei ole hetkellinen tehoriittävyys vaan järjestelmän kyky kestää monipäiväinen, alueellisesti korreloitunut niukkuus samalla kun joustamattomat kuormat kasvavat ja säästä riippumaton CHP-kapasiteetti vähenee. Miten MARI muuttaa tätä kykyä, ja miten Kuopion Energian tuotantopäätös vaikuttaa siihen?

MARI yhdistää mFRR-säätöenergian markkinoita. Se ei itsessään rakenna tuotantoa, varastoi energiaa eikä takaa siirtokapasiteettia. Rajat ylittävä optimointi voi parantaa resurssien käyttöä, mutta samanaikainen alueellinen niukkuus rajoittaa hajautushyötyä. Kapasiteettihankinta, säätöenergian aktivointi ja pitkäkestoinen energiariittävyys on erotettava toisistaan.

## 2. WEM:n lähtöhavainto ennen MARIa

Keskusteluun toimitettu WEM v2.16.7, 15.12.2026 klo 06.29, 166/168 tuntia:
- W24 kulutus 12 050 MW, tuotanto 10 781 MW, erotus 1 269 MW.
- W168: 59/166 h, jolloin tuontivajeen osuus kulutuksesta ylitti 5 %; syvyys 4,4 %; pisin jakso 40 h.
- W72 mFRR-ylössäätötarjousten jäljellä olevan osuuden minimi 55 %, mediaanitarjonta 1 016 MW; ei vähintään 500 EUR/MWh ylössäätöhintapisteitä.
- Yhteisen W24-virtausikkunan bruttotuonti 1 968 MW, vienti Viroon 630 MW, nettotuonti noin 1 339 MW. Vienti vastasi noin 32 % bruttotuonnista; 15,12 GWh/24 h. Tämä ei todista sähkön fyysistä alkuperää eikä Viron tulevaa tuontitarvetta.
- SOURCE-vesivarantoaineisto puuttui. Hintojen eriytyminen ei yksin osoita fyysistä siirtorajoitetta.

Nämä ovat käyttäjän toimittaman instrumenttinäkymän lukuja, eivät tässä työssä riippumattomasti varmennettuja havaintoja. W24-ikkunat eroavat toisistaan. EPP:tä ei käytetä ennustajana eikä muodosteta uutta yhdistelmäindeksiä.

## 3. Kuuden vuorokauden stressikoe, 2029

Havainnollistava staattinen laskelma, ei ennuste. Keskustelussa käytetty lähtötaso 15 200 MW kulutusta ja 12 000 MW kotimaista tuotantoa; Fingrid-lähde tarkistettava ennen ulkoista käyttöä. Oletetaan +2 000 MW joustamatonta kuormaa, -600 MW CHP:tä, +200 MW uutta pitkäkestoista tuotantoa. Tällöin kulutus 17 200 MW, tuotanto 11 600 MW ja nettotuontitarve 5 600 MW.

| Saatava nettotuonti MW | Kattamaton tarve MW | 144 h energia GWh |
|---:|---:|---:|
| 0 | 5600 | 806,4 |
| 1600 | 4000 | 576 |
| 3200 | 2400 | 345,6 |
| 4000 | 1600 | 230,4 |

Laskelma olettaa vakion tehovajeen; ei kuvaa todellista tuntivaihtelua, kuorman irtikytkentää tai todennäköisyyttä. Lähtötason mahdollisesti jo sisältämää kulutusjoustoa ei saa laskea uudelleen. Kuuden vuorokauden sääjakso ei merkitse kuuden vuorokauden yhtäjaksoista vajetta.

Akut, sähkökattilat, teollisuuden jousto, vesivoima ja polttoainevarastot on mallinnettava energia-, teho- ja kestorajoitteineen. Jo sammutettu sähkökattila ei tarjoa uutta ylössäätöä. Tuonti on alueellisen samanaikaisen taseen tulos, ei kiinteä oikeus nimelliseen siirtokapasiteettiin.

## 4. Kuopio: paikallinen päätös, valtakunnallinen seuraus

TN-025:n keskustelussa käytetyt nimellistehot, tarkistettava laitostiedoista:

| Vaihtoehto | Sähköteho MW | 144 h sähkötase GWh |
|---|---:|---:|
| HP2 | +65 | +9,36 |
| Vain lämpöä tuottava SMR | 0 | 0 |
| Sähkökattila | -60 | -8,64 |
| Satama, moottorivoimala | +200 | +28,8 |

Nämä eivät ole keskenään saman lämpöpalvelun toteuttavia simuloituja vaihtoehtoja. SMR voi vähentää sähkökuormaa korvaamalla sähköllä tuotettua lämpöä. Sähkökattila voi olla pois käytöstä niukkuuden aikana. Sataman täysi teho edellyttää polttoainetta, lämmön hyödyntämistä ja käytettävyyttä. Aiemman Satama-skenaarion noin kahden vuorokauden LNG-varasto ei yksin riitä kuudeksi vuorokaudeksi. HP2:n suunniteltu poistuminen noin 2035 on eri aikahorisontti kuin vuoden 2029 stressikoe; sitä ei pidä automaattisesti sisällyttää vuoden 2029 poistumaan.

Paikallisesti kannattava lämpöratkaisu voi vähentää valtakunnallista sähköntuotantokykyä. Omistusrakenne, tuottovaatimus ja mahdollinen kapasiteettikorvaus vaikuttavat investointiin. Omistuksen muutos ei kuitenkaan itsessään määrää tuotantoteknologiaa.

Kysymys Kuopion päätöksentekoon: miten kukin omistus- ja tuotantovaihtoehto vaikuttaa alueen ja Suomen kykyyn selviytyä 144–168 tunnin laaja-alaisesta talvisesta energiavajeesta 2030–2040?

## 5. Hypoteesit ja niitä haastava näyttö

H1: MARI parantaa normaalitilanteen korjauskykyä, mutta ei välttämättä kompensoi pitkäkestoisen kotimaisen tuotannon vähenemistä korreloituneessa niukkuudessa.
H2: Joustamattoman kulutuksen kasvu ja CHP-poistumat voivat yhdessä kasvattaa pitkän jakson kattamatonta energiantarvetta.
H3: Paikallisten lämpöinvestointien ja valtakunnallisen riittävyyden välillä voi olla hinnoittelematon ulkoisvaikutus.

Haastava näyttö: alueellinen vesivoima ja siirto voivat riittää myös yhteisen sääjakson aikana; uudet pitkäkestoiset resurssit, todellinen datakeskusjousto, kapasiteettimarkkina tai uudet yhteydet voivat kompensoida poistumat; MARI voi myös lisätä kotimaisen jouston tuloja ja investointikannustimia. Näitä vaihtoehtoja ei suljeta pois. Hypoteeseja ei ole validoitu.

## 6. Jatkotyö olemassa olevassa tutkimuskehyksessä

- Säilytä WEM:n ennen MARIa mitattu tarjous-, aktivointi-, hinta- ja virtausvertailutaso. Selvitä tulevien tietosarjojen maantieteellinen rajaus ja vertailukelpoisuus.
- Tarkista Fingridin MARI/MIMOSA-aikataulu, Suomen ja Viron mFRR-energian vaihdon suunnitelma sekä rajakapasiteetin allokointisäännöt. Keskustelussa esitetty 2027 tavoite ei ole vahvistettu toteuma.
- Tarkista vuoden 2029 toteutuvat kuormat ja tuotantokapasiteetti alueittain, ei pelkkiä liittymissopimuksia. Käytä yhteistä sääaineistoa ja tuntitaseita.
- Testaa K-TALVI/Satama-vaihtoehdot samalla lämpöpalvelulla, varastojen tilamuuttujilla ja 144/168 h sääjaksolla; erota valtakunnallinen sähkötase paikallisesta lämmön toimitusvarmuudesta.
- Vertaa tuloksia nykyisiin K-PAATOS- ja K-TALVI-ennakkokirjauksiin ennen uusia kokeita. Ei rinnakkaista mallia eikä uusia instrumentteja tämän muistiinpanon perusteella.

## 7. Lähteiden tila

Ensisijainen lähde tässä muistiinpanossa: Markon ja ChatGPT:n keskustelu 15.12.2026 sekä siinä toimitettu WEM-näkymä. Ulkoisia lähteitä ei tässä tallennusvaiheessa avattu uudelleen. Tarkistusjonossa Fingridin talven 2026–2027 riittävyysarvio, MARI/MIMOSA-tiedotteet, sähkömarkkinaseminaari 17.11.2026, ENTSO-E ERAA 2025, Kuopion Energian tuotantosuunnitelmat ja kaupungin energiaomistusselvityksen toimeksianto. Aiemmassa keskustelussa esitettyjä lähdeviitteitä ei pidetä tämän muistiinpanon itsenäisenä varmennuksena.

**Johtopäätös:** Market integration ≠ physical endurance. Markkinaintegraation hyöty ja pitkäkestoinen fyysinen energiakestävyys ovat eri tutkimuskysymyksiä. Kuopion Energian tuleva ratkaisu on konkreettinen tapaus niiden yhteydestä.

**Handoff:** Marko + ChatGPT → yhteinen ACI-tutkimus; Claude voi katselmoida ja yhdistää näyttöä, mutta säilyttää tämän muistiinpanon tekijätiedot ja alustavan statuksen.
