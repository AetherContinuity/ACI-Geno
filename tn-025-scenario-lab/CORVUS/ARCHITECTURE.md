# ACI CORVUS v0.1 — Kuopion tilannekuva
Tila: arkkitehtuuriluonnos, oppimisalusta, ei tuotannon ohjausjärjestelmä.

## Työnjako
OGAS3: institutionaaliset tapahtumat ja historiatieto.
Haka ja nykyiset proxyt: lähteiden saavutettavuus.
WEM/HEM: järjestelmätason havainnot.
ACI-Geno: fysikaaliset mallit ja kokeet.
CORVUS: yhteinen kohde-, suhde- ja havaintomalli sekä päätöshetken tilannekuva.
Ohjauskerros: vaihtoehtoiset päätökset. Ei automaattista ulkoisten laitosten ohjausta.

## Ontologian ensimmäiset kohteet
Kaupunki, tuotantolaitos, verkko, lämpövarasto, kemiallinen varasto, elektrolyysi, synteesi, satama, polttoainevirta, toimija, hanke.
Suhteet: sijaitsee, syöttää, kuluttaa, varastoi, riippuu, omistaa, säätelee.
Jokaisella suhteella on lähde ja voimassaoloaika; oletettu yhteys ei ole havaittu yhteys.

## Havaintosopimus
Kohdetunnus, suure, arvo, yksikkö, tietolaji (observed/forecast/simulated/assumed), lähdeviite, valid_at, known_at, retrieved_at, expires_at, epävarmuus.
Ennusteella valid_at voi olla tulevaisuudessa. Päätöshetken tilannekuva ei saa käyttää myöhemmin tunnetuksi tullutta tai haettua tietoa. Vanhentunut havainto merkitään, ei korvata nollalla. Ristiriitaiset lähteet säilytetään erillään.

## Ensimmäinen koe
Kuopion sähkö- ja lämpötilanne, Haapaniemen tuotanto, Sataman hypoteettinen varasto. Julkinen ja synteettinen aineisto erotetaan. Historiallinen hinta ei ole historiallinen ennuste. Ensimmäinen moduuli ei tee verkkohakuja, ei muuta lähteitä eikä ohjaa laitteita.
