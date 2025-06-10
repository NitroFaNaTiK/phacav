
# 🌍 PHACAV — Planète Habitable Au Climat Analogue Virtuel

PHACAV est un simulateur de planète habitable basé sur des données réelles d’exoplanètes (TRAPPIST-1 e, f, g) issues de l'API de la NASA.  
Il génère une carte de température, modélise une atmosphère simplifiée (vents), puis affiche une planète 3D avec relief et textures.

## 🧩 Modules réalisés (étapes impaires)

- ✅ **Étape 1** : Récupération des données TRAPPIST-1 (via API NASA)
- ✅ **Étape 3** : Calcul de la température globale + profil latitudinal
- ✅ **Étape 5** : Génération de la carte des vents (modèle zonal)
- ✅ **Étape 7** : Rendu 3D réaliste (PyVista) avec texture, relief, vent

## 🛠️ Technologies utilisées

- `Python`, `requests`, `pandas`, `numpy`, `matplotlib`, `PIL`, `pyvista`
- 📦 Environnement virtuel géré avec `poetry`
- ✅ Design patterns : **Builder** (construction par étapes), **Singleton** (accès centralisé aux données)

## 📦 Installation

1. Cloner le dépôt :
```bash
git clone https://gitlab.esiea.fr/<utilisateur>/phacav.git
cd phacav
```

2. Installer les dépendances avec Poetry :
```bash
poetry install
poetry shell
```

3. Lancer la simulation :
```bash
python phacav/main.py
```

## 📁 Structure du projet

```
phacav/
├── data/                    # Images générées (température, vents, etc.)
├── livrables/               # Diagrammes et plan de test
├── phacav/                  # Code principal
│   ├── main.py              # Orchestration des étapes
│   ├── climate.py           # Étape 3
│   ├── atmosphere.py        # Étape 5
│   ├── render.py            # Étape 7
├── src/
│   └── data_retriever.py    # Étape 1
├── README.md
├── pyproject.toml
└── plan_de_test.md
```

## ✅ Fonctionnalités validées

| Étape | Fonction | Statut |
|-------|----------|--------|
| 1     | Données API NASA | ✅ OK |
| 3     | Température zonale | ✅ OK |
| 5     | Vents & quiver map | ✅ OK |
| 7     | Rendu 3D interactif | ✅ OK |

## 🧪 Tests

- `plan_de_test.md` détaille tous les tests prévus
- 2 tests automatiques à intégrer dans GitLab CI avec `pytest`

## 📷 Résultat visuel

![exemple rendu](data/temp_texture.png)

## 👤 Auteurs

Projet réalisé par **Roman Fernandez**  
Encadrant : **M. Vanbutsele** – ESIEA Paris – Juin 2025

---
