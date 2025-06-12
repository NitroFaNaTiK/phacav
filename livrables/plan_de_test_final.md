### 🧪 Plan de tests adapté (final)

Après les développements et ajustements, le plan de test final garantit la validation fonctionnelle de chaque module, ainsi qu'une couverture de code maximale.

| Module                  | Fonction testée                          | Type de test        | Méthode utilisée                | Résultat attendu                                  |
|-------------------------|------------------------------------------|----------------------|----------------------------------|---------------------------------------------------|
| `data_retriever.py`     | Récupération API                         | Unitaire + Mocking   | `unittest.mock`, `pytest`        | Réponse JSON valide, fichier créé                |
| `generator.py`          | Cartes bruitées                          | Intégration          | Vérif dimensions et valeurs      | Images valides (512x1024), valeurs ∈ [0, 255]    |
| `humidity.py`           | Inversion altitude/temp -> humidité      | Unitaire             | Fixtures + vérif logique         | Humidité cohérente : plus chaude = plus sèche    |
| `hydro.py`              | Seuil eau/terre                          | Seuil (float)        | `np.where()` vérifié             | Zones sous 0.5 → 255 (eau), sinon 0              |
| `climate.py`            | Calcul thermique                         | Formules scientifiques| Vérif formules                  | Données conformes aux attentes physiques         |
| `biome.py`              | Classification Whittaker                 | Branches multiples   | Tests par cas limites            | Chaque biome bien classifié                      |
| `atmosphere.py`         | Vents et convection                      | Simulation           | Shape + valeur typique           | Champs u,v cohérents                             |
| `render.py`             | Bouton toggle texture                    | Comportement interactif| Mocking des callbacks            | Texture ON/OFF bien alternée                     |
| `render_gif.py`         | Génération de GIF                        | Performance / logique| Limite d'images + mock           | GIF généré sans crash                            |
| `main.py`               | Pipeline complet                         | Intégration          | `pytest` + mocks partiels        | Tous les fichiers intermédiaires présents        |

🧩 Couverture : `pytest --cov=phacav` > **100%**, toutes les branches critiques sont testées.


### 🧾 Découpage en Issues / Tickets

Le projet PHACAV a été structuré en 8 grands tickets GitLab, correspondant aux étapes du pipeline + tests & docs.

```mermaid
graph TD
    A[Récupération des données (API)] --> B[Génération Altitude + Nuages]
    B --> C[Carte d'humidité]
    C --> D[Carte binaire Terre/Mer]
    D --> E[Calcul température globale]
    E --> F[Simulation vents (convection)]
    F --> G[Biomes (Whittaker)]
    G --> H[Rendu 3D interactif + GIF animé]
    H --> I[Tests unitaires + couverture]

    subgraph Issues GitLab
        A
        B
        C
        D
        E
        F
        G
        H
        I
    end
