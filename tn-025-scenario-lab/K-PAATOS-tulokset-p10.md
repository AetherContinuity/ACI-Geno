# K-PÄÄTÖS — poikkeama 10: tulokset

**8.12.2026** · [poikkeama 10](K-PAATOS-poikkeama-10.md), lukittu yhdistämällä #78 ennen ajoa · ajo `k_paatos/v10.py` (main 0c9d20d) · tulokset `k_paatos/tulokset/k-paatos-p10.json` · parametrien SHA256 `2f003e51…a0ad`

**Herkkyysajo, ei lukittu tulos.** 384 tapausta, tila M0–V0, menetelmä A. Lämpövajetta ja öljylämpöä ei ole yhdessäkään tapauksessa.

## 1. Kuopion Energian kustannus verrattuna ostokaasuratkaisuun P6c (M€/v, negatiivinen = P10 halvempi)

| Kaasun hinta | Lämpö 5 €/MWh | 15 €/MWh | 25 €/MWh |
|---|---|---|---|
| LNG-pariteetti | −4,1…−0,5 | −3,4…−0,3 | −2,6…0,0 |
| 1,5 × pariteetti, 1 moottori | −3,8…−0,3 | −3,0…0,0 | −2,3…+0,2 |
| 1,5 × pariteetti, 3 moottoria | −3,4…+0,3 | −2,6…+0,6 | −1,9…+0,8 |

## 2. Havainnot

1. **Hankeyhtiörakenne kääntää merkin.** Oma Light 1 oli P6c:tä 0,7–4,7 M€/v kalliimpi (poikkeamat 8–9). Hankeyhtiön kanssa sama varmuus (samat moottorit ja varasto) tulee 0–4 M€/v halvemmaksi, kun kaasu on LNG-pariteetissa. Kuopion Energia ei kanna elektrolyysin, metanoinnin ja talteenoton pääomaa, ja se saa 20–89 GWh/v lämpöä.
2. **Kääntöpisteenä toimiva lämmön hinta on korkea:** LNG-pariteetilla 25–62 €/MWh. Kuopion Energia voisi siis maksaa hankeyhtiön lämmöstä enemmän kuin poikkeaman 5 VolagHy-arvauksen yläraja (25 €/MWh) ja hyötyä silti.
3. **Hyöty tulee lämmöstä, ei kaasusta.** Moottorien kaasunkulutus on LNG-pariteetilla sama kuin P6c:ssä. Ero syntyy siitä, että ostettu hukkalämpö syrjäyttää hakkeen ja varakattilat. Tulos on siis "halpa ulkoinen lämpö kannattaa", ja se on sama mekanismi kuin VolagHyn lämmössä. Jos VolagHy rakentuu, kesän lämmöstä tulee kilpailua, eikä sitä ole ajettu (tila V0).
4. **Kallis kaasu syö osan hyödystä.** Hinnalla 1,5 × pariteetti etu pienenee 0,3–0,8 M€/v, ja kolmella moottorilla kalliimmassa kulmassa P10 menee hieman P6c:n yli.
5. **Parasta polttavaa vaihtoehtoa vastaan** yhden moottorin P10 on kaikkiaan −2,4…+9,0 M€/v ja kolmen moottorin +0,3…+18,0 M€/v. Moottorit ja varasto maksavat edelleen, mutta ne ovat varmuuden hinta, eivät PtX:n.
6. **50 MW:n hankeyhtiöltä hylätään vain vähän lämpöä:** 0,1–2,0 GWh/v. Verkko ottaa lähes kaiken vastaan, kun VolagHyta ei ole.

## 3. Mitä tämä tarkoittaa

- Kuopion Energialle edullisin tapa saada fossiiliton oma varmuus on ostaa hankeyhtiöltä lämpöä ja kaasua, ei rakentaa elektrolyysiä itse. Pieni oma Light 1 on mielekäs vain, jos hankeyhtiötä ei synny.
- Neuvotteluasema: Kuopion Energia voi maksaa lämmöstä 25–60 €/MWh ja hyötyä silti. Hankeyhtiölle se tarkoittaa lämpötuloa 0,5–5 M€/v (20–89 GWh). Arvio on karkea, koska hankeyhtiön kannattavuutta ei laskettu.
- Ratkaisematta jää, kannattaako hankeyhtiö Kuopiossa ilman kaasuverkkoa (nesteytys tai rekkakuljetus) ja kilpaileeko sen lämpö VolagHyn kanssa. Kumpikin on seuraava ajo.

## 4. Rajaukset

Lämmön ja kaasun hinnat ovat skenaarioita (H). Hankeyhtiön ajotunnit ovat hintakynnys. Varaston tasetta ei seurata, koska kaasu ostetaan tarpeen mukaan. Tila on vain M0–V0.
