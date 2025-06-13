import numpy as np
import pyvista as pv
from PIL import Image
from phacav.utils import generate_deformed_sphere


def load_altitude_map(path: str) -> np.ndarray:
    img = Image.open(path).convert("L")
    array = np.array(img).astype(np.float32)
    return array / 255.0


def apply_texture_with_button(altitude_path: str, biome_path: str, cloud_path: str):
    print("🌍 Génération interactive de la sphère texturée avec relief réaliste...")

    altitudes_2d = load_altitude_map(altitude_path)
    sphere = generate_deformed_sphere(altitudes_2d)

    texture_biome = pv.read_texture(biome_path)
    texture_cloud = pv.read_texture(cloud_path)

    # ✅ On ajoute une sphère légèrement plus grande pour les nuages
    height, width = altitudes_2d.shape
    cloud_sphere = pv.Sphere(radius=1.1, theta_resolution=width, phi_resolution=height)
    cloud_sphere.texture_map_to_sphere(inplace=True)

    plotter = pv.Plotter()
    actor = plotter.add_mesh(sphere, texture=texture_biome)
    plotter.add_mesh(cloud_sphere, texture=texture_cloud, opacity=0.3)

    use_gist = {"value": False}

    def toggle_texture():
        use_gist["value"] = not use_gist["value"]
        actor.texture = None if use_gist["value"] else texture_biome
        label = "🌍 Texture : gist_earth" if use_gist["value"] else "🌍 Texture : biome_map"
        plotter.add_text(label, position='upper_left', name="info", font_size=10)
        plotter.render()

    plotter.add_checkbox_button_widget(
        callback=lambda *_: toggle_texture(),
        position=(10, 10),
        size=30,
        color_on="green"
    )

    plotter.add_text("🌍 Carte Biome + Nuages", position="lower_right", font_size=10)
    plotter.show()
