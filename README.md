# PhyRoBo - Physical Robot Simulation

Robottisimulaatio PyVista-kirjastolla.

## Hakemistorakenne

```
PhyRoBo/
├── main.py           # Pääohjelma (Mover-luokka + simulaatio)
├── test.py           # Testitiedosto
├── src/
│   ├── __init__.py
│   ├── move.py       # Mover-luokka (liikkeen hallinta)
│   └── liike.py      # Vaihtoehtoinen simulaatiotiedosto
├── assets/
│   └── RoBo.stl      # 3D-malli (älä sisällytä versionvalvontaan)
└── Code/             # Muut koodi-tiedostot
```

## Asennus

```bash
pip install pyvista numpy
```

## Käyttö

### Pääohjelma
```bash
python main.py
```

### Testitiedosto
```bash
python test.py
```

### Vaihtoehtoinen simulaatio
```bash
python -m src.liike
```

## Ohjaus

- **Q** - Lopeta simulaatio

## Huomioita

- `RoBo.stl` tulee sijoittaa `assets/` kansioon
- Koodi toimii mistä tahansa hakemistosta ajetessa polun resoluutiokaavion ansiosta
- `src/` kansio sisältää jaetut moduulit (move.py)
