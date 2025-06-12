# tests/test_generator.py

import os
import numpy as np
from PIL import Image
from phacav.generator import generate_altitude_map, generate_cloud_map

DATA_DIR = "data"


def test_generate_altitude_map():
    """Test basique de génération de la carte d'altitude"""
    img = generate_altitude_map()
    assert isinstance(img, Image.Image)
    path = os.path.join(DATA_DIR, "altitude_map.png")
    assert os.path.exists(path)


def test_generate_cloud_map_integration():
    """Test d'intégration réel : nécessite une altitude et humidité existantes"""
    # Crée des images factices d'entrée
    altitude_path = f"{DATA_DIR}/altitude_map.png"
    humidity_path = f"{DATA_DIR}/humidity_map.png"
    dummy_arr = (np.ones((512, 1024)) * 128).astype(np.uint8)

    os.makedirs(DATA_DIR, exist_ok=True)
    Image.fromarray(dummy_arr).save(altitude_path)
    Image.fromarray(dummy_arr).save(humidity_path)

    img = generate_cloud_map()
    assert isinstance(img, Image.Image)
    assert os.path.exists(os.path.join(DATA_DIR, "cloud_map.png"))
