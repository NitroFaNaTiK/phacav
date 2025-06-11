# file: tests/test_temperature_generator.py

import numpy as np
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from phacav.temperature_generator import calculate_equilibrium_temperature, generate_temperature_map

def test_calculate_equilibrium_temperature():
    L = 3.828e26  # Luminosité du Soleil (W)
    D = 1.496e11  # Distance Terre-Soleil (m)
    T = calculate_equilibrium_temperature(L, D)
    assert 250 < T < 300, "La température d'équilibre Terre doit être entre 250K et 300K."

def test_temperature_map_dimensions():
    temp_map = generate_temperature_map()
    assert temp_map.shape == (512, 1024), "La carte de température doit faire 512x1024."

def test_temperature_gradient():
    temp_map = generate_temperature_map(teq=255)
    assert temp_map[0, 0] < temp_map[256, 0], "Le pôle nord doit être plus froid que l'équateur."
    assert temp_map[-1, 0] < temp_map[256, 0], "Le pôle sud doit être plus froid que l'équateur."
