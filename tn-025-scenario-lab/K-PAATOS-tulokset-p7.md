# K-PÄÄTÖS — poikkeama 7: tulokset

**8.12.2026** · [poikkeama 7](K-PAATOS-poikkeama-7.md), lukittu yhdistämällä #72 ennen ajoa · ajo `k_paatos/v07.py` (main 92bb425) · tulokset `k_paatos/tulokset/k-paatos-p7.json` · parametrien SHA256 `6af9f96a…2783`

## Tulos: ratkaisematon

Ennakkokirjauksen sääntö: jos iteraatio ei konvergoi, tulos merkitään ratkaisemattomaksi. **Yksikään 48 tapauksesta ei konvergoinut.** Viimeinen muutos 20 kierroksen jälkeen oli 10,3–28,4 €/MWh CH₄ (raja 0,1). Lukuja ei käytetä havaintoina eikä poikkeaman 6 tuloksia korvata.

## Miksi

1. **Iteraatio heilahtelee kahden tilan välillä.** Kun e-metaanin rajakustannus on matala, moottorit ajavat myös pelkkää sähköä. Polttoainetta tarvitaan enemmän, PtX ajaa kalliimpia tunteja ja rajakustannus nousee. Silloin moottorit ajavat vähemmän, ja kierros alkaa alusta. Vaimennus 1/2 ei riitä.
2. **Mallista puuttuu varaston tase.** v0.4 ei seuraa varaston täyttöastetta tunneittain. Oman polttoaineen halvalla hinnalla moottorit polttavat vuodessa 2,4–14,5 kertaa varaston koon. 35 tapauksessa 48:sta PtX ajaisi vuoden jokaisen tunnin, eikä sekään kata kulutusta. Ylimenevä osa hinnoitellaan ajossa rajakustannuksella, vaikka sitä ei ole olemassa. Virhe ei siis ole pelkkä polttoaineen hinta, kuten poikkeama 7 oletti, vaan se, ettei v0.4:ssä ole varastoa: P7:n moottoreiden käyttö ei rajoitu siihen, mitä on tuotettu ja varastoitu.

## Seuraus

- Poikkeaman 6 tulokset pysyvät, mutta niiden kaasustressi ei kerro P7:stä mitään (poikkeaman 6 tulokset, havainto 5). Ilman kaasustressiä poikkeaman 6 P7 rajoittaa moottorikäytön ostokaasun hinnalla. Se on epäsuora mutta toimiva raja, joten havainnot 1–4 jäävät voimaan sillä varauksella.
- Oikea korjaus vaatii varaston tunnittaisen taseen P7:n ajoon: täyttö PtX:stä, purku moottoreihin, kapasiteetti `satama_storage_mwh` ja moottorien ajo vain, kun varastossa on kaasua. S2:ssa on kronologinen varastomalli (`s2/chronology.py`, `s2/coupled.py`), jonka voi kytkeä tähän. Se tehdään uutena poikkeamana ennen ajoa.
