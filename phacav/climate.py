"""
climate.py – Modélisation du climat d’une planète à partir de ses données stellaires.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from PIL import Image

# Constantes physiques
ALBEDO_DEFAULT = 0.306
DISTANCE_M = 0.0293 * 1.496e11  # distance moyenne TRAPPIST-1e (ua → m)
HEIGHT = 512
WIDTH = 1024
RESOLUTION = 512
STEFAN_BOLTZMANN = 5.67e-8
SOLAR_RADIUS = 6.96e8


def compute_star_luminosity(temp_k: float, radius_solar: float) -> float:
    """Calcule la luminosité stellaire en watts."""
    radius_m = radius_solar * SOLAR_RADIUS
    return 4 * np.pi * radius_m**2 * STEFAN_BOLTZMANN * temp_k**4


def compute_global_temperature(
    luminosity_watt: float,
    albedo: float = ALBEDO_DEFAULT,
    distance_m: float = DISTANCE_M
) -> float:
    """Calcule la température globale moyenne de la planète (en Kelvin)."""
    numerator = luminosity_watt * (1 - albedo)
    denominator = 16 * np.pi * STEFAN_BOLTZMANN * distance_m**2
    return (numerator / denominator) ** 0.25


def compute_zonal_profile(global_temp: float, resolution: int = RESOLUTION) -> np.ndarray:
    """
    Génère un profil zonal de température en fonction de la latitude.
    La température maximale est à l'équateur, minimale aux pôles.
    """
    latitudes = np.linspace(-90, 90, resolution)
    return global_temp * (np.cos(np.radians(latitudes))) ** 2


def plot_latitudinal_temperature(latitudes: np.ndarray, temps: np.ndarray):
    """Trace la courbe de température en fonction de la latitude."""
    plt.figure(figsize=(8, 4))
    plt.plot(latitudes, temps, label="Profil thermique")
    plt.xlabel("Latitude (°)")
    plt.ylabel("Température (K)")
    plt.title("Profil thermique latitudinal")
    plt.grid(True)
    plt.legend()
    plt.savefig("data/temp_latitude_curve.png")
    plt.close()
    print("✅ data/temp_latitude_curve.png générée")


def generate_thermal_texture(
    temps: np.ndarray,
    width: int = WIDTH,
    output_path: str = "data/temp_texture.png"
):
    """Génère une texture thermique 2D à partir du profil zonal (vertical)"""
    norm = (temps - temps.min()) / (temps.max() - temps.min())
    cmap = cm.get_cmap("inferno")
    colors = (cmap(norm)[:, :3] * 255).astype(np.uint8)
    texture = np.repeat(colors[np.newaxis, :, :], width, axis=0).transpose(1, 0, 2)
    Image.fromarray(texture).save(output_path)
    print(f"✅ {output_path} générée")
