# Satama – ohjausäly v0.1 (ehdotus)
 
Ohjauskerros käyttää olemassa olevia fysikaalisia moduuleja. Ei rinnakkaista taselaskentaa eikä uusia proxyja.

## Havainto, tila, päätös
- Havainto: ajanhetkellä saatavilla oleva sähkön hinta/ennuste, lämpökysyntä, verkkoraja, laitosten saatavuus.
- Tila: lämpövaraston energia, polttoaine- ja CO2-varastojen massa, elektrolyysin lämpötila, käytettävissä oleva teho.
- Päätös: elektrolyysin kuorma, synteesi, lämpövaraston lataus/purku, CHP ja moottorituotanto.
- Toteutus: fysikaaliset moduulit tarkastavat rajat ja päivittävät tilan. Ohjaus ei saa luoda energiaa tai massaa.

## Vertailu
1. Tasainen tuotanto.
2. Hintakynnys, vain päätöshetkellä tunnettu tieto.
3. Lämpö- ja hintakynnys, todellinen jäljellä oleva lämpökysyntä eikä kokonaiskysyntä.
4. Varastotavoite ja määräaika: ennakoiva lataus, suojattu reservi.
5. Yhdistelmäohjaus, myöhemmin rullaava optimointi.
Täydellisen ennakkotiedon hintajärjestys on erillinen vertailuraja, ei toteuttamiskelpoinen ohjain.

## Prioriteetit
Fyysiset rajat ja turvallisuus ensin. Seuraavaksi lämpö- ja sähkötoimitusten vajaus, reservivelvoite, sitten kustannukset. Raportoi ristiriidat eikä piilota niitä painokertoimiin. Reservin käyttö sallitaan vain erikseen määritellyssä stressitilassa. Varastotavoite ei itsessään takaa toimitusta.

## Ensimmäinen koe
Sama vuoden 2024 aineisto, sama laitos ja 336 h hypoteettinen toimitusvelvoite, sama alkuvarasto ja tavoite. Tuntitaso ensin. Vertaillaan kustannusta, vajetta, varastoa, lämpöhyötyä, sähköverkon huippua ja käynnistyksiä. Lämpöhyöty on todellinen syrjäytetty tuotanto vasta integroidussa mallissa. Pelkkä lämpökysyntäkatto ei tee lämpöohjauksesta erilaista, jos katto ei sido.

Testit: ei tulevaisuustiedon vuotoa, ei negatiivista varastoa, ei reservin luvatonta käyttöä, massa- ja energiatase, mahdoton tavoite näkyy vajauksena. Ennusteiden virheet ja laiterikot erillisinä skenaarioina.

Tila: suunnitteluehdotus, ei toteutettu tai validoitu ohjain. Ei muutoksia main-haaraan.
