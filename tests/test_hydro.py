import numpy as np
from PIL import Image
from phacav.hydro import compute_hydrosphere_map

def test_compute_hydrosphere_map(tmp_path):
    # Création d'une fausse carte d'altitude 512x1024
    altitude = np.zeros((512, 1024), dtype=np.uint8)
    altitude[:256] = 128   # moitié haute = 0.5 (au-dessus ou égal)
    altitude[256:] = 64    # moitié basse = 0.25 (en dessous)

    altitude_path = tmp_path / "altitude_map.png"
    Image.fromarray(altitude, mode="L").save(altitude_path)

    output_path = tmp_path / "hydro_map.png"

    result = compute_hydrosphere_map(
        altitude_path=str(altitude_path),
        sea_level=0.5,
        output_path=str(output_path)
    )

    assert output_path.exists()
    assert isinstance(result, Image.Image)
    assert result.size == (1024, 512)

    # Vérifie que les valeurs sont bien 0 (terre) ou 255 (eau)
    result_array = np.array(result)
    assert set(np.unique(result_array)).issubset({0, 255})

    # Vérifie : haut (>= 0.5) doit être 0, bas (< 0.5) doit être 255
    assert result_array[100, 100] == 0    # Terre
    assert result_array[400, 100] == 255  # Eau
