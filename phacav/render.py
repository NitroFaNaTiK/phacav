import numpy as np
import pyvista as pv
from PIL import Image

def load_texture(path: str) -> pv.Texture:
    """Charge une image comme texture PyVista"""
    return pv.read_texture(path)

def generate_elevation_from_grayscale(
    path: str,
    scale: float = 0.02,
    target_points: int = 64082
) -> np.ndarray:
    """Crée un vecteur d'altitude adapté à la sphère"""
    img = Image.open(path).convert("L")
    resized = img.resize((1, target_points))
    array = np.asarray(resized).astype(np.float32).flatten() / 255.0
    return array * scale

def apply_texture_with_relief(
    biome_path: str,
    altitude_path: str,
    cloud_path: str = None
) -> None:
    """Affiche une sphère avec texture des biomes, relief, et nuages"""
    print("🌍 Création de la sphère avec biomes et relief...")
    # Haute résolution pour éviter artefacts
    sphere = pv.Sphere(radius=1.0, theta_resolution=512, phi_resolution=256)
    sphere.texture_map_to_sphere(inplace=True, prevent_seam=False)  # 🔧 correction couture

    # Relief basé sur la carte d'altitude
    altitudes = generate_elevation_from_grayscale(
        altitude_path, target_points=sphere.n_points
    )
    sphere.points += sphere.point_normals * altitudes[:, np.newaxis]

    # Texture des biomes
    biome_tex = load_texture(biome_path)

    plotter = pv.Plotter()
    plotter.add_text("🌱 Biomes + Relief + Nuages", font_size=10)
    plotter.add_mesh(sphere, texture=biome_tex)

    if cloud_path:
        print("☁️ Ajout des nuages en overlay...")
        cloud_tex = load_texture(cloud_path)
        cloud_sphere = pv.Sphere(radius=1.01, theta_resolution=512, phi_resolution=256)
        cloud_sphere.texture_map_to_sphere(inplace=True, prevent_seam=False)
        plotter.add_mesh(cloud_sphere, texture=cloud_tex, opacity=0.3)

    print("👁 Affichage du rendu 3D...")
    plotter.show()
