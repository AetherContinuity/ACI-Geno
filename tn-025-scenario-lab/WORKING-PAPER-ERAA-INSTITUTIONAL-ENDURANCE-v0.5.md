# Mittarista markkinarakenteeksi
## Eurooppalaisen sähkön riittävyysarvioinnin institutionaaliset vaikutukset pitkäkestoiseen energiaturvallisuuteen — Suomi ja Kuopion Energia tapauksina

Aether Continuity Institute | 15.12.2026 | v0.5 | Marko Ruotsalainen ja ChatGPT. Työpaperi, ei vertaisarvioitu eikä julkaisuvalmis. Claude on keskustelussa esittänyt lähtöhavaintoja, mutta ei ole tämän tekstin tekijä. Ei uutta Q-tunnusta eikä muutoksia lukittuihin tutkimusasetelmiin.

## Tiivistelmä
Tutkimus tarkastelee arviointimenetelmän, sääntelyn ja investointien välistä takaisinkytkentää. Eurooppalainen riittävyysarvio ERAA tunnistaa ennakoituja energiavajeita ja taloudellisesti uhanalaista tuotantoa. Sen kasvava merkitys kapasiteettimekanismien hyväksymisessä tekee arvioinnin oletuksista myös institutionaalisesti merkittäviä. Pitkä kuormitusjakso, jonka aikana kysyntä katetaan mutta korjausvara vähenee, ei välttämättä näy LOLE- tai EENS-tuloksessa. Tutkielma ei osoita ERAA:n virheellisyyttä, vaan määrittelee testattavan mekanismin ja kansallisen täydentämisen mahdollisuudet. Kuopio toimii sovelluskohteena, ei vielä empiirisesti osoitettuna tapauksena.

## 1. Kysymys ja rajaus
Voiko niukkuuden arvioinnin ajallinen rakenne vaikuttaa pitkäkestoisen tuotannon taloudelliseen arvoon siten, että järjestelmän korjauskyky heikkenee? Miten kansallinen harkintavalta ja kunnallisen tuottajan investointiedellytykset liittyvät tähän? Tarkastelujakso 2022–2026 institutionaaliselle historialle, 2028–2035 mallinnetulle tulevaisuudelle. Aiempi MARI-WEM-Kuopio-synteesi ja tuottajan institutionaalisen toimintakyvyn muistio ovat tausta, eivät riippumattomia lähteitä.

## 2. Menetelmä ja näyttöhierarkia
Oikeudellinen dokumenttianalyysi, arviointimenetelmän analyysi, prosessinjäljitys t0–t3 sekä ehdollinen tapaussovellus. Erotetaan oikeudellinen mahdollisuus, viranomaisen suositus, mallinnettu tulos, toteutunut havainto ja tutkimushypoteesi. Tässä versiossa verkkolähteiden relevantit kohdat on tarkastettu hakutulosten tekstistä; kokonaisia raportteja, laskentakoodia ja raaka-aineistoja ei ole auditoitu. Ei uutta malliajoa. Claude tarkastaa erikseen dataväitteet ja menetelmäkohdat.

## 3. Oikeudellinen arkkitehtuuri
Asetuksen 2019/943 artiklat 20–25 muodostavat riittävyyden arvioinnin ja kapasiteettitoimien kehyksen. Artikla 23 edellyttää myös investointien ja poistumisen taloudellista arviointia sekä sää- ja hydrologiaherkkyyksiä. Artikla 24 sallii kansallisia täydentäviä oletuksia ja välineitä yhteisen menetelmän puitteissa. ERAA:sta poikkeava riittävyysongelma perustellaan ACERille, joka antaa lausunnon kahdessa kuukaudessa. Artikla 25:n mukaan luotettavuusstandardin asettaa jäsenvaltio tai sen toimivaltainen viranomainen sääntelyviranomaisen ehdotuksesta yhteisen menetelmän perusteella. Keskitetty laskenta nopeutetussa menettelyssä ei sellaisenaan tarkoita kansallisen päätösvallan poistumista. [1–3]
ACER kertoo hyväksyneensä uudistetun ERAA-menetelmän 17.3.2026; käyttöönotto alkaa ERAA 2026:sta asteittain. Tarkoitus on tukea kapasiteettimekanismien nopeutettua hyväksyntää. ACERin mukaan ERAA 2025:n hyväksyntään liittyi edelleen menetelmällisiä huolia. [2] CISAF:n tarkat kelpoisuusehdot ja poikkeukset tarkastettava alkuperäisestä liitteestä [7]. ERAA ei ole kaikkien energiatukien ainoa portti.

## 4. Mittaus ja ajallinen rakenne
LOLE = E[summa_t 1(U_t > 0) * dt], EENS = E[summa_t U_t * dt], jossa U_t on kattamaton teho. Kumpikaan aggregaatti ei yksin yksilöi tapahtumien järjestystä, pisintä kestoa eikä jäljellä olevaa reserviä. Esimerkiksi 6 erillistä yhden tunnin 100 MW vajetta ja yksi kuuden tunnin 100 MW vaje tuottavat samassa deterministisessä esimerkissä 6 h ja 600 MWh. Neljän tunnin 100 MW / 400 MWh varasto voi kattaa erilliset tapahtumat vain, jos lataus onnistuu niiden välillä; yhtäjaksoisesta tapahtumasta se kattaa enintään neljä tuntia ilman lisälatausta. Tämä ei ole ERAA:n simulaatiotulos. ERAA:n kronologinen mallinnus voi erottaa nämä tapaukset, vaikka aggregaatit eivät erota. Tarkastelun kohteena on päätöksenteossa käytettävä tiivistys, ei väite kronologian puuttumisesta mallista.
Pitkä kuormitusjakso voi sisältää useita lyhyitä kattamattomia jaksoja tai ei yhtään. Korjausvara, polttoaineen ja varastojen tila, tuonnin samanaikainen saatavuus ja ennustevirheet ovat erillisiä tilamuuttujia.

## 5. ACERin tapahtumajakauma ja kapasiteettiarvo
ACER 2026 s. 24 käyttää ERAA 2025:n vuoden 2028 EU-tapahtumia. Neljän tunnin täyteen ladattu akku kattaisi kestonsa puolesta 75 % tapahtumista; 70 % tapahtumaväleistä mahdollistaisi täyden latauksen, jos energiaa on saatavilla; noin 3 % tapahtumista kestää vähintään 10 h. Alaviite 2 ennakoi tapahtumien harvenemista ja pitenemistä ja mainitsee monipäiväisen vähätuulisuuden. [4] EU-jakauma ei ole Suomen jakauma eikä tapahtumien lukumääräosuus ole niiden energia- tai kustannusosuus. Kestokertoimet voivat huomioida pitkät tapahtumat ja lataustilan. Ei näyttöä, että kertoimet olisi laskettu yksinomaan lyhyistä tapahtumista tai että ne automaattisesti syrjisivät pitkäkestoista kapasiteettia.
Hypoteesi H1: kapasiteettiarvon herkkyys tapahtumajakaumalle voi olla merkittävä, jos tulevaisuuden pitkät tapahtumat poikkeavat kalibrointijakaumasta. Testi: vertaa saman teknologian kapasiteettiarvoa eri kohdevuosien, säävuosien ja alueiden jakaumilla sekä lataus- ja polttoainerajoitteilla. Vastanäyttö: kertoimet säilyttävät riittävän pitkäkestoisuuden arvon tai hankintaehtojen muu osa korjaa eron.

## 6. Institutionaalinen takaisinkytkentä
Arviointioletukset -> mallinnetut tapahtumat -> hyväksyntä ja kapasiteetin arvotus -> investointien tulovirrat -> tuotantorakenne -> seuraava arvio. ERAA:n EVA arvioi taloudellista elinkelpoisuutta; ENTSO-E tunnistaa lämpövoiman poistumisriskin ja investointien toteutumisen epävarmuuden. [5] Hypoteesi H2: päätösperusteiden ajallinen painotus voi muuttaa investointivalintoja. Mekanismi vaatii näyttöä todellisista hankintaehdoista, rahoituksesta ja investointipäätöksistä. Teknologianeutraalius ei itsessään osoita ongelmaa; suorituskykyperusteinen hankinta voi myös ratkaista sen.

## 7. Suomen kansallinen harkintavalta
Fingrid tunnistaa pitkän kylmän vähätuulisen jakson, rajasiirtoriippuvuuden ja pitkäkestoisen jouston markkinaehtoisen investointivajeen. [6] FNA 2026 on eri instrumentti kuin NRAA. ACERin NRAA-lausuntoluettelossa ei tarkastushetkellä ole Suomea [3]; tästä ei voi päätellä, ettei kansallista arviota olisi tehty. Lausunto tarvitaan nimenomaan poikkeavan ongelman ilmoittamisen yhteydessä.
Prosessinjäljitys: t0 tekninen tunnistaminen (aiemmat muistiot, Fingrid 2023–2026); t1 tiedon välittyminen TEM:lle ja komissiolle; t2 sitovat tukiehdot; t3 fyysisesti käyttöön saatu kapasiteetti. Tässä versiossa t1:n komissiokirjeenvaihto ja t2/t3 ovat avoimia. Suomen ERAA 2024 -standardiksi 2,1 h/a on tarkastettu raportin taulukosta [8]. ERAA 2024:n 2030 LOLE 6,5 h/a on Malmipuro ym. välittämä historiallinen tulos. Claude tarkisti ERAA 2025:n (ACER Decision 06/2026, Executive Report kuvat 3 ja 7): Suomen 2030 LOLE 2–3 h/a, standardi 2,1 h/a riskivälin sisällä 2028 ja 2030; ylitys 2033 ja 2035. Tämä on keskeinen vastanäyttö välittömälle kapasiteettitarpeelle, ei osoitus kaikkien pitkäkestoisten riskien poistumisesta. CISAF-pikamenettelyssä viimeisin hyväksytty arvio on relevantti; oikeudelliset yksityiskohdat vielä tarkistettava. Väite komission hylkäämästä kestovaatimuksesta vaatii alkuperäisen perustelun. Erota investointituki, kapasiteettimekanismi ja ei-fossiilisen jouston tuki.
H3: kansallinen täydentämisreitti voisi tehdä pitkän jakson näkyvämmäksi. Vastanäyttö: reittiä on jo käytetty, se ei oikeudellisesti sovellu ehdotettuun tukeen, tai täydentävä arvio ei muuta hankintatarvetta.

## 7.1 Suomen institutionaalinen vaste 2022–2026

Tämä empiirinen osa kokoaa aiemmin repoissa dokumentoidun aineiston. Lähdeketjut [9–15] ovat ACI:n omia muistiinpanoja, eivät riippumattomia vahvistuksia. Niiden alkuperäislähteitä ei tässä päivityksessä tarkastettu uudelleen. Päivämäärät ja väitteet säilyttävät aiemman varmennustasonsa.

| Ajankohta | Toimija ja tapahtuma | Näyttö ja rajoite |
|---|---|---|
| Loppuvuosi 2022 | Fingridin keskipitkän aikavälin analyysi | Vuoden 2023 toimikuntamuistion mukaan; t0:n alustava ajoitus [9] |
| 27.4.2023 | Fingrid käynnistää AFRY-selvityksen; TEM, Energiavirasto ja HVK tarkkailijoina | Institutionaalinen tiedonsaantikanava, ei näyttö yksittäisten henkilöiden tiedosta [9] |
| 19.5.–9.6.2023 | Fingrid tunnistaa kylmät tyynet jaksot, viat ja kulutuskasvun; julkinen arvio useiden päivien tai viikkojen joustotarpeesta | t1 julkisen tiedon osalta viimeistään kesäkuu 2023; ehdollinen kehitysskenaario [9] |
| 2023 | Hallitusohjelman kapasiteettimekanismitavoite | Poliittinen tavoite, ei sitova hankinta [10] |
| Kevät–syksy 2024 | Ministeri Mykkäsen linjaus fossiilittomasta joustosta; TEM-työryhmä 10.9. | Valmistelun käynnistyminen [10] |
| 25.9.2024 | HE:n arvioitu eteneminen keväällä 2026 notifikaation jälkeen | Suunnitelma, ei määräaika [10] |
| 24.10.2024 | VN 568/2024: huoltovarmuuden tavoitteet | CHP, säävarma tuotanto, varastoitavat polttoaineet ja kunnallinen omistajaohjaus; toimeenpano erikseen [14] |
| 2.12.2024 | Fingrid esittää nopeaa, ympärivuotista ja pitkäkestoista kotimaista kapasiteettia | 1–2 viikon vähätuulisuus ja pidemmät vikatilanteet tunnistettu [10] |
| 28.5.–2.6.2025 | Fingridin eriävä mielipide ja TEM:n työryhmäraportti | Ympärivuotisen toimitusvelvoitteen ja nopean aktivoitumisen puute; kilpailutettu investointituki [10] |
| 6.8.2026 | TEM039:00/2026 | Valmisteluhanke; pysyvän rahoituksen HE-tavoite siirtynyt syksyyn 2027, välivaihe 2027–28 [10] |
| 9.9.2026 | Fortum–Google PPA | Sitova kaupallinen sopimus ilmoitetuin ehdoin, ei fyysinen toimitusetuoikeus eikä kokonaan uusi kapasiteetti [11–13] |
| 24.–30.9.2026 | Fingridin talviarvio 15,2 GW kulutus, 12 GW kotimainen tuotanto, 3,2 GW tuontitarve; nimellinen tuontikapasiteetti 4,1 GW | Ehdollinen tuntimallinnus, ei pitkäkestoisen tuonnin takuu [9,11] |
| 12.11.2026 | TEM072:00/2026 hankesivun toimikauden alku | Asetus suunniteltu alkuvuoteen 2027; ei erillisen asettamispäätöksen varmennettua päivää eikä myönnettyä tukea [10,11] |
| Marraskuu 2026 | Fingrid tunnistaa pitkäkestoisen jouston investointisignaalien puutteen | Julkinen riskitieto; Meri-Porin tilapäinen paluu vastanäyttöä täydelliselle toimettomuudelle [9,10] |

### Toimivalta ja tiedon välittyminen
Fingrid tuottaa järjestelmätietoa ja esittää teknisiä tarpeita; TEM valmistelee kansallisia tukivälineitä; Energiaviraston ja HVK:n osallistuminen AFRY-työhön osoittaa tiedonsaantikanavan, ei niiden hyväksyntää kaikille johtopäätöksille. Energiaviraston omat riittävyys-, luotettavuusstandardi- ja tukitoimet on vielä yksilöitävä alkuperäisasiakirjoista. HVK:n polttoaine- ja varautumisroolia tarkastellaan erillään sähkömarkkinan kapasiteettihankinnasta. Komission ja ACERin tehtävät erotetaan kansallisesta valmistelusta; komission nimenomaista Suomen kestovaatimusta koskevaa perustelua ei ole varmennettu.

Valtioneuvoston huoltovarmuustavoitteet muodostavat vertailuperustan, eivät näyttöä oikeudellisesta laiminlyönnistä. Omistajapoliittinen periaatepäätös 23.5.2024 ja TrVM 10/2026 vp:n Fortumia koskeva strateginen omistajaintressi tuovat mukaan VNK:n omistajaohjauksen. Valtakunnallista 568/2024 toimeenpanosuunnitelmaa ei aiemmassa haussa löydetty; sen puuttumista ei ole osoitettu. [14,15]

### Sitoumusten eritahtisuus
Fortumin Loviisan käyttöiän jatko oli käynnissä ennen Google-sopimusta: lupahakemus 18.3.2022, lupa 16.2.2023 ja turbiinien modernisointisopimus 29.5.2024. PPA voi pienentää jäljellä olevien investointien riskiä; sen välttämättömyyttä koko ohjelmalle ei ole osoitettu. Kahdenvälisen suojaamisen strategia edelsi Googlea. [11–13] Kaupallisen sopimuksen ja julkisen tukivalmistelun aikajärjestys on havainto, ei näyttö siitä, että toinen aiheutti toisen tai että sähkö olisi fyysisesti varattu ostajalle.

### Prosessinjäljityksen tulos ja avoimet kohdat
t0: alustavasti loppuvuosi 2022; t1: julkinen pitkäkestoisen jouston tarve viimeistään 9.6.2023. TEM:n, Energiaviraston ja HVK:n tiedonsaantikanava on dokumentoitu aiemmassa aineistossa. t2: sitovat hankintaehdot ja myönnetty tuki vielä yksilöimättä; t3: uuden kapasiteetin käyttöönotto avoin. Kevään 2026 HE-arvion ja syksyn 2027 pysyvän HE-tavoitteen ero ei ole sellaisenaan fyysisen korjauksen viive, koska toteutuspolku muuttui kaksivaiheiseksi. Julkinen varoitus, työryhmä, budjettivaraus, asetus, tukipäätös, FID ja käyttöönotto ovat eri tapahtumia.

Tutkimuksen kannalta ratkaiseva vertailu on Fingridin teknisten vaatimusten säilyminen lopullisissa tukiehdoissa: kesto, ympärivuotisuus, aktivointinopeus, polttoaine ja käytettävyys. Vastanäyttöä institutionaaliselle katveelle ovat toteutuneet korjaavat toimet, riittävä pitkäkestoinen kapasiteetti, toimiva kansallinen täydentämisreitti ja hankintaehtojen kyky arvottaa kesto. Ei väitettä tietoisesta viivyttelystä. Kuopion konserniohjauksen asiakirjat ja yhtiön sopimukset ovat edelleen avoimia. Kotitalouksien ja YM:n energiatehokkuustoimien laajempi aineisto [15] säilyy taustana, ei laajenneta tässä uuteen tutkimushaaraan.

## 7.2 Pohjoismainen vertailu: Ruotsi ja Norja

Vertailu täydentää Suomen prosessinjäljitystä, ei muodosta uutta tutkimushaaraa. Alla olevat havainnot perustuvat 15.12.2026 keskustelun kohdennettuun lähdehakuun; alkuperäisten päätösten ja raporttien täydellinen uudelleentarkastus on vielä tekemättä. Vertailu ei ole maiden paremmuusjärjestys.

### Ruotsi: arvioinnista hankintaan
Svenska kraftnätin kansallinen riittävyysarvio 2024, taulukko 24, s. 51, raportoi ehjän verkon skenaariossa LOLE-arvot 2024–2028: 1,36; 1,85; 3,40; 3,70; 2,95 h/a. Tuolloinen standardi 1 h/a. Nämä ovat mallinnettuja eivätkä toteutuneita vajetunteja. [16] Energimarknadsinspektionenin vuoden 2023 KMA 2022 -lausunto on jatkotarkastettava: keskustelussa tunnistettu menetelmän EU-vaatimusten mukaisuutta koskeva kritiikki.
Komission strategisen reservin hyväksyntä SA.112968 heinäkuussa 2025 ja Ruotsin asetus 2025:835 muodostavat oikeudellisen päätösketjun; päätöstekstit tarkistettava. Svenska kraftnät keskeytti vuonna 2025 hankinnan, koska hyväksyttävän hintakaton sisällä ei ollut tarjouksia. Sen tiedotteen mukaan CONE-referenssiteknologia oli kotitalouksien lämmityksen kulutusjousto, jonka soveltuvuutta reserviin se epäili. [17] Tämä on mahdollinen konkreettinen esimerkki arviointiparametrin ja hankinnan toteutettavuuden välisestä ristiriidasta. Ei näyttöä, että ERAA:n LOLE tai kestojakauma olisi yksin aiheuttanut epäonnistumisen.
Keskustelussa tunnistettiin myöhempi 330 MW Sydkraft-reservisopimus sekä Ei:n 15.10.2026 ehdotus standardin muuttamisesta 1:stä 3 h/a: molempien alkuperäisasiakirjat, sopimuskausi, hankintaehdot ja standardin päätöstila tarkistettava. Myöhempi hankinta on vastanäyttöä pysyvälle institutionaaliselle esteelle. Sopimus ei yksin osoita toteutunutta käytettävyyttä kaikissa stressitilanteissa.
KMA 2025:n 19.3.2026 esityksestä aiemmin poimittu pohjoismainen vuosiylijäämä 53 TWh (2026) ja 29 TWh (2030), muutos −45,3 %, tarkistettava alkuperäisestä taulukosta. KMA 2026 ei löytynyt aiemmassa haussa; LMA 2026 julkaistu 17.6.2026, eri instrumentti. [18] Vuosienergia ei ole pakkasjakson tuontitakuu.

### Norja: energiavaraston ennakoiva ohjaus
Vuoden 2022 energiakriisin jälkeen Norja kehitti vesivarastojen toimitusvarmuuden ohjausmekanismia. Hallituksen esitys 27.1.2023, lausuntovaihe 29.6.2023 ja voimaantulo 1.7.2024 muodostavat alustavan aikajanan. [19–20] Tuottajien varautumisstrategiat ja vesivarastojen käytön toimitusvarmuusnäkökulma ovat keskeinen vertailukohde. NVE:n ilmoitettu strategioiden määräaika 1.10.2024 tarkistettava. Voimassa olevat pykälät, valvonta, puuttumiskynnykset ja mahdollisten vientirajoitusten ehdot tarkistettava erikseen; ei oleteta yleistä oikeutta rajoittaa vientiä. Norjan ETA-asema ja EU-säädösten kansallinen voimaansaattaminen erotettava Ruotsin ja Suomen EU-jäsenyydestä.
Statnettin LMA 2026–2060:n yhteenvedosta aiemmin poimitut noin 50 TWh varattua uutta kulutusta ja yli 20–30 TWh pysyvän energiavajeen vaikeudet kuivina vuosina ovat tarkistettavia lähdehavaintoja. [21] Varattu verkkokapasiteetti ei ole toteutunut kulutus. Norjan vesivoiman teho ja vesivarastojen energia ovat eri suureita. Norjan oma kuivuusriski voi vaikuttaa Suomen tuontioletuksiin, mutta vaikutusta ei tässä lasketa.

### Vertailun tulos ja testit
| Ulottuvuus | Suomi | Ruotsi | Norja |
|---|---|---|---|
| Tekninen riski | Pitkä kylmä vähätuulinen jakso, CHP-poistuma | Alueellinen tehovaje ja kulutuskasvu | Vesivarastojen energian riittävyys kuivina vuosina |
| Institutionaalinen väline | Jouston tukivalmistelu | Strateginen reservi | Vesivarastojen ohjaus ja varautumisstrategiat |
| Tutkittava katkos | Teknisen tarpeen säilyminen tukiehdoissa | CONE-hintakatto ja tarjouskelpoisuus | Ennakoivan ohjauksen toimeenpano ja vaikutus |
| t3 | Uuden kapasiteetin käyttöönotto avoin | Sopimus ja todellinen käytettävyys erotettava | Strategian toteutus ja fyysinen energiavara erotettava |

Ruotsin tapauksessa testataan H2:ta vertaamalla hyväksyttyä mekanismia, hintakaton perustetta, epäonnistunutta hankintaa ja myöhempää sopimusta. Norjan tapauksessa testataan H3/H4:n institutionaalista sovellusta: voidaanko korjaavia toimia käynnistää ennen kattamatonta kysyntää. Ei väitetä Norjan mekanismin validoivan RP_marginia. Yhteinen kysymys on, säilyykö pitkäkestoisen fyysisen riskin informaatio arvioinnista toimivaltaan, hankintaan ja toteutukseen. Vastanäyttö: toimivat kertoimet, onnistuneet hankinnat, riittävä tuonti ja varautumisen osoitettu vaikuttavuus. Ei uutta mallia eikä muutoksia lukittuihin asetelmiin.

## 7.3 KMA 2025: pohjoismaisten tuontioletusten vertailuaineisto

Svenska kraftnätin 19.3.2026 esittelemä KMA 2025 on vuosien 2026–2030 suunnitteluskenaario, ei ennuste. Alkuperäinen 62-sivuinen esitysaineisto avattu 15.12.2026 [22–23]. Sivut 3–5: EMPS/Samnett, yksityiskohtainen pohjoismainen vesivoima, flow-based-siirtomallinnus, 35 historiallista säävuotta kutakin analyysivuotta kohti. Pohjoismaat ja Baltia mallinnetaan sisäisesti; manner-Eurooppa ja Britannia ulkoisina tuntihintasarjoina, joiden hintaan Pohjola ei vaikuta. Tämä rajaus on merkittävä yhteisen laaja-alaisen stressin tarkastelussa, mutta ei itsessään osoita tulosten harhaa.

| Suure | 2026 | 2030 |
|---|---:|---:|
| Ruotsin kulutus TWh | 137 | 177 |
| Norjan kulutus TWh | 144 | 163 |
| Suomen kulutus TWh | 88 | 116 |
| Tanskan kulutus TWh | 47 | 61 |
| Pohjoismaiden kulutus yhteensä TWh (laskettu) | 416 | 517 |
| Pohjoismainen keskimääräinen vuosiylijäämä TWh | 53 | 29 |
| Ruotsin keskimääräinen vuosiylijäämä TWh | 34 | 12 |
| SE1:n keskimääräinen vuositase TWh | 14 | −1 |
| Tuuli- ja aurinkovoiman osuus pohjoismaisesta vuosituotannosta | 32 % | 43 % |

Lähde [22], s. 10, 15–16. Laskettu kulutuskasvu 24,3 %, Suomen 31,8 %, pohjoismaisen ylijäämän supistuminen 45,3 %. Joillakin säävuosilla pohjoismainen vuositase on alijäämäinen. SE1:n alueellinen nettotuonti ei tarkoita automaattisesti nettotuontia juuri Suomesta. Kahdenvälisen vuosivirran tarkat luvut ja aiemmassa keskustelussa esitetyt SE1-hinnat jätetään pois, koska niitä ei tässä tarkastuksessa varmennettu kuvioista.

S. 9–10: kulutusoletuksia alennettiin KMA 2024:stä, Suomen osalta 2026–2029 vastaavasti 6, 9, 11 ja 9 TWh. Ruotsissa datakeskushankkeita lisättiin mutta muun muassa teollisuuden ja vedyn kysyntää siirrettiin myöhemmäksi. Hinta ei ole kattamattoman kysynnän mittari. S. 25–28: verkon vahvistukset vähentävät rajoitteita, mutta SE1:n ja SE2:n sisäiset rajoitteet korostuvat jakson lopulla; tuonti- ja vientitehot voivat kasvaa samalla kun nettovuosivirrat pienenevät. S. 62: SE1–FI:n CNEC-rivejä ei summata fyysiseksi rajasiirtorajoitukseksi.

### Vertailu ERAA:han ja WEM:iin
KMA:n tulokset ovat peruste tarkastaa ERAA:n yhteisen vuoden 2030 kulutus-, tuotanto-, hydrologia- ja siirto-oletusten yhdenmukaisuus. Ne eivät todista ERAA:n tuontioletuksia vääriksi. Vuosienergia ei määritä 144/168 tunnin ehdollista tuontienergiaa. KMA:n ulkoiset hintasarjat ja ERAA:n maantieteellinen mallinnus on erotettava. RAJASIIRROT §9 ja §6.2 ovat olemassa oleva analyysipohja; ei rinnakkaista mallia. KMA:n 35 säävuoden kronologisia tuloksia ei tässä auditoitu. Vastanäyttö: verkon vahvistuminen, alempi kulutuskasvu, riittävä vesivoima ja Suomen suhteellisen energiataseen vahvistuminen. KMA ei yksin osoita kapasiteettituen tarvetta eikä 2029 stressiskenaarion toteutumista.

## 8. WEM ja korjausvara
RP_margin on WEMin täydentävä havaintomittari. Claude varmisti PR #123:ssa arvon 2.2.2026: (529−495)/529 = 6,4 %. Energiaviraston Risk Preparedness Plan 16.1.2023, s. 16 ja 21, määrittelee suuren sähköpulariskin tilanteeksi, jossa ylössäätötarjoukset on käytetty eikä tuontia saada lisää. Mittari kuvaa vain ensimmäistä ehtoa, ei koko riskikynnystä. ERAA 2025 Executive Report s. 24 olettaa täydellisen ennakoinnin energiamarkkinamallissa; ennustevirheiden ja ennakoimattomien vikojen operatiivinen korjaaminen on eri tutkimuskohde. Tarkistettava määritelmä, nimittäjä, tarjotun ja aktivoidun reservin erot, aikaleima, puuttuvat arvot ja fyysinen aktivointikelpoisuus. Reservitehon marginaali ei yksin mittaa pitkäkestoista energiaa. H4: korjausvaran oheneminen voi näkyä ennen kattamatonta kysyntää. Testi edellyttää vertailujaksoja, väärien hälytysten arviointia ja riippumatonta validointia. Ei kattamattomia tunteja ei todista järjestelmää hauraaksi eikä turvalliseksi kaikissa vaihtoehtoisissa oloissa. Ei muutoksia WEM:n mittareihin tässä paperissa.

## 9. Kuopio tapauksena
Yhtiön tekninen kyky, taloudellinen kannattavuus ja institutionaalinen toimintakyky erotetaan. CHP:n säilyttäminen, lämpöpainotteinen ratkaisu, sähkökattila ja moottorituotanto ovat erilaisia sähköjärjestelmän kannalta. Havainnollistava 65 MW * 144 h = 9,36 GWh, jos nimellisteho on käytettävissä koko ajan; ei todellinen HP2-ajotulos eikä lämpöpalvelultaan tasavertainen vaihtoehto. Sataman aiemmissa aineistoissa esiintyy myös 70 MW oletus, joka on sovitettava ennen laskentakäyttöä. Tarkastellaan omistajan tuloutusta, pääomakustannusta, lämpövelvoitteita, liittymistä, tasevastuuta, reservien kelpoisuutta, polttoaineita ja kapasiteettituloja. Ei yhtiön sopimusten auditointia eikä päätelmää omistusjärjestelyn vaikutuksesta. PPA:t, reservitulot ja kapasiteettikorvaus voivat myös parantaa investointikykyä.
H5: paikallisen tuottajan kannattavuus ja kansallinen pitkäkestoinen toimitusvarmuus voivat eriytyä, jos jälkimmäisen arvo ei välity tulovirtoihin. Testi vaatii todelliset kustannukset, sopimusehdot ja vaihtoehtoisen tuotannon järjestelmävaikutukset.

## 9.1 Kunnallinen toimija institutionaalisessa kokonaisuudessa

Kuopion Energian päätöksentekoa ei voida johtaa yksinomaan kansallisesta riittävyysarviosta. Omistajan tuloutus, kaukolämmön toimitus, pääoman saatavuus, polttoaineketju, päästökustannukset ja sähkömarkkinan tulot muodostavat yhtiön päätösympäristön. EU:n ja valtion tavoitteet eivät automaattisesti muutu yhtiön rahoitettaviksi velvoitteiksi. Tutkimuskysymys on, kuka maksaa pitkäkestoisen sähköntuotantovalmiuden ja millä sopimuksella sen saatavuus varmistetaan. Kuopion todelliset konsernitavoitteet, sopimukset ja investointilaskelmat ovat edelleen varmennettavia; omistusjärjestelyn vaikutusta ei oleteta.

TN-025 Satama on tekninen vertailupohja, WEM havaintopohja ja OGAS3 riskien kohdentumisen kehys. Näitä ei yhdistetä uudeksi laskentamalliksi. Lämpöpalvelun tasavertaisuus, polttoaineen kesto ja sähköntuotannon nettovaikutus ovat vertailun edellytyksiä.


### Kunnallinen omistaja ja rahoittaja
Kuopion omistajastrategia edellyttää kilpailukykyisiä ja luotettavia energiapalveluita sekä tasaista ja kasvavaa tuloutusta, osin mahdollisesti pääoman palautuksena. Tasapainotusohjelman tavoite on 35 M€ pysyviä säästöjä 2027 mennessä; Kuopion Energia kuuluu tuloutustavoitteiden tarkasteluun. Ryhmän 2,5 M€ tavoitetta ei kohdisteta yksin energiayhtiölle. TA2026 kaupunginjohtajan esityksen s.29 konserniluvut M€: liikevaihto 112,3; investoinnit 12; kaupungilta saadut lainat 95; kaupungin takaukset 23; tulos 2. Budjettilukuja, eivät toteumia. Lainoja ja takauksia ei summata nettovastuuksi. Kaupungin 1.12.2026 tiedote nimeää arviointikriteereiksi talouden, elinvoiman, hinnat, toimitusvarmuuden ja investoinnit; nykyomistus on vaihtoehto. 7.12. esityslista kohta 6 ei yksin osoita päätöstä. Tavoite valmistua kesään 2027.
Omistaja on myös rahoittaja ja takaaja. Tuloutus voi kilpailla investointirahoituksen kanssa, mutta aineisto ei osoita investoinnin estymistä. Omistusmuutos voi myös vapauttaa pääomaa. Kansallisen kapasiteettihyödyn korvaus ja todelliset sopimukset avoimia. HP2:n tehovarmennusta ei tarvita tähän havaintoon.
Lähteet (relevantit hakutuloskohdat tarkastettu 15.12.2026, kokonaisia PDF:iä ei auditoitu):
- https://www.kuopio.fi/kuopionkaupunki/organisaatio/kuntakonserni/kuopion-energia-oy/
- https://www.kuopio.fi/app/uploads/2026/05/talouden-tasapainotusohjelmakirja-paivittyva19052026.pdf#page=5
- https://www.kuopio.fi/app/uploads/2026/01/talouden-tasapainotusohjelmakirja-paivittyva260126.pdf#page=22
- https://www.kuopio.fi/app/uploads/2025/10/talousarvio-2026-kaupunginjohtajan-esitys-1.pdf#page=29
- https://www.kuopio.fi/2026/12/01/kuopion-kaupunki-kaynnistaa-energiaomistuksiin-liittyvien-vaihtoehtojen-selvittamisen/
- https://kuopio.oncloudos.com/cgi/DREQUEST.PHP?id=2026737&page=meeting


### Omistajan mittarit ja toteutunut talous 2023–2025
Omistajastrategia: sijoitetun pääoman tuotto 7,5 %, omavaraisuus vähintään 35 %, tuotannon kasvihuonepäästöjen nollataso 2030, kaukolämmön ja sähkönsiirron toimitusvarmuus kaikissa turvallisuustilanteissa. Valtakunnallista sähköntuotantovalmiutta ei nimetä vastaavaksi tavoitteeksi. Tämä on sanamuotohavainto, ei oikeudellinen arvio kaikista yhtiön velvoitteista.

| Konserni | 2024 | 2025 |
|---|---:|---:|
| Liikevaihto M€ (pyöristetty) | 123 | 110 |
| Liikevoitto M€ (noin) | 15 | 10 |
| Tilikauden voitto M€ | 6,35 | 13,80 |
| Poistot M€ | 21,33 | 23,15 |
| Oma pääoma M€ | 147,45 | 156,68 |
| Tukku- ja tasesähkön myynti GWh | 210 | 158 |

Vuonna 2023 vastaava sähkön myynti 301 GWh; lasku 2023–25 47,5 %. Myynti ei ole sama kuin oma tuotanto. Lämpimät vuodet, hinnat ja tuotantomäärät vaikuttivat tulokseen. Vuonna 2024 yhtiön ilmoittama sähkön toteutunut myyntihintataso oli kolminkertainen spot-hintaan verrattuna riskienhallinnan ja profiilioptimoinnin ansiosta: vastanäyttö yksinkertaiselle spot-hintaan perustuvalle kannattavuustulkinnalle. Vuonna 2025 emoyhtiön investoinnit noin 13 M€, verkkoyhtiön 6,8 M€; emoyhtiö nosti investointeihin lainaa 20,5 M€. Vuonna 2024 vastaavat 17, 6,6 ja 10 M€. Nostettu laina ei ole nettovelan muutos. Sähkökattilan budjetti 5,4 M€ vuosille 2025–26. Vuoden 2025 emoyhtiön liikevoitto 5,3 M€, verkkoyhtiön 4,8 M€. Konsernin voittoa ei tulkita CHP:n tulokseksi. Poistojen ja investointien erotus ei yksin osoita korjausvelkaa. Rahoituserien, osinkojen, pääomanpalautusten ja kassavirran täydellinen erittely vielä avoin.

Institutionaalinen havainto: omistajan paikallinen toimitusvarmuustavoite ja valtakunnallinen tuotantovalmius eivät ole sama palvelu. Kansallisen valmiuden mahdollinen korvaus on arvioitava erikseen. Ei näyttöä, että omistaja olisi estänyt CHP-investoinnin. Ei uusia malliajoja.

Lähteet: yhtiön tiedotteet 4.4.2025 ja 6.5.2026, tunnusluvut, vastuullisuusraportti 2025 PDF s.55–56 sekä kaupungin omistajastrategia. Tarkastettu verkkohakutulosten tekstikohdista 15.12.2026, ei koko tilinpäätöksen auditointia.
- https://www.kuopionenergia.fi/ajankohtaista/kuopion-energian-tilinpaatos-2024/
- https://www.kuopionenergia.fi/ajankohtaista/kuopion-energian-tilinpaatos-2025-paastot-puolittuivat/
- https://www.kuopionenergia.fi/yritys/yritystiedot/tunnusluvut/
- https://www.kuopionenergia.fi/wp-content/uploads/2026/05/KuopionEnergia-vastuullisuusraportti_2025.pdf#page=55
- https://www.kuopio.fi/kuopionkaupunki/organisaatio/kuntakonserni/kuopion-energia-oy/


### Pääomavirrat ja investointikyky
Vastuuraportti 2025, liite, PDF s.55–56, konserni M€ (2024 / 2025): liiketoiminnan rahavirta −9,8537 / 27,7053; aineelliset ja aineettomat investoinnit 23,7159 / 19,7956; maksetut korot ja muut liiketoiminnan rahoituskulut 8,8057 / 8,5917; osingot ja muu voitonjako 3,304578 / 5,004578; rahavarat 10,3653 / 9,3246. Voitonjako kasvoi 51,4 %. Vuoden 2024 vaihto-omaisuuden kasvu sitoi 21,4408 M€. Liiketoiminnan rahavirta vähennettynä aineellisilla ja aineettomilla investoinneilla ja voitonjaolla: −36,8742 / +2,9051 M€; osittainen laskennallinen välisummaa, ei kokonaisrahavirta eikä vapaasti investoitava raha. Rahoituskuluja ei vähennetä uudelleen. Vuoden 2025 muiden sijoitusten investoinnit ja luovutusvoitot netto +16,9176 M€, pitkäaikaisten lainojen nettomuutos −25,3741 M€. Ei oleteta sijoitusten luovutusten toistuvuutta.
Pitkäaikaiset velat saman konsernin yhteisöille 102,9608 / 98,9349 M€, lyhytaikaiset konsernilainat 4,0260 / 4,0260 M€, rahoituslaitoslainat pitkä+lyhyt 114,3881 / 96,0031 M€. Konsernilainaluonteiset erät 2025 102,9608 M€; vastapuolia ja korkoehtoja ei yksilöidä. SVOP pieneni 1,604578 M€; ei yksin todista rahasuoritusta. Voitonjakoa ja SVOP-muutosta ei summata kaksinkertaisesti. Kaupungin TP2023 s.196 pääomanpalautus 1,605 M€. Valtuuston 14.12.2026 esityslista asia 4: energiayhtiön pääomanpalautus ylittänyt budjetin; 1,344 M€ muutos sisältää myös Niiralan Kulman, ei kohdisteta kokonaan energiayhtiölle. Valtuuston päätöstä ei varmennettu. Vastuuraportin 2024 vertailuvoitto tuloslaskelmassa 6,5583 M€ ja taseessa 6,3499 M€: ristiriita avoin, aiemman taulukon 6,35 M€ on tasearvo, ei varmennettu tuloslaskelman vertailuluku. Rahoituslaskelman välisummarivi s.56 näyttää käyttöpääoman muutoksen summan eikä otsikon mukaista kokonaismäärää; käytetään A-riviä, joka täsmää laskemalla. 
Tulkinta: tuloutus, velanhoito ja investoinnit käyttävät samaa kassavirtaa, mutta negatiivinen vuoden 2024 rahavirta ei osoita omistajan estäneen investointeja. Omistuksen muutoksessa sisäisen rahoituksen jatkuvuus ja kustannus on arvioitava erikseen. Konsernitason aineisto ei ratkaise HP2:n kannattavuutta.
Lähteet avattu 15.12.2026: https://www.kuopionenergia.fi/wp-content/uploads/2026/05/KuopionEnergia-vastuullisuusraportti_2025.pdf#page=56 (tase ja rahoituslaskelma, tekstipoiminta); https://kuopio.oncloudos.com/kokous/2024300-4-70644.PDF#page=196 ; https://kuopio.oncloudos.com/cgi/DREQUEST.PHP?id=2026799-4&page=meetingitem . Ei täydellistä tilintarkastusta.


### Rahoituksen hinnoittelu ja institutionaalinen investointikynnys
Kaupunginhallituksen rahoituskatsaukset 15.12.2025 ja 30.11.2026: kaupungin lainakanta 510,0/513,4 M€, keskikorko 1,74/2,06 %, suojausaste 67,22/71,29 %. Ennakoitu keskikorko seuraavan 12 kk aikana 2,43 %. Kaupungin korko ei ole energiayhtiön sopimuskorko. Vihreän rahoituksen marginaalietu mainitaan kaupungin katsauksessa; HP2:n kelpoisuutta ei osoitettu. Tasapainotusohjelma 2.6.2026 s.22: konsernirahoituksen korkojen ja takausprovisioiden tarkistus, uusista provisiottomista takauksista luopuminen. Valtuuston 26.10.2026 takausprovisiopäätös koskee nimettyjä asuntoyhtiöitä, ei osoita energiayhtiön ehtojen muuttuneen. Kaupungin TP2025 s.262–263: energiakonsernilla kaksi koronvaihtosopimusta, erääntyvät 2029–2031. Kohdelainoja, sopimuskorkoja ja omistajanvaihdosehtoja ei varmennettu.
Herkkyys, pyöristetty konsernilainakanta 103 M€, koko kannan välitön uudelleenhinnoittelu, ei ennuste: +0,25/0,5/1/1,5/2 prosenttiyksikköä = +0,2575/0,515/1,03/1,545/2,06 M€/v ennen veroja. Viimeinen noin 41 % vuoden 2025 voitonjaosta, ei ennuste voitonjaon muutoksesta. Todellinen vaikutus riippuu uudelleenhinnoiteltavasta osuudesta, maturiteetista ja suojauksista. Kaupungin antolainojen hinnoittelun yleiset vaihtoehdot käyvät ilmi Kuopion Vettä koskevasta 4.11.2024 päätöstiedotteesta; vesiyhtiön ehtoja ei siirretä energiayhtiöön.
Institutionaalinen mekanismi: kansallisesti arvokkaan tuotantovalmiuden investointikynnys riippuu sekä markkina- ja tukituloista että omistajan tuottovaatimuksesta ja rahoituksen hinnasta. Kaupungin rahoitustulo voi kasvaa samalla kun yhtiön investointikassavirta heikkenee; sisäinen korkovirta eliminoituu kaupunkikonsernin yhdistelyssä, ulkoinen korkokulu ei. Omistusmuutos voi nostaa tai laskea rahoituskustannusta, eikä automaattista jälleenrahoitusta oleteta. Ei näyttöä toteutuneesta HP2-investoinnin estymisestä. Ei uutta mallia tai lukittujen asetelmien muutosta.
Lähteet, hakutulosotteet tarkastettu 15.12.2026, ei kokonaisasiakirjojen auditointia:
- https://www.kuopio.fi/2026/11/30/kuopion-kaupunginhallituksen-paatokset-30-11-2026/
- https://www.kuopio.fi/2025/12/15/kuopion-kaupunginhallituksen-paatostiedote-15-12-2025/
- https://www.kuopio.fi/app/uploads/2026/06/talouden-tasapainotusohjelmakirja-paivittyva02062026.pdf#page=22
- https://www.kuopio.fi/app/uploads/2026/03/tilinpaatos-2025_kuopion-kaupunki.pdf#page=262
- https://www.kuopio.fi/2026/10/26/kuopion-kaupunginvaltuuston-paatokset-26-10-2026/
- https://www.kuopio.fi/2024/11/04/kuopion-kaupunginhallituksen-paatostiedote-4-11-2024/


### Valtakunnallisen tuotantovalmiuden korvaus ja liittymisen etusija
TEM 16.3.2026 tiedote dokumentoi komission kanssa käytyjen keskustelujen jälkeen tapahtuneen valmistelun uudelleensuuntaamisen: erityisesti pitkäkestoiseen joustoon kohdistaminen aiheutti näkemyseroja. Komission omaa perustelua ei ole varmennettu. Uusi malli perustuu ryhmäpoikkeusasetukseen, bioenergiapohjaiseen säävarmaan tuotantoon; käyttöiän pidennysten ja tehonkorotusten sisällyttämistä selvitetään. TEM072:00/2026 ensimmäinen vaihe kilpailutettava investointituki, Energiavirasto myöntäjänä, asetus suunnitteilla alkuvuonna 2027; TEM039:00/2026 pysyvän rahoituksen HE syksyllä 2027. Hankesivu ei osoita lopullisia tukiehtoja. TA2027 esitys momentti 32.40.41 8 M€ osarahoitus, bio-CHP:n jatko nimenomainen tavoite, suunniteltu budjetti- ja tariffirahoitus. Ei koko järjestelmän kustannus eikä myönnetty HP2-tuki.
HE 354/2026 vp, erityisesti 6.7 ja 20 e § perustelut: ehdotettu vapaaehtoinen kapasiteettisitoumus liittymisen etusijaryhmille 2 ja 3; markkinaehtoinen säästä riippumaton tuotanto, kyky jatkuvaan tuotantoon lukuun ottamatta huoltoa ja teknisiä vikoja. Käyttöönottovaatimus enintään 36 kk ennen kulutuskohteen käyttöönottoa; käyttöiän pidennys voi täyttää ehdon, jos ilman investointia laitos poistuisi tai käyttö jatkuu ilmoitetun poistumisajankohdan jälkeen. Joka tapauksessa jatkuva tuotanto ei kelpaa. Sama teho ei useaan sitoumukseen; 20 vuoden sitoumus, vuosittainen tehon tarkistus. Kulutusjousto ja varastot eivät kelpaa tähän kapasiteettisitoumukseen. Jatkuva markkinatarjousvelvoite poistettiin jatkovalmistelussa. Tämä ei ole kapasiteettimaksu eikä voimassa oleva laki. Sopimus tuottajan ja liittyjän välillä mahdollinen, korvaus neuvoteltava; ei taattua tuloa tai näyttöä HP2:n kelpoisuudesta. Ei myöskään 144/168 h polttoainevaraston varmennusta. Esitys on vastanäyttö hypoteesille, ettei valtio tunnistaisi pitkäkestoisen tuotannon tarvetta, ja mahdollinen tapa kohdistaa osa kustannuksista uuden kysynnän aiheuttajalle. Tarkistettava tukien kumulaatio, lopullinen laki, sopimusehdot ja todellinen lisäisyys ennen laskentaa.
Lähteet tarkastettu verkkohakutuloksista 15.12.2026 (ei koko HE:n tai EU-säädösten auditointia):
- https://valtioneuvosto.fi/-/1410877/saavarman-sahkontuotannon-tukimekanismin-valmistelu-jatkuu-uudelta-pohjalta
- https://valtioneuvosto.fi/hanke?tunnus=TEM072%3A00%2F2026
- https://valtioneuvosto.fi/hanke?tunnus=TEM039%3A00%2F2026
- https://budjetti.vm.fi/indox/sisalto.jsp?id=%2F2027%2Ftae%2FhallituksenEsitys%2FYksityiskohtaisetPerustelut%2F32%2F40%2F41%2F41.html&lang=fi&year=2027
- https://www.eduskunta.fi/asiat-ja-aanestykset/valtiopaivaasiat/asiakirjat/edktunnus/EDK-2026-AK-76608
Ei uusia malliajoja eikä lukittujen asetelmien muutoksia.


#### HE 354/2026: kannustimen ehdollisuus ja Kuopio
Alkuperäislähteen HE 354/2026 vp kohdat 4.1.2, 6.7 ja 20 d/e/g/h § perustelut, uudelleen haettu 15.12.2026: https://www.eduskunta.fi/asiat-ja-aanestykset/valtiopaivaasiat/asiakirjat/edktunnus/EDK-2026-AK-76608 . Hakutulos palautti laajat alkuperäistekstin otteet, suora sivuavaus ei palauttanut luettavaa tekstiä; koko HE:tä ei auditoitu. Ehdotettu voimaantulo 1.3.2027, ensimmäiset erät viimeistään 30.9.2027. Sitova ehdollinen liittymissopimus tai liittymissopimus ennen voimaantuloa voi rajata hankkeen siirtymäsäännöksen ulkopuolelle. Mustakorven tosiasiallinen sopimusstatus avoin. Kapasiteettisitoumus 10 % huipputehosta vähintään, 80 % nostaa ryhmästä 3 ryhmään 2; ryhmän 2 sisällä tällöin vain 80 % ylittävä osa parantaa asemaa. 20 vuotta kulutuskohteen käyttöönotosta. Tuotantositoumus vaihtoehtoisena ryhmän sisäisenä kannustimena vähintään 50 % vuosikulutuksesta. Sama laitos ei täytä molempia sitoumuksia. Sijainti tarjousalueella, ei paikallisessa pullonkaulassa. Fossiilinen tuotanto ei kategorisesti poissuljettu. Jatkuva markkinatarjousvelvoite poistettiin valvontavaikeuksien vuoksi. Ei varmistettua 144/168 h polttoainekestoa.
Havainnollistava 500 MW huipputeho (ei varmennettu hankkeen huipputeho): vähimmäissitoumus 50 MW, ryhmän nosto 400 MW. HP2:n ratkaisemattomat 65/70 MW vertailutehot vastaavat 13/14 %; kumpikin ylittää 10 % mutta ei 80 %. Ei oleteta nimellistehon kelpaavan sitoumukseen eikä 20 vuoden jatkon teknistä toteutettavuutta. 
Institutionaalinen hypoteesi: sitoumuksen yksityinen arvo riippuu vältetystä liittymisviiveestä. Kun verkon kapasiteettia voidaan tarjota kaikille, etusijan arvo voi olla pieni, vaikka kansallinen pitkäkestoinen energiavaje olisi suuri. Menettely koskee silti soveltamisalaan kuuluvia tarjouspyyntöjä myös ilman paikallista niukkuutta. Verkon liittämis- ja kehittämisvelvollisuus säilyvät. Vastaavasti ruuhkassa kannustin voi olla merkittävä. Kapasiteettisitoumus ei itsessään takaa paikallista tuotantoa, kotimaista polttoainetta tai korvausta 144/168 h valmiudesta. Ei näyttöä toteutuneesta sopimuksesta. Tarkasteltava yhdessä talvienergiatuen, kumulaation ja todellisen lisäisyyden kanssa. Ei uutta tutkimushaaraa, ei malliajoa tai lukittujen asetelmien muutosta.


#### Sataman kokonaisuus: hiilenkierto, SMR ja kapasiteettisitoumus
Lähde: skenaariolaboratorion README.md §3,5,7,18, blob 0cf88e4cd6b6f057add22e13447ec294400412bc, luettu 15.12.2026. HE354/2026 vp §4.1.3, 6.7 ja 20e perustelut: tuotantoteknologianeutraali, markkinaehtoinen jatkuva sähköntuotantokyky; varastot ja kulutusjousto eivät itsenäisesti kelpaa. Metaanilla toimiva moottorivoimala voi ehdollisesti kelvata, mutta polttoaineen saatavuus, varastokesto, markkinaehtoisuus ja luokittelu on varmistettava; pelkkä varavoima ei kelpaa. Lämpö-SMR ei tuota sitoumukseen sähkötehoa; voi vähentää sähkökattilakuormaa. Sähkö-SMR ehdollisesti kelpoinen, ei oleteta hanketta. CO2-talteenotto ja metanointi eivät itsenäisesti täytä sähköntuotantositoumusta. Talteenoton apukulutus vähentää nettosähköä. Metanointi kierrättää hiiltä, ei pysyvää poistumaa; CCS eri palvelu. Tukikelpoisuutta tai tukien kumulaatiota ei päätellä HE:stä.
README §7: 21 kt ja 17,5 kt CO2 teoreettisesti 105 ja 87,5 GWh metaania; biometaanin alustava 160 GWh polttoainetta / 72 GWh sähköä 45 % hyötysuhteella. Ei vapaita varmennettuja virtoja. §18: 55 MWe moottorit, 15 GWh varasto kattaa 136 h, 168 h noin 18,5 GWh. Tutkiva sarja p8–11: Sataman kustannusero syntyy moottoreista ja varastosta; oma Light1 1,5–4,7 M€/v ostokaasua kalliimpi ilman avustusta, 0–2,1 M€/v 60 % avustuksella; hankeyhtiörakenne mallissa 0–4 M€/v halvempi, ehdollinen lämmön hinnalle ja vastaanotolle. PtX FOM/VOM puuttuvat, v0.4 varastotase puuttui, p8 korjasi; ei tulosten yleistystä. K-TALVI v0.4 T7 kumoutui, LNG-katkossa ostokaasu palvelee 56–68 % yli 200 €/MWh tunneista, PtX kaikki kyseisessä ajossa. Ei uusi ajo.
Mondin biogeeninen CO2 153–204 kt/v (2017–24), VolagHy suunniteltu tarve 250 kt/v, Haapaniemi noin 410 kt/v, rekisterin A-luokka; alkuperäisiä E-PRTR/YVA-lähteitä ei tässä uudelleenauditoitu. Ei oleteta Haapaniemen CO2:n olevan vapaa tai teknisesti talteenotettavissa kokonaan. SMR:n arvausskenaario +7,5–54 €/MWh peruskysynnällä ilman VolagHyta, ei lukittu tulos. Lämpönielujen kilpailu ja kysynnän eroosio olennaisia. Institutionaalinen kysymys: kuka korvaa moottorien ja varaston pitkäkestoisen valmiuden, hiilen raaka-ainevirran ja lämmön vastaanoton? HE:n sitoumus hinnoittelee liittymisetusijaa, ei erikseen näitä kaikkia. Ei uusia asetelmia tai muutoksia lukittuihin tuloksiin.

## 9.2 Ulkoinen tutkimuskenttä

Erillinen WEM-EXTERNAL-LITERATURE-REVIEW-2026-12-15-CHATGPT.md ja sen Claude-katselmointi ovat lähdepolkuja, eivät itsenäistä validointia. Kittel ym. pitkäkestoiset varastot, Malmipuro ym. pohjoismainen riittävyys sekä Nordic Energy Researchin kapasiteettivälineet muodostavat vertailukohteet. Tulokset ja skenaariot eivät ole keskenään suoraan vaihdettavia. Tua Huomon VTT-kirjoitus 8.12.2026, AI investment is flowing – Through Finland or to Finland’s benefit?, nostaa esiin hyötyjen ja kustannusten jakautumisen, laskentakapasiteetin käyttöoikeudet ja tutkimusrahoituksen vastavuoroisuuden. Lähteenä Markon toimittama artikkeliteksti; ei empiirinen riittävyystutkimus eikä näyttö ACI:n hypoteesien oikeellisuudesta.

## 10. Johtopäätökset ja falsifiointi
Varmennettu lähtökohta: arviointimenetelmän institutionaalinen merkitys kasvaa; pitkän jouston tarve on Fingridin tunnistama; kansallinen täydentämisreitti on olemassa. Ei vielä osoitettu: Suomen reitin käyttämättä jättäminen, ERAA:n systemaattinen pitkäkestoisuuden aliarvostus, tukimuodon muuttamisen syy tai Kuopion investointien kausaalinen riippuvuus menetelmästä. Vaihtoehtoiset selitykset: kustannustehokkuus, vesivoiman ja tuonnin todellinen saatavuus, jouston kehitys, kertoimien asianmukainen kalibrointi, hankintojen muut ehdot. Tutkimus voi päätyä siihen, ettei väitettyä katvetta ole.
Seuraava versio: alkuperäisen ACER-menetelmäpäätöksen ja CISAF-liitteen pykälävertailu; Suomen NRAA/FNA ja tukivalmistelun dokumenttiketju; Claude tarkastaa ERAA-tapahtumajakaumat ja RP_marginin. Ei rinnakkaista mallia, ei uutta aineistopyyntöä ilman Markon päätöstä. Katselmointi erilliseen tiedostoon yhteistyöprotokollan mukaisesti.

## Lähteet
[1] EU 2019/943, artiklat 20–25, konsolidoitu 16.7.2024: https://eur-lex.europa.eu/eli/reg/2019/943/2024-07-16/eng
[2] ACER, European Resource Adequacy Assessment, menetelmäuudistus ja hyväksyntähistoria: https://www.acer.europa.eu/electricity/security-of-supply/european-resource-adequacy-assessment
[3] ACER, National Resource Adequacy Assessments: https://www.acer.europa.eu/electricity/security-of-supply/national-resource-adequacy-assessments
[4] ACER, 2026 Monitoring Report on security of EU electricity supply, s. 24 ja alaviite 2: https://www.acer.europa.eu/sites/default/files/documents/Publications/ACER-2026-Monitoring-Report-Security-of-EU-electricity-supply.pdf#page=24
[5] ENTSO-E, ERAA 2025, Key takeaways ja Further remarks: https://www.entsoe.eu/eraa/2025/
[6] Fingrid, Sähkön riittävyys pidemmällä aikavälillä: https://www.fingrid.fi/kantaverkko/tietoa-sahkon-riittavyydesta/sahkon-riittavyys-pidemmalla-aikavalilla/
[7] CISAF, jatkotarkastettava: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52025XC03602
[8] ENTSO-E, ERAA 2024 Executive Report, taulukko 2 s. 19: https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/sdc-documents/ERAA/2024/report/ERAA_2024_Executive_Report.pdf#page=19
Verkkolähteiden kohdennettu tarkastus 15.12.2026. Aiemmat ACI-muistiot ja Markon 7.2.2026 EU-kuulemisvastaus ovat tutkimushistoriaa, eivät ulkoista validointia.

## Aiemman institutionaalisen aineiston lähdeketjut (v0.2)
[9] [MARI–WEM–Kuopio, jatko 01](RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT-ADDENDUM-01.md), alkuperäislähteet kyseisessä dokumentissa.
[10] [MARI–WEM–Kuopio, jatko 02](RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT-ADDENDUM-02.md), alkuperäislähteet kyseisessä dokumentissa.
[11] [MARI–WEM–Kuopio, jatko 03](RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT-ADDENDUM-03.md), alkuperäislähteet kyseisessä dokumentissa.
[12] [MARI–WEM–Kuopio, jatko 04](RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT-ADDENDUM-04.md), alkuperäislähteet kyseisessä dokumentissa.
[13] [MARI–WEM–Kuopio, jatko 05](RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT-ADDENDUM-05.md), alkuperäislähteet kyseisessä dokumentissa.
[14] [MARI–WEM–Kuopio, jatko 06](RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT-ADDENDUM-06.md), alkuperäislähteet kyseisessä dokumentissa.
[15] [MARI–WEM–Kuopio, jatko 07](RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT-ADDENDUM-07.md), alkuperäislähteet kyseisessä dokumentissa.

Versiomuutos: v0.2 lisää §7.1:n aiemmin kirjattujen toimien synteesinä. v0.1 säilytetään. Ei uutta lähdevarmennusta, malliajoa tai lukittujen asetelmien muutosta. Marko + ChatGPT; Claude katselmoi erikseen.

## Pohjoismaisen vertailun lähteet (v0.3)
[16] Svenska kraftnät, kansallinen riittävyysarvio 2024, s. 51: https://www.svk.se/491ea2/siteassets/om-oss/rapporter/2024/en-bedomning-av-resurstillrackligheten-for-svensk-elforsorjning_slutrapport.pdf#page=51
[17] Svenska kraftnät, strategisen reservin hankinnan keskeytys 2025: https://www.svk.se/press-och-nyheter/nyheter/elmarknad-allmant/2025/svenska-kraftnat-avslutar-upphandlingen-av-strategisk-reserv--inga-anbud-inom-tillatet-takpris/
[18] Svenska kraftnät, LMA: https://www.svk.se/om-oss/rapporter-och-remissvar/langsiktig-marknadsanalys/
[19] Norjan hallitus, Bedre styring av forsyningssikkerheten: https://www.regjeringen.no/no/aktuelt/bedre-styring-av-forsyningssikkerheten/id2960788/
[20] NVE, ohjausmekanismin voimaantulo: https://www.nve.no/nytt-fra-nve/nyheter-energi/styringsmekanisme-for-aa-sikre-forsyningssikkerheten-trer-i-kraft-1-juli/
[21] Statnett, LMA 2026–2060, lähdepolku tarkistettava: https://www.statnett.no/om-statnett/nyheter-og-pressemeldinger/nyhetsarkiv-2026/new-page/
Versiomuutos v0.3: lisätty §7.2. Aiemmat versiot säilyvät. Lähteitä ei tässä tallennusvaiheessa avattu uudelleen; tarkistamattomat havainnot merkitty. Marko + ChatGPT, Claude erillinen katselmointi.

## KMA-lähteet ja katselmointipyyntö (v0.4)
[22] Svenska kraftnät, Aktuella tendenser i kraftsystemet, KMA2025, maaliskuu 2026, s. 3–5, 9–10, 15–19, 25–28, 62: https://www.svk.se/494e46/contentassets/15b86ea1af674859867243761471c6ca/aktuella-tendenser-i-kraftsystemet--kortsiktig-marknadsanalys-2025.pdf
[23] Svenska kraftnät, 19.3.2026: https://www.svk.se/press-och-nyheter/nyheter/elmarknad-allmant/2026/de-svenska-elpriserna-utjamnas---det-visar-var-kortsiktiga-marknadsanalys-2025/

Claude: pyydetään koko v0.4:n riippumatonta katselmointia yhteistyöprotokollan mukaisesti erilliseen TARKASTUS-CLAUDE-tiedostoon. Tarkista lähdekohtaisesti pitää / ei pidä / tarkistamatta, erityisesti ERAA/CISAF oikeudelliset väitteet, LOLE ja standardi, Ruotsin CONE ja reservisopimus, Norjan voimassa olevat velvoitteet, KMA:n luvut ja ERAA-vertailukelpoisuus, RP_margin sekä Kuopion oletukset. Erota jo tarkistetut alkuperäislähteet aiemmista muistiinpanoista. Tunnista vastanäyttö, kausaalipäättelyn aukot ja olennaiset puuttuvat lähteet. Ei uusia malliajoja, Q-tunnuksia, rinnakkaisia tutkimuksia tai lukittujen asetelmien muutoksia. Katselmointia ei ole vielä tehty eikä Claudea kutsuttu suoraan; tämä on repossa oleva pyyntö. v0.4 säilyttää aiemmat versiot. KMA:n tekstikohdat tarkistettu, kuvioiden kaikkia arvoja ei tarkistettu.

## v0.5 katselmointivaste
Lähde: PR #123, WORKING-PAPER-ERAA-INSTITUTIONAL-ENDURANCE-v0.4-TARKASTUS-CLAUDE.md (luettu PR-diffistä). Korjattu ERAA 2025, täydellinen ennakointi, RP_margin, art.25 ja poistettu epäselvä SE1-hintaprosentti. Lisätty kunnallinen synteesi ja tutkimuskentän lähdepolut. ACER SoS 2026 s.47: Claude tarkisti 4 h akun kertoimet EE 21 %, LT 27 %; vastanäyttö kestojen sivuuttamiselle. ERAA 2025 s.25 EVA:n 1000 EUR/MWh tulokaton soveltaminen tarkistettava ennen kausaalipäätelmää. Svk NRAA taulukko 30: tuontirajoitteet ja ydinvoiman käytettävyys keskeisiä, ei yksin tuulikuivuus; tarkat ehdolliset luvut jätetään seuraavaan lähdevarmennukseen. Norjan oikeudelliset lähteet, Sydkraft, Ei:n ehdotus, aikajanat ja komission oma perustelu avoimia. Katselmointihavainnot attribuoitu Claudelle, ei uutta riippumatonta alkuperäislähdeauditointia. Kansilehti erillisenä paikallisena PDF:nä, ei tässä PR:ssä. Ei lukittujen asetelmien muutoksia.

### 9.3 Synteesi: Sataman teknis-taloudelliset vaihtoehdot institutionaalisessa ympäristössä
Tutkielman kohde ei ole yksittäinen HP2-investointi vaan K-PÄÄTÖKSEN vaihtoehtojen toteuttamisedellytykset. Sataman olemassa olevat tulokset ovat teknis-taloudellinen lähtökohta, WEM ja K-TALVI kuvaavat keston merkitystä, ERAA ja kansallinen sääntely muodostavat institutionaaliset reunaehdot. OGAS3:n kysymys on kustannusten ja riskien kohdentuminen. Ei uutta rinnakkaista mallia.

| Vaihtoehto | Taloudellinen ja institutionaalinen rajapinta | Avoin ratkaiseva ehto |
|---|---|---|
| HP2 jatko | Lämpö-, sähkö- ja reservitulot; talvienergiatuki; ehdollinen HE354-kapasiteettisitoumus | Käyttöikä, netto-MW, CAPEX, päästöt ja tukiehdot |
| CO2-talteenotto ja metanointi | CO2- ja metaanisopimukset, mahdollinen lämpötulo, joustava sähkönosto; EU:n CCU/RFNBO-säännöt | Hiilen alkuperä, sähkön kelpoisuus, ostajat, CAPEX/OPEX; ei pysyvän poistuman hyvitystä oletuksena |
| Satama moottorit ja varasto | Energia- ja reservitulot, mahdollinen kapasiteettisitoumus | Polttoainekesto, hyväksyttävä nettoteho, valmiuskorvaus, tukien kumulaatio |
| Lämpö-SMR | Pitkä lämpösopimus, omistajan rahoitus ja mahdollinen erillinen valtiontukireitti | CAPEX, luvitus, lämpönielu, rahoitusehdot; ei suoraa sähkökapasiteettisitoumusta |
| VolagHy ja Mustakorven lämpö | Lämmön ostosopimus, lämpöpumput, sähkönhankinta ja jousto | Tuntiprofiili, toimitusvarmuus, vastaanottojärjestys, sopimusvastuut |

Vertailu tehdään olemassa olevilla K-PÄÄTÖKSEN kokoonpanoilla ja samoilla lämpöpalvelun ehdoilla. Uusia tuloja ei kirjata laskentaan ennen oikeudellisen kelpoisuuden, sopimusperusteen ja lisäisyyden varmistamista. Investointituki ei ole vuosittainen valmiusmaksu; kapasiteettisitoumuksen arvo ei ole ACERin CONE; CO2:n käyttö ei ole pysyvä poisto. Saman lämmön, polttoaineen, kapasiteetin tai tukihyödyn kaksinkertainen laskenta estettävä. Kustannusvastuut eritellään kaupungille, yhtiölle, uudelle sähkönkäyttäjälle, valtiolle ja sähkönkäyttäjille. Mahdollinen kansallinen hyöty, jota mikään sopimus ei korvaa, jää eksplisiittisesti avoimeksi. Lähdepohja: tämän tutkielman edeltävät osiot ja skenaariolaboratorion README §18 (luettu 15.12.2026). EU:n CCU/RFNBO- ja ydinvoiman rahoitussääntöjen yksityiskohtia ei vielä varmennettu; taulukko on tutkimussynteesi eikä kelpoisuuspäätös. Ei muutoksia lukittuihin asetelmiin.

### Yrityskohtainen institutionaalinen rahavirta: ensimmäinen varmennus 15.12.2026
TEM:n alkuperäiset tiedotteet 9.4. ja 9.9.2026: CO2-talteenoton kilpailuun 8 hakijaa, 101 M€ haettu, 90 M€ käytettävissä, 26,6 M€ myönnetty (29,56 %). VolagHy Kuopio SPV Oy (VolagHy Kuopio CCU Auction) oli hakija, ei kolmen tuensaajan joukossa. Kuopion Energia Oy ei ollut hakijaluettelossa. Muut ilman myönnettyä tukea: FiMeOH, Freija Group, Mäntsälän Biovoima (Säkylän Biovoima), Vantaan Energia. Hankekohtaisia syitä ei tiedotteissa eritellä; ei päätellä hylkäysperustetta tai väärinkäytöstä. Tuensaajat Metsä Fibre Rauma 21 M€/100 kt/v, Nurmon Bioenergia 2,8 M€/17,5 kt/v, Suomen Lantakaasu Kiuruvesi 2,8 M€/17,5 kt/v; vastaavasti 210,160,160 €/(t/v) kertaluonteinen kapasiteettikohtainen avustus, ei tuotantopreemio. Kiuruvesi on Sataman aiemmin tunnistama mahdollinen CO2-lähde, ei vapaa sopimusvirta. Asetus 1174/2025 §12: TEM arvioi kelpoisuuden ja toteutettavuuden; kilpailu ei yksin määrää tulosta. TEM ilmoittaa yleisiksi rajoitteiksi aikataulun, hyötykäytön/varastoinnin varmistumisen ja samoihin kustannuksiin kohdistuvat muut tuet. TEM myös tunnistaa keskeneräisen EU-regulaation ja kannusteiden puutteen hidasteiksi. Kansallinen investointituki, ei suora EU Innovation Fund -päätös.
Valtavahti (toissijainen rekisterikooste, Y-tunnus 2064700-4): JTF 87 108 € myönnetty 7.2.2025, Etelä-Savon ELY, ennallistaminen/jälkikäyttö, EURA 2021/903764/09 02 01 01/2024/ESAELY; Business Finland 45 729 € myönnetty 2017–21; SATU 81 tuotantotukipäätöstä 2011–26, 2 laitosta, ei euromääriä. Alkuperäispäätökset ja maksatukset tarkistamatta; ei summata eikä oleteta kattavaksi. Suoraa EU Innovation Fund -hakemusta ei vahvistettu.
Yhtiön TP-tiedote 6.5.2026: suorat kasvihuonekaasupäästöt 2024 yli 80 kt, 2025 noin 48 kt; tukku-/tasesähkön myynti 210/158 GWh, lämpömyynti 942/866 GWh. Yhtiö selittää polttoainevarastojen kasvua myös leudolla säällä ja edullisella sähköllä. Havainnollistava yhtenäinen EUA-hinta 79,37 €/t (käytetty skenaarioarvona, huutokaupan vuosikeskiarvon alkuperäislähde ei tällä kierroksella tarkistettu): 80 kt × hinta = 6,3496 M€, 48 kt × hinta = 3,80976 M€, erotus 2,53984 M€. Ei toteutunut ETS-kulu: suorat GHG-päästöt eivät välttämättä vastaa todennettuja ETS-päästöjä; ilmaisjako, hankinnat, suojaus ja ajoitus avoimia. Ei netoteta tukia. Seuraava lähdeaukko: EUTL/Union Registry laitoskohtaiset todennetut päästöt ja ilmaisjako, SATU maksatukset, BF/JTF alkuperäispäätökset. Ei uusia malliajoja eikä lukittujen asetelmien muutoksia.
Lähteet:
- https://valtioneuvosto.fi/-/1410877/kahdeksan-yritysta-hakee-investointiavustusta-bioperaisen-hiilidioksidin-talteenottohankkeisiin
- https://valtioneuvosto.fi/-/1410877/teollisuuden-bioperaisen-hiilidioksidin-talteenoton-tukea-kolmelle-hankkeelle-yhteensa-26-6-miljoonaa-euroa
- https://www.finlex.fi/fi/lainsaadanto/2025/1174
- https://valtavahti.fi/organisaatio/kuopion-energia-oy
- https://www.kuopionenergia.fi/ajankohtaista/kuopion-energian-tilinpaatos-2025-paastot-puolittuivat/

### Todennetut ETS-päästöt: toiminnanharjoittajakohtainen aikasarja
Energiavirasto 4.4.2025, yrityskohtaiset päästötiedot 2013–2024, PDF s.1, Kuopion Energia Oy. Alkuperäinen taulukko luettu 15.12.2026.

| Vuosi | t CO2 |
|---|---:|
| 2013 | 357329 |
| 2014 | 275160 |
| 2015 | 264069 |
| 2016 | 252429 |
| 2017 | 202561 |
| 2018 | 248523 |
| 2019 | 208215 |
| 2020 | 174432 |
| 2021 | 189070 |
| 2022 | 187607 |
| 2023 | 140373 |
| 2024 | 85894 |

Summa 2585662 t; muutos 2013–24 -75.96 %. Erillinen toiminnanharjoittajarivi Kuopion Energia (ilman Oy) 2013 6638 t, ei yhdistetty ilman toiminnanharjoittaja- ja laitosrajan varmennusta. Laitoskohtainen PDF ei avautunut. Ilmaisjako, palautukset, 2025 ETS-rivi ja todelliset hankintakulut avoinna. Ei päätellä päästömuutoksen kausaalisuutta. Lähde https://valtioneuvosto.fi/documents/11120570/237497286/Yrityskohtaiset%20p%C3%A4%C3%A4st%C3%B6tiedot%202013-2024.pdf/ab2c48a5-1730-8249-50e5-1a4e08fa39a0?t=1743768318793 . Ei uusia malliajoja.

### Laitoskohtainen täsmäytys 15.12.2026 (Marko + ChatGPT)
Markon toimittamat Energiaviraston alkuperäiset tiedostot: Yrityskohtaiset päästötiedot 2013-2024.xlsx ja Laitoskohtaiset tiedot vuosien 2013-2024 päästöistä.pdf, s.2–3. Luettu ohjelmallisesti. Kymmenen Kuopion Energia Oy:n laitosriviä. 

| Vuosi | Haapaniemi t CO2 | 9 lämpökeskusta t CO2 | Yhteensä |
|---|---:|---:|---:|
| 2013 | 357329 | 6638 | 363967 |
| 2014 | 270835 | 4325 | 275160 |
| 2015 | 260490 | 3579 | 264069 |
| 2016 | 249143 | 3286 | 252429 |
| 2017 | 199011 | 3550 | 202561 |
| 2018 | 247919 | 604 | 248523 |
| 2019 | 203178 | 5037 | 208215 |
| 2020 | 174177 | 255 | 174432 |
| 2021 | 187449 | 1621 | 189070 |
| 2022 | 187162 | 445 | 187607 |
| 2023 | 140004 | 369 | 140373 |
| 2024 | 81189 | 4705 | 85894 |

Haapaniemi yhteensä 2557886 t, kaikki 2592300 t. Yrityskohtainen Oy-rivi 2585662 t; ero 6638 t vuonna 2013 vastaa täsmälleen erillistä Kuopion Energia -riviä ja yhdeksän lämpökeskuksen summaa. Vuosina 2014–24 täsmää. Kyse tilastollisesta täsmäytyksestä, ei oikeudellisen toiminnanharjoittajavaihdoksen varmennuksesta. Aiempi Oy-aikasarja säilytetään alkuperäisenä. Haapaniemi 2023–24 140004→81189 t, lämpökeskukset 369→4705 t; syy avoin. Ei oleteta polttoainejakaumaa tai kausaalisuutta. Kansallinen tiedote 4.4.2025: turve −33 %, kivihiili −47 %, maakaasu +6 % energiamäärinä 2024 vs 2023, kestävä uusiutuva ennallaan; ei Kuopion laitoskohtaisia kulutuksia. Ilmaisjako ja todelliset ETS-kulut edelleen avoimia. Ei mallimuutoksia.

### ETS-aineistolähde: EUETS.INFO (15.12.2026)
Markon löytämä https://github.com/jabrell/euetsinfo ; dokumentaatio https://jabrell.github.io/euetsinfo/ tarkistettu. Kiinnitetty versio 4, 6.11.2026, https://doi.org/10.5281/zenodo.24013118. Versio korjaa vanhentuneisiin EUTL-latausosoitteisiin liittyvän ongelman. Installations ja Compliance yhdistetään laitosavaimella dokumentaation mukaan; ENTSO-E-linkitys erikseen varmennettava. EEX-hintadata ei sisälly ladattavaan pakettiin lisenssisyistä. Bruegel https://ets.bruegel.org/ vaihtoehtoinen käyttöliittymä. Aineistoa ei vielä ladattu eikä Haapaniemen ilmaisjakoa varmennettu. Ensimmäinen testi: täsmäytä 2013–2024 päästöt Energiaviraston laitosriveihin ennen ilmaisjaon analyysiä. Ei uusia malliajoja.

### Haapaniemi: ETS-ilmaisjako ja velvoite 2005–2025
Marko + ChatGPT, 15.12.2026. Käyttäjän toimittama eutl_data_package_2026-07-21.zip, installations.csv ja compliance.csv, snapshot 21.7.2026 (ei aiemmin suunniteltu marraskuun v4). FI_147, FI-62331104-1. Kaikki 2013–2024 päästöt täsmäävät Energiaviraston PDF:n s.2 riviin. Palautukset vastaavat päästöjä 2005–2024; 2025 palautus puuttuu snapshotista, ei osoitus laiminlyönnistä.

| Vuosi | Todennettu | Ilmaisjako | Erotus |
|---|---:|---:|---:|
| 2005 | 532547 | 639431 | -106884 |
| 2006 | 618926 | 639432 | -20506 |
| 2007 | 576927 | 639432 | -62505 |
| 2008 | 555541 | 507977 | 47564 |
| 2009 | 572129 | 507977 | 64152 |
| 2010 | 593683 | 507977 | 85706 |
| 2011 | 494003 | 507977 | -13974 |
| 2012 | 437249 | 609687 | -172438 |
| 2013 | 357329 | 198549 | 158780 |
| 2014 | 270835 | 165953 | 104882 |
| 2015 | 260490 | 136627 | 123863 |
| 2016 | 249143 | 119012 | 130131 |
| 2017 | 199011 | 102586 | 96425 |
| 2018 | 247919 | 86691 | 161228 |
| 2019 | 203178 | 71311 | 131867 |
| 2020 | 174177 | 56482 | 117695 |
| 2021 | 187449 | 42272 | 145177 |
| 2022 | 187162 | 41186 | 145976 |
| 2023 | 140004 | 40100 | 99904 |
| 2024 | 81189 | 39014 | 42175 |
| 2025 | 47963 | 37928 | 10035 |

2013–2024 päästöt 2 557 886, ilmaisjako 1 099 783, erotus 1 458 103. Ei ostomäärä eikä kassakulu; pankitetut oikeudet, siirrot ja hinnat avoinna. 2012–2013 ilmaisjako −67,4 %. 2013–2025 ilmaisjako −80,9 %, päästöt −86,6 %. Vaiheen III sääntömuutoksen täsmällinen laitoskohtainen peruste vielä tarkistettava. Ei kausaalipäätelmää. Ei mallimuutoksia.

### ETS III: oikeudellinen delta 2013
Marko + ChatGPT, 15.12.2026. Alkuperäinen päästökauppalaki 311/2011 §§19–20: sähköntuotannon ilmaisjako pääsääntöisesti poistui (prosessikaasupoikkeus), muiden toimintojen benchmark-pohjainen osuus 80 % 2013 →30 % 2020, hiilivuototoimialat 100 %, tehokkaan yhteistuotannon lineaarinen vähennys 1,74 %. Direktiivi 2003/87/EY art 10a(3–4), komission päätös 2011/278/EU art 10: lämmön ilmaisjako mahdollinen, ei erillistä pitkäkestoisen sähkövalmiuden palkkiota. Lähteet https://www.finlex.fi/en/legislation/collection/2011/311 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02003L0087-20151029 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32011D0278 . Haapaniemi 2012→2013 ilmaisjako −411138, päästöt −79920, nettovelvoite kasvoi 331218 oikeutta. Ei kausaalista attribuutiota koko muutokselle ilman laitoskohtaista jakopäätöstä. Ilmaisjako ei poista päästöoikeuden vaihtoehtoiskustannusta; nettovelvoite ei ole kassakulu. Hintasarja, HE:n valmistelu ja laitoskohtaiset jakoperusteet edelleen avoimia. Ei mallimuutoksia.

### Pohjoismainen institutionaalinen vertailu: ETS, korjauskyky ja tuontioletus (15.12.2026)
Marko + ChatGPT. Täydentää §7.1–7.3, ei uutta tutkimushaaraa. HE315/2010 §4: Suomi käytti direktiivin art24 opt-in mahdollisuutta pieniin samaan kaukolämpöverkkoon liitettyihin laitoksiin jo 2005 alkaen; ei uusi 2013 valinta. §19: tiukat ilmaisjakoperusteet, käytännössä kaikki toimialat joutuvat ostamaan oikeuksia. HE140/2013 s.15: valtio tunnisti ETS:n sähkön hintaa nostavan vaikutuksen, päästöttömän olemassa olevan tuotannon hyödyn ja CHP:n lämmön kustannusten kompensoivan vaikutuksen. Ei näyttöä, että 144–168h kapasiteettiriski olisi tuolloin arvioitu; koko vaikutusarvio ja valiokuntakäsittely vielä lukematta.
Ruotsi: jätteenpolttovero 1.4.2020, Skatteverket arvio 1.10.2021: heikko ohjausvaikutus ja muuttuneet investointisuunnitelmat, poisto 1.1.2023. Riksrevisionen raportti hallituksen kirjelmässä 2023/24:58 §4.4.2 tunnistaa ennakkoarvioinnin ja CHP:n talvisen merkityksen. t2 toteutunut, fyysinen investointivaikutus t3 avoin. Ei ETS-veron poisto. SvK strateginen reservi: lokakuun 2025 kilpailu epäonnistui, 8.1.2026 sopimukset 350 MW (Karlshamn 330, Aros G4 20), 15.1.–15.3.2026, 800 MW enimmäisvolyymi ja 96 MSEK enimmäiskustannus; uusi alenevan rajahyödyn kustannustehokkuusmenetelmä. 350/800=43,75 %, ei osoitus 450 MW toteutuneesta vajauksesta. SvK reservisivu ilmoittaa 330 MW tulevalle talvelle ja Ei 15.10.2026 ehdotuksen normista 1→3 h/a; ei vahvistettua hallituksen päätöstä. Polttoainekesto ja toteutuneet aktivoinnit avoimia.
Norja: Prop.33 L 2023–24 luvut 2–3, noin 87 TWh vesivarastokapasiteetti (ei tämänhetkinen täyttö), 2022 raportointi, 27.1.2023 hallituksen ehdotus, 1.7.2024 lakimuutokset, NVE tavoite 1.10.2024 varautumisstrategioille. Strategiavelvoite säännöstelyluvan haltijoille, ei kaikille jokivoimaloille. Hallituksen ehdotus puuttumisesta varastojen käyttöön ja rajasiirtoihin todellisen energiapulan uhatessa; tarkka voimassa oleva pykälä ja ETA-oikeudelliset rajat tarkistamatta. Ei oleteta vientirajoituksen toteutuneen. NVE 18.6.2025: järjestelmäpalvelut 2024 3,96 mrd NOK, mFRR 2,57 mrd NOK (+148 %), Statnett yhdistää hankintatarpeen vaihtelevaan tuotantoon ja rajasiirtoihin. Ei varastolain vaikutusarvio. Johtopäätös: tuontikapasiteetti ei ole sama kuin pitkäkestoisen energian saatavuus; naapurien omat varautumispäätökset ovat skenaariotekijä. Ei näyttöä lainvastaisesta riskinsiirrosta eikä maiden paremmuusjärjestystä. Suomen, Ruotsin ja Norjan ETS-kansallisten erojen täysi vertailu ja historiallinen EUA-hintasarja edelleen avoimia. Ei lukittuja mallimuutoksia.
Lähteet:
- https://www.finlex.fi/fi/hallituksen-esitykset/2010/315
- https://www.finlex.fi/api/media/government-proposal/101743/mainPdf/main.pdf?timestamp=2013-09-26T00%3A00%3A00.000Z#page=15
- https://www.riksdagen.se/sv/dokument-och-lagar/dokument/regeringens-skrivelse/riksrevisionens-rapport-om-statens-atgarder-for_hb0358/html/
- https://www.svk.se/press-och-nyheter/nyheter/allmanna-nyheter/2026/venska-kraftnat-tecknar-avtal-om-en-strategisk-reserv/
- https://www.svk.se/aktorsportalen/bidra-med-reserver/om-olika-reserver/strategisk-reserv/
- https://www.regjeringen.no/no/dokumenter/prop.-33-l-20232024/id3017290/?ch=2
- https://www.regjeringen.no/no/dokumenter/prop.-33-l-20232024/id3017290/?ch=3
- https://www.regjeringen.no/no/aktuelt/bedre-styring-av-forsyningssikkerheten/id2960788/
- https://www.nve.no/nytt-fra-nve/nyheter-energi/styringsmekanisme-for-aa-sikre-forsyningssikkerheten-trer-i-kraft-1-juli/
- https://www.nve.no/reguleringsmyndigheten/nytt-fra-rme/nyheter-reguleringsmyndigheten-for-energi/ny-rapport-om-driften-av-kraftsystemet

### ETS:n historiallinen markkina-arvostus 2013–2025
Marko + ChatGPT. Energiaviraston 15.12.2026 ruotsinkielisen tiedotteen Suomen huutokauppojen vuosikeskihinnat: https://www.epressi.com/tiedotteet/energia/auktionsintakterna-fran-den-allmanna-utslappshandeln-uppgick-till-3287-miljoner-euro-ar-2026.html . Yhdistetty aiemmin tallennettuun FI_147 aikasarjaan. Nimelliseurot, ei diskonttausta, ei toteutuneita ostoja, ei pankitusta. 2005–2012 jätetty pois yhtenäisen hintasarjan puuttuessa.

| Vuosi | EUR/t | Päästövelvoite EUR | Ilmaisjako EUR | Netto EUR |
|---|---:|---:|---:|---:|
| 2013 | 4.30 | 1536514.70 | 853760.70 | 682754.00 |
| 2014 | 5.91 | 1600634.85 | 980782.23 | 619852.62 |
| 2015 | 7.61 | 1982328.90 | 1039731.47 | 942597.43 |
| 2016 | 5.25 | 1308000.75 | 624813.00 | 683187.75 |
| 2017 | 5.77 | 1148293.47 | 591921.22 | 556372.25 |
| 2018 | 15.68 | 3887369.92 | 1359314.88 | 2528055.04 |
| 2019 | 24.73 | 5024591.94 | 1763521.03 | 3261070.91 |
| 2020 | 24.33 | 4237726.41 | 1374207.06 | 2863519.35 |
| 2021 | 54.18 | 10155986.82 | 2290296.96 | 7865689.86 |
| 2022 | 80.10 | 14991676.20 | 3298998.60 | 11692677.60 |
| 2023 | 83.60 | 11704334.40 | 3352360.00 | 8351974.40 |
| 2024 | 64.66 | 5249680.74 | 2522645.24 | 2727035.50 |
| 2025 | 73.36 | 3518565.68 | 2782398.08 | 736167.60 |

Summat EUR: 66345704.78 / 22834750.47 / 43510954.31. Komission EU-laajuinen 2025 keskihinta 73,43 eroaa Suomen 73,36:sta; ei sekoiteta sarjoja. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52026DC0596 . Nettomarkkina-arvo ei ole marginaalinen tuotantokustannus eikä kassakulu; ei netoteta tukia ennen maksatusten varmistusta. Ei mallimuutoksia.

### ETS-tulojen käyttö ja budjettivastaavuus (15.12.2026)
Marko + ChatGPT. Päästökauppalaki 1270/2023 §§44–45 ja liite IV: Energiavirasto tulouttaa valtiolle, tulot tai vastaava summa hyväksyttyihin toimiin, vuosiraportointi komissiolle; myös hyväksyttävät verotus- ja tukipolitiikat. Ei korvamerkintää eikä automaattista palautusta maksajalle. https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/1270 . Komission Finland 2025 factsheet s.9, taulukko 5: 2013–2024 yli 2,88 mrd EUR, keskimäärin 94 % raportoitu ilmasto- ja energiatoimiin; 2024 417,9 M€, 100 % raportoitu käytetyksi, kolme suurinta kohdetta uusiutuvan tuotantotuki 123,6, energiatuki 87,4, joukkoliikenne 86,4 M€, yhteensä 297,4 M€ eli 71,2 % vertailutuloista. Raportoitu vastaavuus ei osoita lisäisyyttä eikä yksittäisen euron jäljitettävyyttä. https://climate.ec.europa.eu/document/download/fff9a456-7d80-4d5b-9ee7-1aaccc428b68_en?filename=fi_2025_factsheet_en.pdf#page=9 . Komission käyttösivu https://climate.ec.europa.eu/areas-action/carbon-markets/eu-emissions-trading-system-eu-ets/what-are-ets-revenues-used_en . Energiavirasto 15.12.2026 vuositaulukko 2013–2026 summa 3741.5 M€ (korjaa aiemman noin 3,34 mrd arvion); 2024 418,2, 2025 409,8, 2026 328,7 M€. https://www.epressi.com/tiedotteet/energia/yleisen-paastokaupan-huutokauppatulot-3287-miljoonaa-euroa-vuonna-2026.html . Valtion budjettimomentti 12.32.21 tarkistettava tunniste, 2024 tilinpäätös 408591999, 2025 409595292 EUR; 2026 alkuperäinen esitys 503 M€, hyväksytty 428, II lisätalousarvio -153 →275 M€, ei lopullinen tilinpäätös. Huutokauppatilaston ja tilinpäätöksen eron syy avoin. https://budjetti.vm.fi/sisalto.jsp?lang=fi&maindoc=%2F2026%2Faky%2Faky.xml&opennode=0%3A1%3A11%3A21%3A91%3A189%3A&year=2026 . Komission SWD(2026)329 taulukot 7–8: 2025 FI409,8 SE183,1 NO199,0 M€, ei menojen vertailu. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52026SC0329 . Pitkäkestoisen säävarman kapasiteetin menot eivät erotu kolmesta suurimmasta 2024 käyttökohteesta, ei näyttöä nollasta. Tarvitaan EEA:n Suomen yksityiskohtaiset vuosiraportit ja toteutuneet hankemaksatukset sekä MW/MWh/kesto ennen vaikuttavuuspäätelmää. Ei mallimuutoksia.

### ETS-tulojen käyttötarkoitukset 2025: välillisten kustannusten kompensointi
Marko + ChatGPT, 15.12.2026. Komission SWD(2026)331, painettu s.49, https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A52026SC0331#page=50 : FI 409,8 M€ tuloista 149,9 M€ (36,58 %) välillisten hiilikustannusten kompensointiin; art10(3) jäljelle 259,9 M€, 100 % raportoitu käytetyksi. Ei korvamerkintää. Suurimmat muut kohteet uusiutuvan sähkön tuotantotuki lain 1396/2010 mukaan 212,0 M€ (tuuli, biokaasu, metsähake, puupolttoaine), vesistöjen ja merialueiden hoito 17,0 M€, luonnonsuojelu 15,6 M€. Erotus 15,3 M€ on laskennallinen, ei varmennettu muu menoluokka. Ei päätelmää MW/MWh-kestosta tai yksittäisen tuensaajan maksatuksesta. EEA yksityiskohtainen 2020–2024 Excel julkaistu 22.1.2026: https://www.eea.europa.eu/en/datahub/datahubitem-view/d702153d-e2d0-4a0b-a2e1-06ed3a43d07c ; Reportnet https://reportnet.europa.eu/public/dataflow/1226 (raportointivuosi 2024, ei automaattisesti tulovuosi). Exceliä ei vielä ladattu. Seuraava tarkistus: kompensaation saajat, tukikelpoisuus ja ehdot sekä tuotantotuen teknologiakohtainen erittely SATUsta. Tutkimuskysymys: kustannuskompensaation ja säävarman kapasiteetin ylläpitokannusteen suhde, ei oletusta lainvastaisesta tuesta. Ei mallimuutoksia.

### Suomen alkuperäinen ETS-tulonkäyttöraportti: 2023
Marko + ChatGPT, 15.12.2026. Käyttäjän toimittama FI-Reporting data.zip, sisältää FI-Reporting data.xlsx (8164 tavua), luettu pandas/openpyxl:llä, 7 välilehteä. Table1: tulot 581571 kEUR, raportoidut maksatukset 592175 kEUR. Table1_FinancialApproach: Equivalent financial value via the general budget; Finland does not ring fence revenues for specific uses, including the auctioning revenues accruing from the operation of the EU ETS in Finland. Table2: 2023, 592175 kEUR, TotalPercentage 100. Table3: kaikki maksatukset 2023.

| Menoluokka | kEUR | Direktiivin kohta |
|---|---:|---|
| Energy Aid | 66340 | 10(3)(b) |
| Aid for production of renewable energy | 75332 | 10(3)(b) |
| Development of Public Transport | 193333 | 10(3)(f) |
| Aid for recharging infrastructure for vehicles | 24200 | 10(3)(f) |
| Aid for pedestrian and cycling infrastructure and municipal public traffic | 16564 | 10(3)(f) |
| Energy Aid for Energy Efficiency in Buildings | 98700 | 10(3)(h) |
| Compensation of indirect carbon costs | 117706 | 10a(6), kommenttikenttä |
| Yhteensä | 592175 | |

Liikenne 234097 kEUR, energiahuolto 141672 kEUR, rakennusten energiatehokkuus 98700 kEUR, välillinen kompensointi 117706 kEUR. Menot ylittävät tulot 10604 kEUR; ei osoitus korvamerkinnästä tai lisäisyydestä. Kompensointi sisältyy tässä raportin kokonaismäärään, joten 2025 nettotulojen raportointitapaa ei sovelleta takautuvasti. Ilman kompensaatiota muut menot 474469 kEUR. Table4 kolmansien maiden tuki ilmoitettu nollaksi. Table3_TotalAmount tyhjä. ARA raportoi latausinfran ja rakennusten energiatehokkuuden maksatukset, muut valtion tilinpäätösehdotuksen perusteella. Ei yrityskohtaisia saajia, MW/MWh, kestoa tai tukiehtoja. Raportin alkuperäistä verkko-osoitetta ei varmennettu, tiedosto ei julkaistu repossa. Ei mallimuutoksia.


### Sähköistämistuki: budjettitäsmäytys ja ehdollisuus (15.12.2026)
Marko + ChatGPT. Valtiokonttorin tilinpäätösehdotus 2023, PDF s.41, momentti 32.20.43: 117705732,21 EUR, määräraha 120 M€. Vuoden 2025 talousarviossa 2023 tilinpäätös 117705732 EUR. Käyttäjän EU-raportin 117706 kEUR ero 267,79 EUR selittyy tuhannen euron pyöristyksellä. Vuoden 2022 toteuma 63271972,35 EUR. Lähteet tarkistettu verkkohakutulosten tekstistä 15.12.2026: https://cdn.valtiokonttori.fi/wordpress/2024/03/VK_ehdotus_valtion_tilinpaatokseksi_vuodelta_2023_150523-002.pdf#page=41 ; https://budjetti.vm.fi/indox/sisalto.jsp?id=%2F2025%2Faky%2FYksityiskohtaisetPerustelut%2F32%2F20%2F43%2F43.html&lang=fi&maindoc=%2F2025%2Faky%2Faky.xml&year=2025 .
Laki 493/2022 §§4,6–10,13–14: tarkasteluvuodet 2021–25, maksatus 2022–26, enintään 25 % tukikelpoisista kustannuksista ja 150 M€/v, päästökerroin 0,58 t/MWh. Termiinihinta määräytyy tarkasteluvuotta edeltävältä vuodelta, ei saman vuoden huutokauppahinnasta. Energiakatselmus tai vapautus sekä vähintään 30 % hiiletöntä sähköä tai merkittävästi vertailuarvon alittavat päästöt. Vähintään puolet myönnetystä tuesta hyväksyttyihin kehittämistoimiin Suomessa vuoden 2028 loppuun mennessä; ei päällekkäistä valtiontukea samoihin kustannuksiin. https://www.finlex.fi/fi/lainsaadanto/2022/493 .
Asetus 658/2022 §§9–17: päätös yksilöi laitoksen, toimijan ja tuen; suunnitelma kuvaa päästövaikutukset, kustannukset ja toteutuksen. Hyväksyttäviin kustannuksiin voivat kuulua myös uusiutuvan energian ja alkuperätakuiden hankinta sekä T&K, ei pelkästään fyysinen kapasiteetti. Projektikirjanpito ja loppuselvitys 30.6.2029. https://www.finlex.fi/fi/lainsaadanto/2022/658 .
Tulkinta: 2023 maksatusten puolikas 58,852866 M€ havainnollistaa kehittämisvelvoitteen mittakaavaa, ei todistettua toteutunutta investointia. Tarkastetuissa ehdoissa ei tunnistettu nimenomaista 144/168 h säävarman kapasiteetin velvoitetta. Hiilineutraaliuden ja pitkäkestoisen riittävyyden tavoitteet eivät ole identtisiä, mutta voivat toteutua samassa hankkeessa. Ei näyttöä tuen väärinkäytöstä eikä siitä, että tuki olisi aiheuttanut CHP:n poistumista. Yrityskohtaiset päätökset, hyväksytyt käyttösuunnitelmat ja toteutumat vielä puuttuvat; ei päätelmää saajista. Ei mallimuutoksia.


### Sähköistämistuen kohdentuminen ja hankintatavan neutraalius (15.12.2026)
Marko + ChatGPT. HE 36/2022, https://www.finlex.fi/fi/hallituksen-esitykset/2022/36 , verkkohakutuloksesta tarkistettu: sähkön hankintatapa ei vaikuta tukikelpoisuuteen; sähköntuotanto ei kuulu tukikelpoisiin toimialoihin. Uudet suuntaviivat eivät edellytä osoittamaan sähkön hinnan tosiasiallista CO2-lisäkustannusta samalla tavoin kuin 2012–2020 suuntaviivat. Tämä on hallituksen esityksen perustelu, ei yksin voimassa olevan lain tulkinta. Tavoitteena hiilivuodon ehkäisy, kilpailukyky ja hiilineutraalius.
Y-lehden Energiaviraston tietoihin perustuva julkaisu https://y-lehti.fi/energiaintensiivisen-teollisuuden-sahkoistamistukea-maksettiin-1499-miljoonaa-euroa-vuonna-2025/ : maksatusvuosi / yrityksiä / laitoksia / termiini EUR / intensiteetti % / M€: 2022 27/50/24,83/25/63,3; 2023 27/49/53,65/25/117,7; 2024 31/55/81,21/21/143,2; 2025 33/57/85,28/21/149,9. Pyöristetty summa 474,1 M€. 2025 metsä 82,1 M€ (33 laitosta), metalli 44,0 (9), kemia 23,7 (14), lasikuitu 0,1 (1). UPM 29,4 M€ (6 laitosta). Enemmistö käyttösuunnitelmista hyväksyttiin 2024. Alkuperäinen yrityskohtainen päätöslista ja suunnitelmat vielä hankkimatta; luvut sekundäärilähteestä.
Yritystukien tutkimusjaoston raportti TEM 2023:29 s.44 https://julkaisut.valtioneuvosto.fi/server/api/core/bitstreams/81afd193-1f8f-450e-bc98-abac1b1a9ce9/content#page=45 : vanha epäsuorien kustannusten kompensaatio 106 M€ vuonna 2021; teollisuuden sähkövero 0,69 -> 0,05 snt/kWh vuoden 2021 alusta samalla kun energiaintensiivisten yritysten veronpalautustuki poistui asteittain 2021–24. Ei summata tukia ilman yhteistä vertailuperustaa. Tutkimushypoteesi: tuotannon ja kulutuksen institutionaaliset kannustimet voivat erota pitkäkestoisen riittävyyden kannalta. Vastanäyttö: muut tuotantotuet, teollisuuden oma säävarma tuotanto ja jousto, hiilivuodon estämisen yhteiskunnallinen hyöty. Ei näyttöä väärinkäytöksistä tai syy-yhteydestä CHP-poistumaan. Ei mallimuutoksia.

### Alkuperäislähdetäsmäytys: TA2026 momentti 32.20.43
Käyttäjän 15.12.2026 toimittama VM:n talousarviosivun teksti: HE 99/2025 vp (22.9.2025), EK 40/2025 vp (19.12.2025). Vuoden 2024 tilinpäätös 143202896 EUR; 2025 talousarvio 150000000 EUR; 2026 hyväksytty talousarvio 150000000 EUR. Maksatuspäätösperusteinen arviomääräraha, laki 493/2022, tarkasteluvuodet 2021–25 ja maksatusvuodet 2022–26. Vuoden 2026 laskennassa sovellettavan päästöoikeushinnan arvio 67 EUR, ei toteutunut huutokauppahinta. Selvitysosan tavoitteet hiilivuodon ehkäisy, kustannuskilpailukyky ja hiilineutraali tuotanto; vähintään 50 % kehittämistoimiin. Pitkäkestoista toimitusvarmuutta ei mainita tämän momentin tavoitteena. Ei päätelmää muiden instrumenttien tavoitteista tai toteutuneesta vuoden 2026 maksatuksesta. Lähde käyttäjän kopioima alkuperäisasiakirjan teksti; tarkkaa URL-osoitetta ei toimitettu eikä verkkoversiota tässä vaiheessa itsenäisesti avattu. Ei mallimuutoksia.

### Tuleva institutionaalinen delta 2027–2035 (15.12.2026)
Marko + ChatGPT. VM TAE2027 momentti 32.20.43: momentti ehdotetaan poistettavaksi, 2025 tilinpäätös 149880353 EUR, TA2026 150 M€. https://budjetti.vm.fi/indox/sisalto.jsp?id=%2F2027%2Ftae%2FhallituksenEsitys%2FYksityiskohtaisetPerustelut%2F32%2F20%2F43poistettava%2F43poistettava.html&lang=fi&maindoc=%2F2027%2Ftae%2FhallituksenEsitys%2FhallituksenEsitys.xml&year=2027 . Ei näyttöä siitä, ettei korvaavaa teollisuustukea valmisteltaisi. Laki 493/2022 §14 kehittämisvelvoitteen määräaika 31.12.2028. TEM072:00/2026 https://valtioneuvosto.fi/hanke?tunnus=TEM072%3A00%2F2026 kilpailutettu GBER-investointituki, asetuksen tavoite alkuvuosi 2027. TEM039:00/2026 https://valtioneuvosto.fi/hanke?tunnus=TEM039%3A00%2F2026 ensimmäinen vaihe 2027–28, pitkäaikaisen rahoituksen HE syksy 2027, ei annettu syysistuntokaudella 2026. TEM 2026:33 Kilpailukykyinen Suomi muuttuvassa maailmassa, painettu s.36 https://julkaisut.valtioneuvosto.fi/server/api/core/bitstreams/0262581c-828c-4e1d-b7fe-751a26cecd68/content#page=37 : virkapuheenvuoro ehdottaa suurten sähkönkäyttäjien kulutusjousto- tai varavoimavelvoitteiden selvittämistä, vesivoiman säätökyvyn säilyttämistä, talvienergiatuen toimeenpanoa ja tarvittaessa laajentamista sekä LNG-tuontikapasiteetin jatkoa 2032 jälkeen. Ei hyväksyttyä velvoitetta. Energiateollisuuden TAE2027-lausunto https://energia.fi/lausunnot/lausunto-hallituksen-esitys-eduskunnalle-valtion-talousarvioksi-vuodelle-2027/ kuvaa 8 M€ investointitukea, mahdollisia bio-CHP:n eliniän jatkoja ja käyttäjiltä kerättävää rahoitusta; lausunto ei osoita lopullisia tukiehtoja. Lähteet tarkistettu verkkohakutuloksista tässä vaiheessa. Tutkimuksen seuraava kysymys: velvoitteiden kesto, aktivointi, polttoaine, lisäisyys, sanktiot, maksaja ja investointien ajoitus. Ei uutta malliajoa tai lukittujen asetelmien muutosta.

### CISAF ja Suomen tuleva kannustinrakenne — lähdehavainto 15.12.2026
Komission CISAF 25.6.2025–31.12.2030, C/2025/3602, https://eur-lex.europa.eu/eli/C/2025/3602/oj/eng : 4.3 fossiiliton jousto, 4.4 kapasiteettimekanismit (kohta 111, liite I, hyväksyntä enintään 10 vuotta), 4.5 väliaikainen teollisuuden hintatuki (kohdat 116–120, enintään 50 % kulutuksesta, 50 % vuotuisen aluehinnan alennus, alaraja 50 EUR/MWh). Komission yhteenveto https://competition-policy.ec.europa.eu/document/download/93776e25-7c9c-4e19-aa9e-76ca80cbf5e4_en?filename=CISAF_overview_of_support_measures.pdf#page=9 : enintään 3 vuotta, 50 % tuesta uudelleeninvestoitava dekarbonisaatioon. Väliaikainen poikkeus C/2026/2593 voimassa 31.12.2026 asti, tarkat ehdot tarkistamatta. Saksan hyväksytty järjestelmä SA.120495, C(2026)2584, 16.4.2026 https://ec.europa.eu/competition/state_aid/cases1/202618/SA_120495_40.pdf . Suomen vastaavaa 4.5 päätöstä ei tässä haussa tunnistettu, ei näyttöä sen puuttumisesta. HE249/2026 https://www.eduskunta.fi/fi/asiat-ja-aanestykset/valtiopaivaasiat/asiakirjat/edktunnus/EDK-2026-AK-56543 ja VM 15.10.2026 https://valtioneuvosto.fi/-/10623/puhtaan-siirtyman-investointien-verotukea-jatketaan : CISAF-pohjaisen investointiverotuen jatko, hakuaika ehdotettu 2027 loppuun, tavoitteena sähköä hyödyntävät suuret teolliset investoinnit. VaVM39/2026 https://www.eduskunta.fi/fi/asiat-ja-aanestykset/valtiopaivaasiat/asiakirjat/edktunnus/EDK-2026-AK-75479 : tunnistaa investointien, nykyisen teollisuuden ja kuluttajien kohtuuhintaisen sähkön tarpeen, 16 M EUR investointituki momentti 32.40.41 ja kapasiteettimekanismin jatkovalmistelu. Vastanäyttö yksipuoliselle investointien edistämishypoteesille. TEM072 ja TEM039 hankesivut vahvistavat asetuksen tavoite alkuvuosi 2027 ja pysyvän rahoituksen HE syksy 2027. Valtioneuvoston päätös TEM/2026/213 10.12.2026 https://valtioneuvosto.fi/paatokset/paatos?decisionId=7592 : neljä verkkoliityntöjen etusijaryhmää, ehdotettu voimaantulo 1.3.2027, ei muutosta verkonhaltijoiden liittämis- ja kehittämisvelvollisuuteen. Lähteet: verkkohakutulosten alkuperäislähdeotteet, ei kaikkien asiakirjojen täydellistä lukua. Seuraava tarkistus: Suomen 4.5 mahdollinen ilmoitus, HE249 lopullinen tila, CISAF liite I ja fossiilisen kapasiteetin ehdot, LNG:n rahoitus. Ei uusia malliajoja eikä lukittujen asetelmien muutoksia.

### Ruotsi: Clauden ristiinkatselmointi ja alkuperäislähdetarkistus 15.12.2026
Clauden käyttäjän välittämä katselmointi kyseenalaisti talven 2026–27 330 MW:n tiedon. Svk:n 21.10.2026 tiedote kuitenkin vahvistaa sen erilliseksi hankinnaksi (Karlshamn Block 2): https://www.svk.se/press-och-nyheter/nyheter/allmanna-nyheter/2026/strategisk-reserv-som-forsakring-for-trygg-elforsorjning-i-vinter/ . Talvi 2025–26: 350 MW (Karlshamn 330 + Aros G4 20), sopimuskausi 15.1.–15.3.2026, https://www.svk.se/press-och-nyheter/nyheter/allmanna-nyheter/2026/venska-kraftnat-tecknar-avtal-om-en-strategisk-reserv/ . Svk Planering för ett leveranssäkert elsystem s.13–14 https://www.svk.se/49c81e/siteassets/om-oss/rapporter/2026/uppdrag-3.1-planering-for-ett-leveranssakert-elsystem.pdf#page=13 : ERAA2025 750–1100 MW tarve 1h normiin; nykyisillä taloudellisilla ehdoilla noin 350 MW hankittavissa, mikä alentaisi LOLE:n noin 6:sta 3 tuntiin. Svk arvioi 3h normin JA korkeamman CONE:n mahdollistavan riittävän hankinnan uuteen normiin nähden; vaikutuksia ei pidä samastaa. Ei R2026:10 https://ei.se/om-oss/nyheter/2026/2026-10-15-ei-foreslar-ny-tillforlitlighetsnorm : ehdotus 1→3h, laskentatulos yli 4h, epävarmuuden vuoksi 3h; normittava teknologia vaihtuu kulutusjoustosta kaasuturbiiniin. CONE kasvanut suhteessa VOLL:iin. Valtioneuvoston lopullista normipäätöstä ei tässä tarkistuksessa varmennettu. Hypoteesi: normin muutos voi pienentää vaadittavaa fyysistä kapasiteettia, mutta ei itsessään paranna fyysistä riittävyyttä. Korkeampi CONE voi samalla mahdollistaa aiemmin liian kalliiden resurssien hankinnan. Ei näyttöä tarkoituksellisesta mittarimanipulaatiosta. Svk:n driftråd pöytäkirja s.5 https://www.svk.se/4abd05/siteassets/om-oss/organisation/vara-rad/driftradet/2026/drad_1_26_mp.pdf#page=5 vahvistaa ettei 2025–26 reserviä käytetty. Tarkistus perustuu viranomaisten verkkohakutuloksissa näkyviin alkuperäisteksteihin. Ei mallimuutoksia.

### Kestovaatimusten ristiinkatselmointi — 15.12.2026
Käyttäjän välittämä Claude-katselmointi: 2026–27 Karlshamn 330 MW todennäköinen, mutta Claude ei avannut Svk:n tiedotetta; LOLE 6→3 ja Ei:n 15.10.2026 normiraportti jäivät riippumattomasti tarkistamatta. Uusi tutkimusvihje: Ruotsin strategisen reservin asetusluonnoksen 12 h kestovaatimus (korjattu myöhemmässä lähdetarkistuksessa), Ei:n väitetty vastustus 10 h resurssien poissulkemisen vuoksi; perusteluissa väitetysti 7 h yhtäjaksoinen ja 15 h vuorokautinen vajetilanne. Tässä tehty verkkohaku ei löytänyt kyseistä lausuntoa; päivämäärä, diaari, sanamuoto ja lopullinen säädös avoimia. Ei varmennettu havainto. Vertailuehdokkaat: Suomen työryhmän 18 h + 4×15 h (komission kannan vaikutus tarkistettava), Ruotsin strategisen reservin 2 h vähimmäiskesto (muut ehdot tarkistettava), Ruotsin luonnos 12 h (tarkistamatta), ACI 144 h stressiskenaario (ei lakisääteinen vaatimus). Suomen 18 h on pidempi kuin Ruotsin 12 h. Toistuvat jaksot eivät tarkoita yhtäjaksoista toimitusta. Tutkimushypoteesi: osallistumiskynnyksen madaltaminen voi parantaa kilpailua mutta muuttaa hankittavan kapasiteetin kesto-ominaisuuksia; aggregoidun portfolion kesto, latausmahdollisuus, polttoaine ja yhteinen säästressi ratkaisevat. Ei päätelmää siitä, että lyhyet resurssit eivät voisi yhdessä kattaa pitkää jaksoa, eikä näyttöä tarkoituksellisesta riskin siirrosta. Ei mallimuutoksia.

### Varmennettu Ruotsin lainsäädäntödelta — 15.12.2026
Korvaa edellisen merkinnän välineen tunnistuksen ja Ruotsin 12 h tiedon tarkistamattomuuden. Ei:n lausunto 27.2.2025, 2025-100343, lähete 5.2.2025 KN2025/00292, s.2, https://regeringen.se/contentassets/cd69d41cd47340999e06049d321cad9b/energimarknadsinspektionen.pdf (avattu, rivit 53–60): luonnoksen 12 h vaatimus perusteltiin enintään 7 h vajetilanteilla ja enintään 15 h vuorokaudessa; Ei katsoi 10 h resurssien poissulkemisen riskiksi ja ehdotti joustavampaa rajaa. Ei ei ehdottanut nimenomaisesti 2 h rajaa tässä kohdassa. Lopullinen SFS2025:835, annettu 21.8.2025, 3 ja 6 §, https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/forordning-2025835-om-en-kapacitetsmekanism-for_sfs-2025-835/ : strateginen reservi, vähintään 2 h yhtäjaksoisesti, lisäksi yleinen käytettävyys- ja kestävyysehto, aktivointi enintään 14 h. Numeerinen vähimmäiskesto 12→2 h (-83,3 %), ei toteutuneen reservin keston mittaus. Luonnosta itseään ei avattu, tieto siitä perustuu Ei:n lausuntoon. Svk:n lausunto 5.3.2025, 2025/713, s.2–3, https://regeringen.se/contentassets/cd69d41cd47340999e06049d321cad9b/affarsverket-svenska-kraftnat.pdf (avattu): varoittaa monivuotisten sopimusten fossiilittomuusehdon voivan johtaa vanhojen resurssien poistumiseen, ehdottaa poikkeusta; varoittaa myös reservikilpailun mahdollisesta haitasta muiden markkinoiden likviditeetille. Lausunnon ja lopputuloksen ajallinen yhteys ei yksin osoita kausaalisuutta. Suomen 18 h + 4×15 h ja komission vaikutus vaativat erillisen alkuperäislähdevarmennuksen; lopullinen suomalainen ehto avoin. Ei näyttöä siitä, ettei kumpikaan maa olisi tehnyt pitkäkestoista energiataseanalyysiä: tässä aineistossa sellaista ei ole tunnistettu. Ei mallimuutoksia.

### SA.112968 — komission alkuperäispäätös, 15.12.2026
C(2025)5336 final 29.7.2025, https://ec.europa.eu/competition/state_aid/cases1/202541/SA_112968_137.pdf . Tarkistettu päätöksen hakutulosotteista ja tekstihakunäkymästä. Kohdat 1–3: ilmoitus 26.6.2025 CEEAG 4.8:n nojalla, ei CISAF. Kohdat 6–8: Ruotsin ilmoittama säädettävän tuotannon osuus 90 % 2015, 80 % 2022, ennuste 60 % 2028; samanaikainen kulutuksen kasvu. Kohdat 16–19: kotitalouksien lämmitysjousto normin referenssiteknologia, 2023 päivitys VOLL 82.2 SEK/kWh, kiinteä CONE 91562 SEK/MW, muuttuva 3237 SEK/MWh, laskettu normi 1.16 h/v, voimassa 1 h/v. Kohdat 37–41,78 (kohta 240 jäi riippumattomassa katselmoinnissa tarkistamatta): fossiilinen uusi ja vanha tuotanto voi osallistua yksivuotisiin sopimuksiin EU2019/943 art22(4) päästörajoilla, ei monivuotisiin; aktivointivalmius 14 tunnin kuluessa (ei toimituksen enimmäiskesto), käytettävyys vähintään 95 % sopimuskauden tunneista, vuosittaiset testit, kulutusjouston lisäisyys. Kohdat 61–65: ERAA2023:n vajetilanteisiin perustuva de-rating ensimmäiseen kilpailutukseen, 2 h resurssi 45 %, 4 h 70 %, päivitys uusimman ERAA:n perusteella; vähimmäistarjous 1 MW derated, aggregointi sallittu; kustannus per derated MW paino vähintään 70 %, aktivointiaika enintään 30 %. Tämä on vastanäyttö väitteelle että kesto olisi poistettu arvostuksesta. Lopullinen SFS2025:835 §6 erikseen 2 h vähimmäiskesto ja yleinen kestävyysehto: https://svenskforfattningssamling.se/sites/default/files/sfs/2025-08/SFS2025-835.pdf . Komission päätöksestä ei löytynyt tekstihakua '12 hours'; ei näyttöä että komissio määräsi luonnoksen 12→2 h muutoksen. Kohdat 84–92: rajasiirtokapasiteettia ei varata reservin vaihtoon; käytettävyyskorvaus aktivoinneista riippumatta, kiinteä aktivointi- ja muuttuva energiakorvaus, ei samalle kapasiteetille tukku- tai säätömarkkinatuloa; hyväksyntä 30.6.2035 asti, arvio 300 M EUR yhteensä /30 M EUR vuodessa; tasevastaavien kulutukseen perustuva maksu arkipäivinä 06–22, 16.11.–15.3., tarvittaessa alueellinen kohdistus, ei valtion budjettirahoitusta. Kohdat 108–109: lakisääteinen maksu katsotaan valtion varoiksi valtiontukioikeudessa. Kohdat 96–99: lausunnot jakautuivat teknisistä ehdoista ja maksujen kohdistamisesta, hintakattoa kritisoitiin; suurten tarjousten tarkistusmekanismi lisättiin. Svk 7.10.2025 https://www.svk.se/press-och-nyheter/nyheter/elmarknad-allmant/2025/svenska-kraftnat-avslutar-upphandlingen-av-strategisk-reserv--inga-anbud-inom-tillatet-takpris/ vahvistaa hankinnan epäonnistumisen 120000 SEK/MW hintakaton vuoksi ja kytkee katon hyväksyntäpäätökseen. Ei päätelmää lopullisesta kuluttajakohtaisesta maksurasituksesta, Suomen tukikelpoisuudesta tai 144 h riittävyydestä. Suomen alkuperäislähdevertailu seuraava vaihe. Ei mallimuutoksia.

### SA.112968 — Claude-ristiinkatselmointi ja korjaukset 15.12.2026
Käyttäjän välittämä riippumaton Claude-katselmointi vahvistaa kohdan 61 kertoimet 2 h 45 %, 4 h 70 %, ERAA2023-perustan ja päivityksen ennen kilpailutuksia; kohta 62 koskee 1 MW:n vähimmäistarjousta ja aggregointia, ei kertoimia. Kohdat 88–89 ja 91–92 vahvistettu katselmoinnissa: noin 300 M EUR, 30 M EUR/v, sopimukset 30.6.2035 asti, tasevastaavien maksu arkipäivinä 06–22 16.11.–15.3., ei valtion budjettirahoitusta. Fossiilinen tuotanto yksivuotisissa sopimuksissa päästörajojen puitteissa, ei monivuotisissa. Kohta 240 jäi katselmoijalta näkemättä; sitä ei käytetä itsenäisenä näyttönä ennen tarkistusta. Aktivointi 14 tunnin kuluessa ei ole toimituksen enimmäiskesto. Notifioidusta järjestelmästä katselmoija ei tunnistanut vähimmäiskestoa; kansallisen SFS2025:835:n 2 h ehto erotettava komission päätöksestä. Ei näyttöä komission määräämästä 12→2 h muutoksesta.
Avoin tutkimuskysymys: kohdan 61 kaksi esimerkkiä eivät osoita kerroinportaikon päättyvän 4 tuntiin. Hankittava Svk:n kilpailutusasiakirjojen koko kerrointaulukko, laskentamenetelmä ja soveltamisvuosi. Tutkittava 12, 24, 72, 144 ja 168 h resurssien mahdollinen marginaalinen kapasiteettiarvo, ei oleteta kertoimia. Huomioitava myös saatavuus, lataus, polttoaine ja portfolio. OGAS3: Energiateollisuuden lausunnon käyttäjältä saatu kuvaus Suomen tulevasta käyttäjärahoitteisesta mekanismista on tutkimusvihje, ei lopullinen maksuperuste. Ruotsin huipputuntiperusteinen tasevastaavamaksu ei osoita loppuasiakkaan tosiasiallista laskutusmallia tai kustannusvastuun täydellistä vastaavuutta riskin aiheuttamiseen. Vertailtava Suomen valmistelun maksuperustetta, poikkeuksia, joustokannustinta ja kustannusten läpimenoa. Tämä merkintä perustuu käyttäjän toimittamaan katselmointiin, ei tämän kierroksen itsenäiseen lähdeavaukseen. Ei uusia malliajoja eikä lukittujen asetelmien muutoksia.
