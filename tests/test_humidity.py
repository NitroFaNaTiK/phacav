import os
import numpy as np
from PIL import Image
from phacav.humidity import generate_humidity_map

DATA_DIR = "data"

def test_generate_humidity_map_integration():
    """Test d'intégration réel avec une altitude réelle (image factice)"""
    path = os.path.join(DATA_DIR, "altitude_map.png")
    dummy_array = (np.ones((512, 1024)) * 128).astype(np.uint8)  # altitude moyenne

    os.makedirs(DATA_DIR, exist_ok=True)
    Image.fromarray(dummy_array, mode="L").save(path)

    result = generate_humidity_map()
    assert isinstance(result, Image.Image)
    assert os.path.exists(os.path.join(DATA_DIR, "humidity_map.png"))
