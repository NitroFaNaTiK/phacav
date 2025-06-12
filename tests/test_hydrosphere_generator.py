# file: tests/test_hydrosphere_generator.py

import numpy as np
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from phacav.hydrosphere_generator import generate_water_mask

def test_water_mask_shape():
    altitude = np.random.rand(512, 1024)
    mask = generate_water_mask(altitude, sea_level=0.5)
    assert mask.shape == altitude.shape, "Le masque d'eau doit avoir la même forme que l'altitude."

def test_water_mask_type():
    altitude = np.random.rand(512, 1024)
    mask = generate_water_mask(altitude)
    assert mask.dtype == bool, "Le masque d'eau doit être un tableau booléen."

def test_water_mask_logic():
    altitude = np.array([[0.2, 0.6], [0.4, 0.8]])
    mask = generate_water_mask(altitude, sea_level=0.5)
    expected = np.array([[True, False], [True, False]])
    assert np.array_equal(mask, expected), "Le masque d'eau ne correspond pas au seuil donné."
