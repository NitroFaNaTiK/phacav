"""
Étape 5 – Simulation atmosphérique (vents, cellules de convection)
Génère une carte vectorielle des vents (quiver) à partir d'un modèle zonal.
"""

import json
import numpy as np
import matplotlib.pyplot as plt

# Dimensions de la carte
WIDTH = 1024
HEIGHT = 512
JSON_PATH = "data/trappist1_planets.json"

def load_planet_data(json_path: str, planet_name: str = "TRAPPIST-1 e") -> dict:
    """Charge les données d'une planète depuis un fichier JSON."""
    with open(json_path, encoding="utf-8") as f:
        dataset = json.load(f)
    for entry in dataset:
        if entry["pl_name"] == planet_name:
            return entry
    raise ValueError(f"Planète {planet_name} introuvable.")


def compute_global_temperature(temp_k: float, radius_solar: float) -> float:
    """Calcule la température globale moyenne de la planète."""
    sigma = 5.67e-8
    radius_m = radius_solar * 6.96e8
    luminosity = 4 * np.pi * radius_m**2 * sigma * temp_k**4
    albedo = 0.306
    distance_m = 0.0293 * 1.496e11
    return (luminosity * (1 - albedo) / (16 * np.pi * sigma * distance_m**2))**0.25


def compute_zonal_wind_field(height: int = HEIGHT) -> tuple[np.ndarray, np.ndarray]:
    """Retourne deux matrices u_field, v_field des composantes zonales du vent."""
    latitudes = np.linspace(90, -90, height)
    u_field = np.zeros((height, 1))
    v_field = np.zeros((height, 1))

    for idx, lat in enumerate(latitudes):
        if -30 <= lat <= 30:
            direction = 1.0
        elif -60 <= lat < -30 or 30 < lat <= 60:
            direction = -1.0
        else:
            direction = 1.0
        intensity = np.cos(np.radians(abs(lat)))**2
        u_field[idx, 0] = direction * intensity
        v_field[idx, 0] = 0.0

    u_full = np.repeat(u_field, WIDTH, axis=1)
    v_full = np.repeat(v_field, WIDTH, axis=1)
    return u_full, v_full

def export_quiver_map(
    u_field: np.ndarray,
    v_field: np.ndarray,
    step: int = 16,
    output: str = "data/wind_quiver_map.png"
):
    """Trace un quiver (flèches) et enregistre l'image sans axes."""
    fig = plt.figure(frameon=False, figsize=(WIDTH/100, HEIGHT/100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1], frameon=False)
    ax.set_xlim(0, WIDTH)
    ax.set_ylim(0, HEIGHT)
    ax.axis("off")

    x_grid, y_grid = np.meshgrid(
        np.linspace(0, WIDTH, WIDTH)[::step],
        np.linspace(0, HEIGHT, HEIGHT)[::step]
    )
    u_subsample = u_field[::step, ::step]
    v_subsample = v_field[::step, ::step]

    ax.quiver(
        x_grid, y_grid, u_subsample, -v_subsample,
        angles="xy", scale_units="xy", scale=1.5,
        width=0.003, headwidth=3, headlength=4, color="navy"
    )
    ax.invert_yaxis()
    fig.savefig(output, dpi=100)
    plt.close(fig)
    print(f"✅ {output} généré")

if __name__ == "__main__":
    print("💨 Génération de la carte des vents vectorielle")
    planet = load_planet_data(JSON_PATH)
    global_temp = compute_global_temperature(planet["st_teff"], planet["st_rad"])
    u_matrix, v_matrix = compute_zonal_wind_field()
    export_quiver_map(u_matrix, v_matrix)
