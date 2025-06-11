import numpy as np
import pyvista as pv
from PIL import Image


def load_altitude_map(path: str) -> np.ndarray:
    """Charge la carte d'altitude en 2D normalisée (entre 0 et 1)."""
    img = Image.open(path).convert("L")
    array = np.array(img).astype(np.float32)
    return array / 255.0  # normalisé


def apply_texture_with_button(altitude_path: str, biome_path: str):
    print("🌍 Génération interactive de la sphère texturée avec relief réaliste...")

    altitudes_2d = load_altitude_map(altitude_path)
    height, width = altitudes_2d.shape

    sphere = pv.Sphere(radius=1.0, theta_resolution=width, phi_resolution=height)
    sphere.texture_map_to_sphere(inplace=True)
    points = sphere.points.copy()

    # Coords UV = longitude (x) et latitude (y) en index image
    # (phi, theta) correspondent à (y, x)
    for i, (x, y, z) in enumerate(points):
        theta = np.arctan2(y, x)
        phi = np.arccos(z / np.linalg.norm([x, y, z]))

        # map theta, phi to image coords
        u = int(((theta + np.pi) / (2 * np.pi)) * width) % width
        v = int((phi / np.pi) * height) % height

        # altitude en ce point
        alt = altitudes_2d[v, u]
        norm = sphere.point_normals[i]
        points[i] += norm * alt * 0.05

    sphere.points = points

    texture_biome = pv.read_texture(biome_path)

    plotter = pv.Plotter()
    actor = plotter.add_mesh(sphere, texture=texture_biome)
    use_gist = {"value": False}

    def toggle_texture():
        use_gist["value"] = not use_gist["value"]
        if use_gist["value"]:
            actor.texture = None
            actor.cmap = "gist_earth"
        else:
            actor.texture = texture_biome
            actor.cmap = None
        label = (
            "🌍 Texture : gist_earth"
            if use_gist["value"] else "🌍 Texture : biome_map"
        )
        plotter.add_text(label, position='upper_left',
                         name="info", font_size=10)
        plotter.render()

    plotter.add_checkbox_button_widget(
        callback=lambda *_: toggle_texture(),
        position=(10, 10),
        size=30,
        color_on="green"
    )

    plotter.show()
