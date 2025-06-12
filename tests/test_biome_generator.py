# file: tests/test_biome_generator.py

import numpy as np
import pytest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from phacav.biome_generator import classify_biome, generate_biome_map, biome_labels

def test_classify_biome_logic():
    assert classify_biome(0.9, 0.9) == 5
    assert classify_biome(0.9, 0.5) == 4
    assert classify_biome(0.9, 0.1) == 3
    assert classify_biome(0.5, 0.6) == 2
    assert classify_biome(0.5, 0.2) == 1
    assert classify_biome(0.1, 0.2) == 0

def test_biome_map_shape():
    temp = np.random.rand(256, 512)
    hum = np.random.rand(256, 512)
    biome = generate_biome_map(temp, hum)
    assert biome.shape == temp.shape

def test_biome_map_values():
    temp = np.array([[0.95, 0.95], [0.1, 0.1]])
    hum = np.array([[0.95, 0.1], [0.95, 0.1]])
    biome = generate_biome_map(temp, hum)
    expected = np.array([
        [biome_labels[5], biome_labels[3]],
        [biome_labels[0], biome_labels[0]]
    ])
    predicted = np.vectorize(biome_labels.get)(biome)
    assert (predicted == expected).all(), "Les valeurs de biomes générées ne correspondent pas aux attentes."
