"""
Étape 7 – Rendu 3D avec PyVista
Affiche une sphère avec :
- texture thermique
- relief basé sur une map d'altitude
- overlay de nuages (optionnel)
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
    cloud_path: str = None
) -> None:
    """Affiche une sphère avec texture + relief + nuages"""
    print("🌍 Création de la sphère...")
    sphere = pv.Sphere(radius=1.0, theta_resolution=360, phi_resolution=180)
    sphere.texture_map_to_sphere(inplace=True)

    tex = load_texture(temp_path)

    print("⛰ Application du relief...")
    altitudes = generate_elevation_from_grayscale(
        altitude_path, target_points=sphere.n_points
    )
    sphere.points += sphere.point_normals * altitudes[:, np.newaxis]

    plotter = pv.Plotter()
    plotter.add_text("Température + Relief", font_size=12)
    plotter.add_mesh(sphere, texture=tex)

    if cloud_path:
        print("☁️ Ajout des nuages...")
        cloud_tex = load_texture(cloud_path)
        cloud_sphere = pv.Sphere(radius=1.01, theta_resolution=360, phi_resolution=180)
        cloud_sphere.texture_map_to_sphere(inplace=True)
        plotter.add_mesh(cloud_sphere, texture=cloud_tex, opacity=0.3)

    print("👁 Affichage...")
    plotter.show()


if __name__ == "__main__":
    apply_texture_with_relief(
        temp_path="data/temp_latitude_curve.png",
        altitude_path="data/altitude_map.png",
        cloud_path="data/cloud_map.png"
    )
