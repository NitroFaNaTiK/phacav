
# 🧱 Design Patterns utilisés – Projet PHACAV

Ce document décrit les principaux **Design Patterns** appliqués dans le projet **PHACAV**. L’objectif est de garantir une structure de code propre, modulaire, maintenable et évolutive.

---

## 📦 1. **Modular Pipeline Pattern**

### 📌 Objectif
Organiser le projet en **étapes indépendantes** et **enchaînables** du pipeline de génération de planète.

### 💡 Implémentation
Chaque fonction du fichier `main.py` correspond à une **étape logique** :
- `step1_retrieve()`, `step2_generate_maps()`, ..., `step7_render()`.

Cela permet :
- de tester chaque étape indépendamment,
- de rejouer une seule étape sans relancer tout le programme,
- de séparer les responsabilités.

### ✅ Avantages
- Lisibilité
- Facilité de débogage
- Réutilisabilité des étapes dans d’autres projets

---

## 🏗️ 2. **Builder Pattern (construit la planète)**

### 📌 Objectif
Construire progressivement une planète virtuelle avec plusieurs sous-étapes (altitude → humidité → température → biomes).

### 💡 Implémentation
La génération de la planète suit une **construction par étapes** :
- `generate_altitude_map()`
- `generate_humidity_map()`
- `compute_global_temperature()`
- `simulate_convection_field()`
- `generate_biome_map()`

Chaque étape enrichit l’état de la planète, comme dans un **builder fluide**.

> ⚙️ On aurait pu aller plus loin avec une classe `PlanetBuilder`, mais le pattern est déjà appliqué fonctionnellement.

---

## 🔒 3. **Singleton (pour le logger)**

### 📌 Objectif
Assurer que le **logger** soit **unique et partagé** dans tout le projet.

### 💡 Implémentation
Le logger est défini une seule fois dans `main.py` :
```python
logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)
```
Ce logger est ensuite utilisé dans tous les modules, garantissant :
- une configuration centralisée,
- une cohérence dans les logs.

---

## 🪟 4. **MVC simplifié (Visualisation)**

### 📌 Objectif
Séparer :
- **les données (Model)** : température, altitude, biomes...
- **la logique de traitement (Controller)** : `climate.py`, `biome.py`, etc.
- **l’affichage (View)** : `render.py`, `visual2d.py`, `render_gif.py`

### 💡 Implémentation
Exemples :
- `biome.py` calcule une image (`Model`)
- `render.py` l’affiche sur une sphère 3D (`View`)
- `main.py` orchestre les appels (`Controller`)

---

## 📐 5. **Facade (simplification via `main.py`)**

### 📌 Objectif
Fournir une **interface unique** pour exécuter tout le projet, sans exposer la complexité interne.

### 💡 Implémentation
L’utilisateur n’a qu’à appeler :
```bash
python phacav/main.py
```
Et tout le pipeline s’exécute proprement sans qu’il ait à connaître les modules internes.

---

## ✅ Résumé des Patterns

| Pattern              | Modules concernés                 | Rôle principal                       |
|----------------------|-----------------------------------|--------------------------------------|
| Modular Pipeline     | `main.py`                         | Pipeline clair et séquencé           |
| Builder              | `generator.py`, `climate.py`      | Construction étape par étape         |
| Singleton            | `main.py`, tous les modules       | Logger unique                        |
| MVC (simplifié)      | `biome.py`, `render.py`           | Séparation modèle / vue / contrôle   |
| Facade               | `main.py`                         | Point d’entrée unique                |

---

## 💬 Conclusion

Les Design Patterns appliqués dans PHACAV ont permis :
- une **structuration claire** du code,
- une **facilité de test et de maintenance**,
- une **lisibilité renforcée** pour chaque étape du projet.

---
