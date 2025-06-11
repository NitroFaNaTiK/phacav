# file: tests/test_terrain_generator.py

import numpy as np
import sys
import os

# Ajouter le dossier parent au path pour importer phacav
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from phacav.terrain_generator import generate_altitude_map

def test_altitude_map_shape():
    altitude = generate_altitude_map()
    assert altitude.shape == (512, 1024), "La forme de la carte doit être 512x1024."

def test_altitude_map_range():
    altitude = generate_altitude_map()
    assert np.min(altitude) >= 0.0, "Les valeurs doivent être ≥ 0."
    assert np.max(altitude) <= 1.0, "Les valeurs doivent être ≤ 1."

def test_altitude_map_horizontal_wrap():
    altitude = generate_altitude_map()
    # Comparer le bord gauche et le bord droit
    left_edge = altitude[:, 0]
    right_edge = altitude[:, -1]
    diff = np.abs(left_edge - right_edge)
    assert np.all(diff < 0.05), "Les bords gauche et droit doivent être similaires (projection cyclique)."
