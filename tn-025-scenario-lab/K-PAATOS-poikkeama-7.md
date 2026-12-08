# K-PÄÄTÖS — poikkeama 7: oman e-metaanin hinnoittelu P7:n moottoreissa

**8.12.2026** · kirjattu ennen ajoa · lukitaan yhdistämällä · korjaa [poikkeaman 6](K-PAATOS-poikkeama-6.md) ajon havaitseman virheen v0.4:n laskennassa

Hypoteeseja H1–H4 ja lukittuja tuloksia ei muuteta. v0.4:n ja poikkeaman 6 tulokset pysyvät sellaisinaan. Tämä poikkeama lisää korjatun herkkyysajon.

## 1. Virhe

v0.4:n `simulate` hinnoittelee P7:n moottorien polttoaineen ostokaasun hinnalla (putkikaasu + LNG-toimituslisä + päästöoikeus + vero), vaikka P7:n moottorit käyttävät omaa e-metaania. `fixed_costs` korjaa vuosikustannuksen jälkikäteen (sähkökulu − oma metaani × ostokaasun hinta), mutta ajojärjestys on jo tehty väärällä hinnalla. Seuraus: kun kaasun hinta nousee, P7:n moottorit ajavat vähemmän ja PtX:n ajotunnit putoavat (poikkeama 6: Light 1, 2025, 3 916 → 66 h). Kaasun hinta ei kuulu P7:n ajopäätökseen.

## 2. Korjaus

P7:n (Satama- ja Light 1 -koko) ajossa moottorien polttoaineen hinta on oman e-metaanin rajakustannus:

- mc = valittujen PtX-tuntien keskiarvo (spot + verkkomaksu + sähkövero lk 2) / `ptx_chain_eff_ch4_per_el`.
- LNG-toimituslisä = 0 (tuotanto paikan päällä) ja päästöoikeus = 0 (biogeeninen hiili; sama oletus kuin v0.4:n hyvityksessä).
- Lämmöntuotannon kaasuvero (`gas_chp_tax_eur_mwh`) pidetään ennallaan. Se on konservatiivinen oletus: e-metaanin verokohtelua ei ole tarkistettu.
- Toteutus: rekisterin kääre korvaa P7:n ajossa `natural_gas_eur_mwh_<vuosi>` = mc, `lng_delivery_premium_eur_mwh` = 0 ja `natural_gas_co2_t_per_mwh` = 0. Silloin `fixed_costs`:n hyvitys (oma × mc) kumoaa ajon polttoainekulun, ja vuosikustannukseksi jää PtX-sähkö + ketjun pääoma, kuten pitää.
- mc ja PtX-tunnit riippuvat toisistaan. Iteroidaan: aloitus v0.4:n tunneista, mc_{k+1} = (mc_k + mc(tunnit_k)) / 2, kunnes muutos < 0,1 €/MWh tai 20 kierrosta. Iteraatioiden määrä ja viimeinen muutos raportoidaan. Jos ei konvergoi, tulos merkitään ratkaisemattomaksi.

Muut strategiat (P0, P1c, P6c) ajetaan kuten poikkeamassa 6. Ruudukko on sama: koot, vuodet, kulmat, avustusosuudet, biogeeninen ETS ja kaasutasot.

## 3. Rajaus, jota tämä ei korjaa

Varaston täyttöastetta ei seurata tunneittain (sama kuin v0.4). Moottorit voivat polttaa vuodessa enemmän kuin varasto ja tuotanto yhdessä sallisivat tiettynä hetkenä. Raportoidaan moottorien polttoaine vuodessa suhteessa varastoon, jotta ylitys näkyy.

## 4. Raportointi

Kuten poikkeamassa 6, lisäksi mc (€/MWh CH₄), iteraatiot, PtX-tunnit ja moottorien polttoaine / varasto. Erikseen: muuttuuko poikkeaman 6 havainto 3 (Light 1 vs P6c 60 %:n avustuksella) ja mitä kaasustressi tekee P7:n ja P6c:n erolle.
