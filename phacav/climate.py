"""
Étape 3 & 7 – Calcul zonal de la température et génération de la texture thermique
"""

import json
import os

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from PIL import Image

# Constantes physiques
STEFAN_BOLTZMANN = 5.67e-8
SOLAR_RADIUS    = 6.96e8
ALBEDO_DEFAULT  = 0.306
RESOLUTION      = 512
DISTANCE_M      = 0.0293 * 1.496e11  # 0.0293 AU en mètres
TEXTURE_WIDTH   = 1024


def load_planet_data(json_path: str, planet_name: str = "TRAPPIST-1 e") -> dict:
    """Charge les infos d'une planète depuis un fichier JSON."""
    with open(json_path, encoding="utf-8") as f:
        dataset = json.load(f)
    for entry in dataset:
        if entry["pl_name"] == planet_name:
            return entry
    raise ValueError(f"Planète {planet_name} introuvable.")


def compute_star_luminosity(temp_k: float, radius_solar: float) -> float:
    """Calcul de la luminosité L = 4πR²σT⁴."""
    radius_m = radius_solar * SOLAR_RADIUS
    return 4 * np.pi * radius_m**2 * STEFAN_BOLTZMANN * temp_k**4


def compute_global_temperature(
    luminosity_input: float,
    albedo: float,
    distance_m: float
) -> float:
    """Retourne la température globale Tglob selon la formule simplifiée."""
    numerator = luminosity_input * (1 - albedo)
    denominator = 16 * np.pi * STEFAN_BOLTZMANN * distance_m**2
    return (numerator / denominator) ** 0.25


def compute_zonal_profile(
    global_temp_input: float,
    resolution: int = RESOLUTION
) -> np.ndarray:
    """Retourne un profil 1D T(lat) = Tglob·cos²(lat)."""
    latitudes = np.linspace(-90, 90, resolution)
    return global_temp_input * (np.cos(np.radians(latitudes))) ** 2


def plot_latitudinal_temperature(
    latitudes: np.ndarray,
    zonal_profile_data: np.ndarray,
    output: str = "data/temp_latitude_curve.png"
):
    """Affiche et sauvegarde la courbe température vs latitude."""
    plt.figure(figsize=(10, 4))
    plt.plot(latitudes, zonal_profile_data, color="orange")
    plt.title("Température par latitude (modèle zonal)")
    plt.xlabel("Latitude (°)")
    plt.ylabel("Température (K)")
    plt.grid(True)
    plt.tight_layout()
    os.makedirs(os.path.dirname(output), exist_ok=True)
    plt.savefig(output)
    plt.close()
    print(f"✅ {output} générée")


def generate_thermal_texture(
    profile_local: np.ndarray,
    width: int = TEXTURE_WIDTH,
    output_path: str = "data/temp_texture.png"
):
    """
    Génère une texture thermique réaliste (width×RESOLUTION) à partir
    du profil zonal : pôles froids (bleu) → équateur chaud (rouge).
    """
    # normaliser en [0,1]
    norm = (profile_local - profile_local.min()) / (profile_local.max() - profile_local.min())
    cmap = cm.get_cmap("coolwarm")
    colors = (cmap(norm)[:, :3] * 255).astype(np.uint8)

    # répéter chaque ligne pour la largeur
    img_arr = np.repeat(colors[np.newaxis, :, :], width, axis=0).transpose(1, 0, 2)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    Image.fromarray(img_arr).save(output_path)
    print(f"✅ {output_path} générée")


if __name__ == "__main__":
    # 1) Lecture données
    planet = load_planet_data("data/trappist1_planets.json")

    t_star = planet["st_teff"]
    r_star = planet["st_rad"]

    # 2) Calcul physique
    print("🔆 Calcul de la luminosité de l’étoile")
    luminosity = compute_star_luminosity(t_star, r_star)

    print("🌍 Calcul de la température globale")
    global_temp = compute_global_temperature(luminosity, ALBEDO_DEFAULT, DISTANCE_M)
    print(f"🌡️  Tglob ≈ {global_temp:.2f} K")

    # 3) Profil zonal
    print("🌐 Calcul du profil de latitude")
    zonal_profile = compute_zonal_profile(global_temp)

    # 4) Courbe 2D
    print("🖼️ Génération de la courbe température vs latitude")
    plot_latitudinal_temperature(np.linspace(-90, 90, RESOLUTION), zonal_profile)

    # 5) Texture plate
    print("🌈 Génération de la texture thermique plate")
    generate_thermal_texture(zonal_profile)
