
# 🌍 PHACAV — Planète Habitable Au Climat Analogue Virtuel

PHACAV est un simulateur de planète habitable fondé sur des données réelles d’exoplanètes (notamment **TRAPPIST-1 e**) issues de la NASA.  
Il génère procéduralement une carte d’altitude, calcule la température, l’humidité, les vents zonaux et détermine les biomes à partir du diagramme de Whittaker. Le tout est visualisé en **3D réaliste avec relief et textures interactives**.

---

## 🚀 Objectifs pédagogiques

- Approfondir les concepts de simulation procédurale
- Reproduire un pipeline scientifique complet (données → visualisation)
- Appliquer les principes d’ingénierie logicielle (modularité, tests, CI)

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
| 7️⃣    | Rendu 3D interactif + GIF tournant | ✅ OK |

---

## 🧪 Tests & Qualité

- 🔍 **Pylint ≥ 9.8/10** sur tout le projet (`poetry run pylint phacav`)
- ✅ **Plan de test détaillé** : `plan_de_test.md`
- 🧪 **Tests automatiques** via `pytest` à venir dans `tests/`
- 📈 Couverture prévue avec `coverage`

---

## 📷 Résultats visuels

| 🌍 Vue 3D interactive | 🌀 Vents zonaux | 🧊 Température | 🗺️ Biomes |
|-----------------------|----------------|----------------|-----------|
| ![](data/planet.gif)  | ![](data/wind_map.png) | ![](data/temp_texture.png) | ![](data/biome_map.png) |

---

## 🛠️ Stack & outils

- **Python** (3.11) · `requests`, `pandas`, `numpy`, `PIL`, `pyvista`, `matplotlib`, `imageio`
- 🧪 `pytest` + `coverage`
- 🐍 **Poetry** pour la gestion de l’environnement
- ✅ Design patterns : `Builder`, `Singleton`, `Modular Pipeline`

---

## 📦 Installation

1. Cloner le dépôt :
```bash
git clone https://gitlab.esiea.fr/<utilisateur>/phacav.git
cd phacav
```

2. Installer les dépendances :
```bash
poetry install
poetry shell
```

3. Lancer la simulation :
```bash
python phacav/main.py
```

4. Générer le GIF tournant :
```bash
python phacav/render_gif.py
```

---

## 📁 Arborescence

```
phacav/
├── data/                # Toutes les cartes générées
├── phacav/              # Code principal (climat, biome, rendu…)
├── src/                 # Récupération des données NASA (API)
├── tests/               # Dossiers de tests automatiques (à compléter)
├── livrables/           # Diagramme UML + Plan de test
├── README.md
├── pyproject.toml
└── plan_de_test.md
```

---

## 📈 Suivi du projet

- [x] Toutes les étapes implémentées avec modularité
- [x] Tests manuels documentés
- [ ] Tests automatiques en cours
- [x] UML conforme
- [ ] Issues GitLab en cours de création
- [x] Couverture visuelle complète

---

## 👤 Auteurs

Projet développé par **Roman Fernandez**  
Encadrant : **M. Vanbutsele**  
École : **ESIEA Paris — S6 – PLU3032-I**  
📅 Juin 2025

---

## 🧠 Bonus envisagés

- [x] Carte des biomes avec Whittaker
- [x] GIF animé de la planète en rotation
- [ ] Animation interactive (bientôt)
