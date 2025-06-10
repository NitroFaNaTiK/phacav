"""
Étape 7 – Rendu 3D avec PyVista
Affiche une sphère avec :
- texture thermique
- relief basé sur la map d'altitude
- nuages en overlay (optionnel)
- carte des vents en overlay secondaire (optionnel)
"""

import pyvista as pv
from PIL import Image
import numpy as np


def load_texture(path: str) -> pv.Texture:
    """Charge une image comme texture PyVista"""
    return pv.read_texture(path)


def generate_elevation_from_grayscale(
    path: str,
    scale: float = 0.01,
    target_points: int = 64082
) -> np.ndarray:
    """Crée un vecteur d'altitude adapté à la sphère"""
    img = Image.open(path).convert("L")
    resized = img.resize((1, target_points))
    array = np.asarray(resized).astype(np.float32).flatten() / 255.0
    return array * scale


def apply_texture_with_relief(
    temp_path: str,
    altitude_path: str,
    cloud_path: str = None,
    wind_path: str = None
) -> None:
    """Affiche une sphère avec texture + relief + nuages + vents"""
    print("🌍 Création de la sphère principale...")
    sphere = pv.Sphere(radius=1.0, theta_resolution=360, phi_resolution=180)
    sphere.texture_map_to_sphere(inplace=True)

    # Charger la texture thermique
    tex_therm = load_texture(temp_path)

    # Relief
    print("⛰ Application du relief...")
    altitudes = generate_elevation_from_grayscale(
        altitude_path, target_points=sphere.n_points
    )
    sphere.points += sphere.point_normals * altitudes[:, np.newaxis]

    plotter = pv.Plotter()
    plotter.add_text("Température + Relief + Vents", font_size=12)
    plotter.add_mesh(sphere, texture=tex_therm)

    # Nuages
    if cloud_path:
        print("☁️ Ajout des nuages...")
        cloud_tex = load_texture(cloud_path)
        clouds = pv.Sphere(radius=1.01, theta_resolution=360, phi_resolution=180)
        clouds.texture_map_to_sphere(inplace=True)
        plotter.add_mesh(clouds, texture=cloud_tex, opacity=0.3)

    # Vents
    if wind_path:
        print("💨 Ajout de la carte des vents...")
        wind_tex = load_texture(wind_path)
        wind_sphere = pv.Sphere(radius=1.02, theta_resolution=360, phi_resolution=180)
        wind_sphere.texture_map_to_sphere(inplace=True)
        plotter.add_mesh(wind_sphere, texture=wind_tex, opacity=0.4)

    print("👁 Affichage...")
    plotter.show()


if __name__ == "__main__":
    apply_texture_with_relief(
        temp_path="data/temp_texture.png",
        altitude_path="data/altitude_map.png",
        cloud_path="data/cloud_map.png",
        wind_path="data/wind_quiver_map.png"
    )
