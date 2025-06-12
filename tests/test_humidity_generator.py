# file: tests/test_humidity_generator.py

import numpy as np
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from phacav.humidity_generator import generate_humidity_map


def test_humidity_shape():
    altitude = np.random.rand(512, 1024)
    temperature = np.random.rand(512, 1024) * 300
    wind = np.random.rand(512, 1024, 3)
    humidity = generate_humidity_map(altitude, temperature, wind)
    assert humidity.shape == (512, 1024), "La carte d'humidité doit avoir la forme (512, 1024)."


def test_humidity_range():
    altitude = np.random.rand(512, 1024)
    temperature = np.random.rand(512, 1024) * 300
    wind = np.random.rand(512, 1024, 3)
    humidity = generate_humidity_map(altitude, temperature, wind)
    assert np.all((humidity >= 0) & (humidity <= 1)), "L'humidité doit être entre 0 et 1."


def test_humidity_variation():
    altitude_low = np.ones((512, 1024)) * 0.1
    altitude_high = np.ones((512, 1024)) * 0.9

    temperature = np.linspace(270, 300, 512).reshape(-1, 1) * np.ones((1, 1024))
    wind = np.zeros((512, 1024, 3))

    humidity_low = generate_humidity_map(altitude_low, temperature, wind)
    humidity_high = generate_humidity_map(altitude_high, temperature, wind)

    assert np.nanmean(humidity_low) > np.nanmean(humidity_high), \
        f"Altitude basse doit générer plus d'humidité. Got: low={np.nanmean(humidity_low):.4f}, high={np.nanmean(humidity_high):.4f}"
