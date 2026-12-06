# TN-025 S2 — markkinaehtoinen koesuunnitelma v0.2
7.12.2026 | Kuopio | työversio, ei investointisuositus

## Periaate
Normaali markkinatoiminta ensin, häiriöt luonnollisesti muodostuneista varannoista vasta sen jälkeen. Sataman paremmuus ei ole oletus. Ei 50 MW tuontikattoa normaalikokeissa. M0 ei-sitova laskennallinen tuontiraja; M1 herkkyydet 150/200/300/500 MW; M2 vahvistettava verkkokapasiteetti. 50 MW vain vakavan häiriön vertailu. Ei oletettua saariverkkokykyä.

## Hypoteesit ja vaihtoehdot
Testaa markkinaehtoisen varannon synty, CHP:n optioarvo, ulkoisen lämmön nettoarvo, vapaan lämpövaraston arvo, ennakoivan ohjauksen hyöty, varautumisen lisäkustannus ja vaiheittaiset investoinnit. Vertaa HP2 jatko/modernisointi/poistuma, HP3, Satama täydentävänä tai korvaavana, SMR ja Mustakorpi/VolagHy. Elektrolyysi 0/10/20/30/60 MW ALK/PEM/SOEC/hybridi; metanointi 500/1000/1500/2000 kg/h; 1–8 moottoria; CH4 5–50 GWh; lämpövaraaja 100–5000 MWh; verkostopuskuri 0–75.6 MWh; SMR 0/50/100/150 MWth; Mustakorpi 0–100 ja VolagHy 0–50 MWth. Herkkyyksiä, ei vahvistettuja hanketietoja. Ei täyttä ristituloa.

## K00–K06
- K00: viimeisen 12 tapauksen lähdekohtainen purku, CHP sähkö/polttoaine, ulkoisen lämmön tarjonta/vastaanotto/hylkäys, Satama ja varastot, päätösten aktivaatio. Ks. [välitilinpäätös](INTERIM-RESEARCH-REVIEW-2026-12-06.md).
- Ennen K01: toteuta ja testaa tuntitalous ja päätösmuuttujat. Ei vuosiajoa ennen erottelukyvyn osoitusta.
- K01: 72 h synteettinen 5/200/10 EUR/MWh, 24 h jaksoin; lämpökilpailu, vapaa varastotila ja vaihtoehtoiskustannus. A kiinteä sääntö, B hetkellinen nettokustannus, C/D/E kausaalinen 24/72/168 h ennakoiva ohjaus, F täydellisen tiedon vertailuraja. Eri päätösten mahdollisuus osoitettava, ei pakotettua tuloseroa.
- K02: 2024–2025 historiallinen markkinakoe, ei synteettistä tuontihäiriötä.
- K03: tuotantorakenne ja elinkaaritalous.
- K04: kysyntä, hintavaihtelu, sopimukset, reservit ja tulevaisuusskenaariot; WEM taustana.
- K05: häiriöt normaalitoiminnan tilasta; 24–753 h hinta/sää/tuonti, N-1, ulkoisen lämmön menetys, CO2 7–30 vrk, polttoaine 30–90 vrk, yhteisviat. Ei keinotekoista esitäyttöä.
- K06: varautumisvelvoitteen marginaalikustannus, palautuminen, Pareto-rintama ilman painotettua kokonaispistettä.

## Lämpöpäätökset ja sopimukset
Lähdekohtaisesti tarjonta, lämpötila, fyysinen vastaanottoraja, toimitus, lataus, hylkäys. Vastaanotto/hylkäys/lataus aidot päätösmuuttujat; kiinteä etusija vain A:ssa. Lämpötilatasot, pumput, lämpöpumput, häviöt ja varaston purku erikseen; ei kaksoiskirjausta. Ulkoisen lämmön marginaalinen hintaraja = (vältetty tuotantokustannus - sähkön nettokustannuksen muutos - muut lisäkustannukset)/lisälämpö, tuntikohtaisesti; varantojen vaihtoehtoiskustannus ennakoivassa mallissa. Negatiivinen raja sallittu. Sopimusmallit optio, keskeytettävä, sitova toimitus ja vähimmäisostovelvoite. Tarjonta, sopimusoikeus, toteutunut toimitus ja mahdolliset sanktiot erillään. Mustakorven/VolagHyn liiketoiminta erillinen Kuopion Energiasta; alueellinen sähkökuorma erillisessä taseessa, ei oletettua yhteistä polttoainevarantoa. Yhteinen sähköhäiriö voi katkaista ulkoisen lämmön ja sähkökattilat.

## Talous
Tuntikohtainen ostosähkö/myynti, polttoaine, CO2, ulkoinen lämpö, siirto/verot, päästöt, käynnistys, osakuorma, huolto, vesi ja apuaineet; kiinteät kulut erikseen. Reservin kelpoisuus, tarjous, hyväksyntä, aktivointi, koko järjestelmän nettovaste ja tilitys erikseen. Spot, joustava kiinteä, take-or-pay, tuulisidonnainen, hybridi, reservi ja varautumissopimus. Ei sisäistä myyntituloa eikä kaksinkertaista kirjausta. CAPEX koko toimitusketjulle, ala/perus/ylä, lähde ja epävarmuus; nollatuki vertailuna. Yhteinen alustava 60 vuoden reaalinen diskontattu tarkastelu, 30/40 vuoden herkkyys, komponenttikohtainen käyttöikä, uusiminen, rakentaminen, käytöstäpoisto, jäännösarvo johdonmukaisella menetelmällä ja nollajäännösarvon herkkyys. Varantojen loppuarvo erillään laitosten jäännösarvosta. NPV, vuosikustannus, kassavirta ja riskit. Kuopion Energia, kaupunki ja Suomi erilliset tilit; tulonsiirrot eivät ole uusia yhteiskunnallisia hyötyjä.

## Hyväksyntäportit
K00: lähdekohtaiset taseet ja kustannusmuutokset täsmäävät. K01: vaihtoehtoiset toteuttamiskelpoiset päätökset samasta tilasta, taloussignaalin kääntö voi vaihtaa valintaa, sitovat rajoitteet ja aktivaatio kirjataan. Energia/massa/talous sulkeutuvat, palvelut vertailukelpoiset, alku/loppuvarannot yhtäläiset tai eksplisiittisesti arvostetut, ei tulevaisuustiedon vuotoa. F vertailuraja vain jos optimointitulos tai todistettu raja; heuristiikka ei ole yläraja. K02 vasta porttien jälkeen. Säilytä syötteet, commit, testit, oletukset, tulokset ja vastanäyttö. Ei uusia kaupunkeja. Parametrit ovat alustavia tutkimusvalintoja, eivät vahvistettuja laitosarvoja. Koodia ei tällä dokumentilla muuteta.
