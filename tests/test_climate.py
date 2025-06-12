import os
import numpy as np
import matplotlib
from phacav.climate import (
    compute_star_luminosity,
    compute_global_temperature,
    compute_zonal_profile,
    plot_latitudinal_temperature,
    generate_thermal_texture
)
matplotlib.use("Agg")

def test_compute_star_luminosity():
    luminosity = compute_star_luminosity(temp_k=2550, radius_solar=0.12)
    assert isinstance(luminosity, float)
    assert luminosity > 0


def test_compute_global_temperature():
    temp = compute_global_temperature(luminosity_watt=1e25)
    assert isinstance(temp, float)
    assert 0 < temp < 1000


def test_compute_zonal_profile():
    profile = compute_zonal_profile(global_temp=300.0, resolution=5)
    assert isinstance(profile, np.ndarray)
    assert profile.shape == (5,)
    assert np.isclose(profile[2], 300.0)  # max à l'équateur


def test_plot_latitudinal_temperature():
    lat = np.linspace(-90, 90, 10)
    temps = np.linspace(200, 300, 10)
    os.makedirs("data", exist_ok=True)
    plot_latitudinal_temperature(lat, temps)
    assert os.path.exists("data/temp_latitude_curve.png")


def test_generate_thermal_texture():
    temps = np.linspace(200, 300, 10)
    os.makedirs("data", exist_ok=True)
    generate_thermal_texture(temps, width=5, output_path="data/temp_test_texture.png")
    assert os.path.exists("data/temp_test_texture.png")
