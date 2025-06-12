# file: tests/test_atmosphere_generator.py

import numpy as np
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from phacav.atmosphere_generator import generate_wind_field

def test_wind_field_shape():
    wind = generate_wind_field()
    assert wind.shape == (512, 1024, 2), "Le champ de vent doit avoir la forme (512, 1024, 2)."

def test_wind_direction_symmetry():
    wind = generate_wind_field()
    north = wind[50, :, 0].mean()
    equator = wind[256, :, 0].mean()
    south = wind[-50, :, 0].mean()
    assert north > 0 and south < 0 and abs(equator) < 1e-3, "Direction des cellules : Hadley / Ferrel / Polaire"

def test_wind_intensity_range():
    wind = generate_wind_field()
    intensity = np.linalg.norm(wind, axis=2)
    assert np.all(intensity >= 0), "Les intensités doivent être positives"
    assert np.max(intensity) <= 1.0, "Intensité max ne doit pas dépasser 1.0"
