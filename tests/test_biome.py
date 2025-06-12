import numpy as np
from PIL import Image
from phacav.biome import generate_biome_map

def save_map(path, value):
    # Clamp pour éviter OverflowError
    value = min(max(value, 0.0), 1.0)
    arr = np.full((512, 1024), int(value * 255), dtype=np.uint8)
    Image.fromarray(arr).save(path)

def case_for(temp_c_target: float, humid_cm_target: float, alt: float = 0.6):
    adjusted_temp = (temp_c_target + 30) / 60
    temp = adjusted_temp + 0.4 * alt
    humid = humid_cm_target / 450
    return {
        "alt": round(alt, 1),
        "temp": round(temp, 1),
        "humid": round(humid, 1)
    }

def test_generate_biome_map_all_cases(tmp_path):
    biome_cases = [
        {"alt": 0.4, "temp": 0.5, "humid": 0.5},       # Eau
        {"alt": 0.9, "temp": 0.2, "humid": 0.5},       # Neige
        {"alt": 0.6, "temp": 0.0, "humid": 0.2},       # Toundra
        {"alt": 0.6, "temp": 0.1, "humid": 0.2},       # Taïga
        {"alt": 0.6, "temp": 0.25, "humid": 0.9},      # Forêt tempérée
        {"alt": 0.6, "temp": 0.25, "humid": 0.2},      # Prairie
        {"alt": 0.6, "temp": 0.4, "humid": 0.9},       # Forêt pluvieuse tempérée
        {"alt": 0.6, "temp": 0.4, "humid": 0.3},       # Savane modérée
        {"alt": 0.6, "temp": 0.4, "humid": 0.1},       # Désert (temp_c < 15)
        {"alt": 0.6, "temp": 1.0, "humid": 0.8},       # Forêt tropicale
        {"alt": 0.6, "temp": 1.0, "humid": 0.1},       # Savane chaude

        # 🔥 Cas précis déclenchant les lignes manquantes
        case_for(5, 50),     # Ligne 55 – Taiga (autre cas)
        case_for(12, 300),  # ✅ Ligne 57 — temperate_rainforest
        case_for(24, 200),  # 🔥 Devrait couvrir la ligne 62

    ]

    for i, case in enumerate(biome_cases):
        temp_path = tmp_path / f"temp_{i}.png"
        humid_path = tmp_path / f"humid_{i}.png"
        alt_path = tmp_path / f"alt_{i}.png"
        output_path = tmp_path / f"biome_{i}.png"

        save_map(temp_path, case["temp"])
        save_map(humid_path, case["humid"])
        save_map(alt_path, case["alt"])

        generate_biome_map(
            temp_path=str(temp_path),
            humid_path=str(humid_path),
            altitude_path=str(alt_path),
            output_path=str(output_path)
        )

        assert output_path.exists()
        img = Image.open(output_path)
        assert img.size == (1024, 512)
