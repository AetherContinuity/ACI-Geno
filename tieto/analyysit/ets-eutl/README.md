# EUTL: Suomen laitosten ETS-rivit (euets.info)

Lähde: Jan Abrell, *EUTL data package* (euets.info), Zenodo. Aineisto CC BY 4.0, koodi MIT. Alkuperä: Union Registry.
Versiot: v2 17.7.2026 (doi 10.5281/zenodo.21414185; vastaa Markon 21.7.2026 latausta), v4 6.11.2026 (doi 10.5281/zenodo.24013118;
EUTL-tiedostot haetaan uudesta osoitteesta, koska vanhat osoitteet jakoivat vanhentuneita kopioita).

`poimi.py` ajetaan workflow'ssa `eutl-fi` (työtila ei pääse Zenodoon). Tallennetaan vain registry_id = FI -rivit taulukoista
`compliance` ja `installations`, manifesti (sha256, koko, Zenodon tarkiste) ja versioiden vertailu (allocated_free, verified,
surrendered). Versiota ei vaihdeta huomaamatta: v2 on v0.5:n lähde, v4 tarkistus.

## Ajo 15.12.2026 (Actions 49649487630)

- v2: `eutl_data_package_2026-07-21.zip`, 498 861 808 tavua, sha256 cd9fc016…, Zenodon md5 täsmää. Markon kopio (313 802 752 tavua,
  sha256 6d287233…) on siis katkennut, noin 63 % alkuperäisestä.
- v4: `eutl_data_package_2026-11-06.zip`, 526 850 794 tavua, sha256 4c44db94….
- FI-laitokset 809 (v2) ja 845 (v4). Compliance-rivejä yhteisiä 16 968; v4:ssä 5 002 uutta (ETS2-toimijat) ja 247 eroa, joista 165 on
  vuoden 2025 palautuksia ja loput ilmaisjakoja 2021–2025.
- **Haapaniemi (FI_147): ilmaisjako ja todennetut päästöt 2005–2025 samat molemmissa versioissa;** v4 lisää vain vuoden 2025
  palautuksen (47 963). Työpaperin v0.5 FI_147-luvut (esim. 2005 639 431 / 532 547; 2013 198 549 / 357 329; 2025 37 928 / 47 963)
  täsmäävät poimintaan.
