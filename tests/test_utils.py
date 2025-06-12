import json
from pathlib import Path
import numpy as np
import pytest
import pyvista as pv

from phacav.utils import load_planet_data, generate_deformed_sphere


@pytest.fixture
def fake_planet_file(tmp_path: Path):
    data = [
        {"pl_name": "TRAPPIST-1 e", "st_teff": 2550, "st_rad": 0.12},
        {"pl_name": "TRAPPIST-1 f", "st_teff": 2600, "st_rad": 0.13}
    ]
    file_path = tmp_path / "planets.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return file_path


def test_load_planet_data_valid(fake_planet_file):  # pylint: disable=redefined-outer-name
    result = load_planet_data(str(fake_planet_file), "TRAPPIST-1 e")
    assert result["pl_name"] == "TRAPPIST-1 e"
    assert "st_teff" in result


def test_load_planet_data_invalid(fake_planet_file):  # pylint: disable=redefined-outer-name
    with pytest.raises(ValueError, match="Planète"):
        load_planet_data(str(fake_planet_file), "Unknown Planet")


def test_generate_deformed_sphere_shape():
    altitudes = np.random.rand(32, 64)
    mesh = generate_deformed_sphere(altitudes, scale=0.1)
    assert isinstance(mesh, pv.PolyData)
    assert mesh.n_points > 0
