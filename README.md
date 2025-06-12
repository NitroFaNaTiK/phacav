# 🌍 PHACAV — Planète Habitable Au Climat Analogue Virtuel

PHACAV est un simulateur de planète habitable fondé sur des données réelles d’exoplanètes (notamment **TRAPPIST-1 e**) issues de la NASA.  
Il génère procéduralement une carte d’altitude, calcule la température, l’humidité, les vents zonaux et détermine les biomes à partir du diagramme de Whittaker. Le tout est visualisé en **2D interactive** et en **3D réaliste avec relief et textures interactives**.

---

## 🚀 Objectifs pédagogiques

- Approfondir les concepts de simulation procédurale
- Reproduire un pipeline scientifique complet (données → visualisation)
- Appliquer les principes d’ingénierie logicielle (modularité, tests, CI)
- Maîtriser la visualisation 2D/3D en Python

---

## 📌 Étapes principales (pipeline validé)

| Étape | Description | Statut |
|-------|-------------|--------|
| 1️⃣    | Récupération des données exoplanètes via API NASA | ✅ OK |
| 2️⃣    | Génération de la carte d’altitude procédurale | ✅ OK |
| 3️⃣    | Calcul de la température (zonal + effet d’altitude) | ✅ OK |
| 4️⃣    | Hydrosphère & humidité (zones maritimes, nuages) | ✅ OK |
| 5️⃣    | Simulation des vents zonaux | ✅ OK |
| 6️⃣    | Détermination des biomes (diagramme de Whittaker) | ✅ OK |
| 7️⃣    | Visualisation **2D interactive** avec `matplotlib` | ✅ OK |
| 8️⃣    | Rendu **3D interactif** avec `PyVista` + **GIF tournant** | ✅ OK |

---

## 🧪 Tests & Qualité

- 🔍 **Pylint ≥ 9.8/10** sur tout le projet (`poetry run pylint phacav`)
- 🧪 **Tests automatisés avec mocks** : 46 tests passants
- 📈 **Couverture 100%** sur **tous les fichiers** (`pytest --cov`)
- 🔬 **Plan de test** : tous les cas limites testés (fichiers manquants, événements souris, mocks graphiques…)

---

## 📷 Résultats visuels

| 🌍 Vue 3D interactive | 🌀 Vents zonaux | 🧊 Température | 🗺️ Biomes |
|-----------------------|----------------|----------------|-----------|
| ![](data/planet.gif)  | ![](data/wind_quiver_map.png) | ![](data/temp_texture.png) | ![](data/biome_map.png) |

---

## 🛠️ Stack & outils

- **Python** (≥ 3.11)
- Bibliothèques : `requests`, `pandas`, `numpy`, `PIL`, `pyvista`, `matplotlib`, `imageio`, `pytest`, `coverage`
- 🧪 Tests : `pytest`, `unittest.mock`
- 🔁 Animation 3D : `render_gif.py`
- 📦 Gestion : `poetry`
- 🧠 Patterns : `Builder`, `Modular Pipeline`, `Singleton`

---

## 📦 Installation

```bash
git clone https://gitlab.esiea.fr/rfernandez/phacav.git
cd phacav
poetry install
poetry shell
```

## ▶️ Lancement

```bash
python phacav/main.py  # simulation complète
```

Affichage 2D ou 3D selon saisie utilisateur.

```bash
python phacav/render_gif.py  # génère un GIF tournant
```

---

## 📁 Arborescence

```
phacav/
├── data/                # Toutes les cartes générées (température, vents, biomes…)
├── phacav/              # Code principal (climat, biome, rendu…)
│   ├── atmosphere.py
│   ├── biome.py
│   ├── climate.py
│   ├── data_retriever.py
│   ├── generator.py
│   ├── humidity.py
│   ├── hydro.py
│   ├── render.py
│   ├── render_gif.py
│   ├── utils.py
│   ├── visual2d.py
│   └── main.py
├── tests/               # Tous les tests automatiques (100% coverage)
├── livrables/           # UML, plan de test (PDF/PNG)
├── README.md
├── pyproject.toml
└── plan_de_test.md
```

---

## 🧠 Bonus réalisés

- ✅ Carte des biomes avec Whittaker
- ✅ Affichage 2D interactif en RGB
- ✅ Rendu 3D PyVista + overlay GIF
- ✅ Couverture de test 100% avec mocks

---

## 👤 Auteurs

Projet développé par **Roman Fernandez / Hind EL ALAMI IDRISSI**  
Encadrant : **M. Vanbutsele**  
École : **ESIEA Paris — S6 – PLU3032-I**  
📅 Juin 2025

---

## 📌 État du projet

- ✅ Tous les modules finalisés
- ✅ Tous les tests écrits (46) et vérifiés
- ✅ Toutes les cartes générées
- ✅ README + plan de test + UML
