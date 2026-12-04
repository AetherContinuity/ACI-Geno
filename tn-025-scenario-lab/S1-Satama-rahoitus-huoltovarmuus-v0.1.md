# Satama – strategisen energiavaraston rahoitus ja huoltovarmuusarvo
Luonnos v0.1 · 2026-12-04 · tutkimusskenaario, ei tukikelpoisuuspäätös.

## Rajaus
Sama 336 h sähköntoimitusvelvoite kaikille energiankantajille. Rahoituskerros ei muuta fysikaalista mallia. Taattu nettosähköteho 25/50/75 MW on skenaario, ei elektrolyyserin nimellisteho. Varaston, moottorin, apusähkön, käynnistymisen ja paikallisen verkon on mahdollistettava toimitus. Ei oleteta saarekekäyttöä.

## Mekanismit (tarkistettavat)
- CISAF ja CEEAG: valtiontukikehys, ei rahoituslupaus.
- EU Innovation Fund: investointi- tai tuotantotuki hakukohtaisin ehdoin; RFNBO-kriteerit ja sähkön alkuperä tarkistettava.
- TEM039:00/2026 talvienergiatuki: valmistelun tila ja kelpoisuus tarkistettava.
- HVK: erillinen varastointi- tai valmiuspalvelu mahdollisena hankintana. Ei oletusta HVK:n kiinnostuksesta tai sitoumuksesta.
- ELFI:n 500 €/kW ehdotus: keskustelussa esitetty, lähde tarkistamatta tässä työvaiheessa. Käytetään vain synteettisenä herkkyysparametrina.
Lähdepolut jatkotarkistukseen: https://hankeikkuna.vnv.fi/ ; https://competition-policy.ec.europa.eu/state-aid_en ; https://climate.ec.europa.eu/eu-action/eu-funding-climate-action/innovation-fund_en ; https://www.huoltovarmuuskeskus.fi/ .

## Ensimmäinen laskennallinen koe
P=25/50/75 MW, T=336 h, sähköhyötysuhde 0.50 (oletus), investointituki 0/250/500/750 €/kW. Polttoaineen LHV CH4 13.89 MWh/t, CH3OH 5.53 MWh/t. Ei häviöitä, apusähköä tai varmuusmarginaalia tässä alarajalaskelmassa.

| P MW | Sähkö GWh | Polttoaine GWh LHV | CH4 t | CH3OH t | 500 €/kW M€ |
|---:|---:|---:|---:|---:|---:|
|25|8.4|16.8|1209.5|3038.0|12.5|
|50|16.8|33.6|2419.0|6075.9|25|
|75|25.2|50.4|3628.5|9113.9|37.5|

## Talousmalli
CAPEX erikseen elektrolyysi, synteesi, varastot, sähköntuotanto, lämpöintegraatio ja verkko. Investointituki kohdistetaan vain hyväksyttyihin kustannuksiin; tukien kumulaatio ja ylikompensaatio tarkistetaan. Vuotuinen nettokustannus = annuiteetti(CAPEX - hyväksytty investointituki) + OPEX + energia + varastohäviöt - markkinatulot - erillinen hyväksytty palvelukorvaus. Valmiuskorvaus €/kW/v ja aktivointikorvaus €/MWh erotetaan. Ei kaksinkertaista korvausta samasta kapasiteetista tai kustannuksesta. Raportoidaan julkisen rahoituksen nykyarvo, €/taattu kW, €/toimitettu MWh, kattamatta jäänyt energia ja toimitusvelvoitteen toteuma. Investointituki ei yksin osoita kannattavuutta.

## Seuraava koe
Yhdistä kronologiseen 2024 hintasarjaan ja talven stressijaksoon. Vertaa ostettua polttoainetta, omaa synteesiä ja vertailuratkaisua samalla toimitusvelvoitteella. Erota normaali markkinakäyttö, talvienergiavelvoite ja HVK:n mahdollinen lukittu varasto. Mallinna varaston vapautusehdot ja vaihtoehtoiskustannus. Ei tietopyyntöjä eikä uusia proxyja tässä vaiheessa.
