# EUTL: Suomen laitosten ETS-rivit (euets.info)

Lähde: Jan Abrell, *EUTL data package* (euets.info), Zenodo. Aineisto CC BY 4.0, koodi MIT. Alkuperä: Union Registry.
Versiot: v2 17.7.2026 (doi 10.5281/zenodo.21414185; vastaa Markon 21.7.2026 latausta), v4 6.11.2026 (doi 10.5281/zenodo.24013118;
EUTL-tiedostot haetaan uudesta osoitteesta, koska vanhat osoitteet jakoivat vanhentuneita kopioita).

`poimi.py` ajetaan workflow'ssa `eutl-fi` (työtila ei pääse Zenodoon). Tallennetaan vain registry_id = FI -rivit taulukoista
`compliance` ja `installations`, manifesti (sha256, koko, Zenodon tarkiste) ja versioiden vertailu (allocated_free, verified,
surrendered). Versiota ei vaihdeta huomaamatta: v2 on v0.5:n lähde, v4 tarkistus.
