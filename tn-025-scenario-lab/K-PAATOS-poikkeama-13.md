# K-PÄÄTÖS — poikkeama 13: kapasiteettisitoumus datakeskukselle tulona (HE 354/2026 vp)

**14.12.2026** · kirjattu ennen laskentaa · lukitaan yhdistämällä · laskenta käyttää poikkeaman 5
arvausskenaarion tuloksia (`k_paatos/tulokset/k-paatos-arvaus.json`), ei uutta simulointia

Hypoteeseja H1–H4 ja lukittuja tuloksia ei muuteta. Arvaus, raportoidaan erikseen.

## 1. Syy

HE 354/2026 vp (annettu 10.12.2026, voimaan esityksen mukaan 1.3.2027; teksti
`tieto/todisteet/eduskunta/HE_354_2026_vp.txt`) lisää sähkömarkkinalakiin kapasiteettisitoumuksen (20 e §).
Yli 10 MW:n datakeskus nousee etusijaryhmästä 3 ryhmään 2, jos se sitoutuu siihen, että verkkoon on
liitetty tai liitetään joustavaa, keskeytyksettä tuottamaan kykenevää markkinaehtoista kapasiteettia
vähintään 80 % sen huipputehosta. Kapasiteetin on sijaittava samalla tarjousalueella (koko Suomi), sen on
oltava otettu käyttöön enintään 36 kuukautta ennen datakeskusta, ja käyttöönotoksi lasketaan myös
käyttöiän pidentäminen investoinnilla, jota ilman laitos olisi poistettava. Liittyjän ei tarvitse
omistaa laitosta. Sitoumus kestää 20 vuotta, ja saman tehon voi kohdistaa vain yhteen sitoumukseen.

Tästä seuraa, että Kuopion Energian HP2:n käyttöiän jatko (P1a, 70 MWe) ja uudet moottorit (P6c,
3 × 18,4 MWe) voisivat myydä tehonsa datakeskuksen kapasiteettisitoumukseksi. Mallin avoin kysymys on
ollut, kuka maksaa HP2:n jatkon tai moottorien tehon. Tämä poikkeama laskee, kuinka paljon tällainen tulo
muuttaa kaupungin vaihtoehtoja.

## 2. Laskenta

Lähtöarvot ovat arvausskenaarion mittarin 1 menetelmän A tulokset (perus-kysyntä, hintavuodet 2024 ja
2025, kaikki maailmantilat, [halpa, kallis]). Vuotuinen kysyntä D lasketaan samalla tavalla kuin
arvausskenaariossa.

- **Tasapainomaksu** strategialle S (P1a ja P6c):
  B_S = (C_S − C_paras) × D / P_S, €/kW/v, jossa C_paras on halvin täydellinen strategia samassa tilassa
  ja kulmassa ilman S:ää, ja P_S on S:n myytävä sähköteho (P1a 70 MW, P6c 55,3 MW). Negatiivinen B
  tarkoittaa, että S on jo halvin ilman maksua.
- **Lisäpääoman kantokyky P1a:lle:** jos datakeskus maksaa X ∈ {25, 50, 100} €/kW/v, kuinka paljon
  HP2:n jatko saisi maksaa enemmän kuin arvauksen 30–80 M€ niin, että P1a pysyy halvimpana:
  ΔCAPEX = (X × 70 000 kW − max(0, B_P1a × 70 000 kW)) / annuiteettikerroin(10 v, discount_rate).
- P6c:n arvausskenaarion tuloksissa on puuttuvia eriä (nesteytys ja vastaanotto). B_P6c raportoidaan
  osasummana ja merkitään sellaiseksi.

## 3. Rajaukset (kirjataan ennen laskentaa)

1. **Kelpoisuus on epävarma HP2:lle.** HP2 on vastapainevoimala, jonka sähköntuotanto riippuu
   lämpökuormasta. Laissa vaaditaan kykyä tuottaa sähköä ilman muita kuin huolto- ja vikakeskeytyksiä;
   verkonhaltija tarkastaa vuosittain tehon, ei ajoa. Kesällä tuotanto vaatisi lämmön hukkaamista.
   Laskenta olettaa kelpoisuuden; jos HP2 ei kelpaa, sen B on määrittämätön.
2. **Kestojen epäsuhta.** Sitoumus kestää 20 vuotta, HP2:n jatko arvauksessa 10 vuotta. Ostaja joutuisi
   korvaamaan HP2:n toisella kelpaavalla laitoksella kesken sitoumuksen, mikä alentaa maksuhalukkuutta.
   Laskenta ei hinnoittele tätä.
3. **Markkinahintaa ei arvata.** Tulos on tasapainomaksu, ei ennuste siitä, mitä datakeskus maksaisi.
4. **Esitys voi muuttua** talousvaliokunnassa. Tulos koskee esitystä sellaisena kuin se annettiin.
5. Kapasiteetin myynti ei muuta lämmön tai sähkön ajoa mallissa.
