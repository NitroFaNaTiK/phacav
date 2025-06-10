
# ✅ Plan de test initial – Projet PHACAV

> 📄 Fichier : `plan_de_test.md`

## 🎯 Objectif
Tester les étapes **impaires** réalisées (1, 3, 5, 7) via des cas de test simples et automatisables avec `pytest`.

---

## 🔹 Étape 1 – Récupération des données (`api.py`)

| Test ID | Fonction testée             | Description                              | Entrée simulée         | Sortie attendue                        | Critère de succès                                     |
|---------|-----------------------------|------------------------------------------|--------------------------|----------------------------------------|--------------------------------------------------------|
| T1.1    | `fetch_planet_data()`       | Récupère les données des planètes        | Appel API ou fichier JSON | Dictionnaire ou DataFrame              | Les champs `pl_name`, `pl_masse`, `st_teff` sont présents |
| T1.2    | `fetch_star_data()`         | Récupère les données des étoiles         | Appel API ou fichier JSON | Dictionnaire ou DataFrame              | Les champs `hostname`, `st_mass`, `st_lum` sont présents |

---

## 🔹 Étape 3 – Calcul de température (`climate.py`)

| Test ID | Fonction testée             | Description                              | Entrée simulée           | Sortie attendue                        | Critère de succès                                   |
|---------|-----------------------------|------------------------------------------|----------------------------|----------------------------------------|------------------------------------------------------|
| T3.1    | `compute_temperature_map()` | Calcule la température par latitude      | Latitude + paramètres orbite | Tableau ou image                       | Température décroît avec la latitude                 |
| T3.2    | `calculate_latitudinal_model()` | Modèle zonal                             | Latitudes 0 à 90°          | Gradient de température                | Max à l’équateur, min aux pôles                     |

---

## 🔹 Étape 5 – Simulation atmosphérique (`atmosphere.py`)

| Test ID | Fonction testée             | Description                              | Entrée simulée             | Sortie attendue                        | Critère de succès                                         |
|---------|-----------------------------|------------------------------------------|------------------------------|----------------------------------------|----------------------------------------------------------|
| T5.1    | `simulate_wind_patterns()`  | Crée le champ vectoriel des vents        | Matrice de pression/température | Image RGB                              | Carte cohérente avec directions zonales                  |
| T5.2    | `compute_convection_cells()`| Calcule cellules Hadley/Ferrel/Polaire   | Latitude + altitude            | Liste de zones                         | 3 zones par hémisphère : Hadley, Ferrel, Polaire        |

---

## 🔹 Étape 7 – Visualisation (`render.py`)

| Test ID | Fonction testée             | Description                              | Entrée simulée                      | Sortie attendue                | Critère de succès                               |
|---------|-----------------------------|------------------------------------------|--------------------------------------|--------------------------------|--------------------------------------------------|
| T7.1    | `render_2D()`               | Rendu carte PNG                          | Altitude + température + biomes      | Fichier `.png`                 | Image valide générée, lisible                   |
| T7.2    | `render_3D()`               | Sphère 3D (PyVista ou autre)             | Altitude + température + vents       | Objet 3D                        | Rendu fidèle aux données, pas d’erreurs runtime |

---

## 🛠️ Outils proposés pour la suite

- `pytest` pour automatiser les tests
- `mock` pour simuler l’API NASA
- `numpy.testing` pour valider les tableaux générés
- `matplotlib.pyplot.imsave()` pour valider les rendus image
