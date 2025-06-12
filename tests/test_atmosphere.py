import numpy as np
from phacav.atmosphere import simulate_convection_field, export_quiver_map


def test_simulate_convection_field_shape():
    u, v, speed = simulate_convection_field()
    assert u.shape == (512, 1024)
    assert v.shape == (512, 1024)
    assert speed.shape == (512, 1024)
    assert np.all(speed >= 0.0)
    assert np.all(speed <= 2.0)


def test_export_quiver_map(tmp_path):
    u, v, _ = simulate_convection_field()
    output_path = tmp_path / "wind_quiver_map.png"
    export_quiver_map(u, v, output=str(output_path))
    assert output_path.exists()
    assert output_path.stat().st_size > 0


def test_export_quiver_map_creates_directory(tmp_path):
    u, v, _ = simulate_convection_field()
    subdir = tmp_path / "subdir"
    output_path = subdir / "wind_map.png"
    export_quiver_map(u, v, step=64, output=str(output_path))
    assert output_path.exists()
