# Verkkoluennat (verkkoluenta/0)

`verkkoluennat.jsonl` kirjaa luennat, jotka eivät ole proxy- tai Actions-hakuja: WebSearch ja WebFetch, käyttäjän lataamat tiedostot ja lähdekoodin kloonaukset. Hakulokin skeema `tn025-haku/1` (CONTRACT.md §4) ei kata niitä: työtilassa `kohde.proxy=null` on kielletty. Siksi ne ovat erillisessä tiedostossa eivätkä `haut.jsonl`:ssä.

Kentät: aika (UTC), työkalu, URL, tarkoitus, mitä poimittiin (luvut ja sivut), missä käytetty ja onko kopio tallennettu. Kopioita ei tallenneta oletuksena: julkaisijan tekijänoikeus (esim. AFRY) ja julkinen repo. URL ja poimitut luvut riittävät tarkistukseen.

Sopimuspoikkeama: pitäisikö verkkoluennat tuoda `tn025-haku`-skeemaan omana lajinaan? Päätös kuuluu rajapinnan omistajalle (Kimi) ja valvojalle.
