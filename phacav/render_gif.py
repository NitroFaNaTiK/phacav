import os
import numpy as np
import pyvista as pv
from PIL import Image
import imageio


def load_altitude_map(path: str) -> np.ndarray:
    img = Image.open(path).convert("L")
    array = np.array(img).astype(np.float32)
    return array / 255.0


def generate_rotating_gif(
    altitude_path: str,
    biome_path: str,
    cloud_path: str,
    output_path: str = "data/planet.gif",
    n_frames: int = 60
):
    altitudes_2d = load_altitude_map(altitude_path)
    height, width = altitudes_2d.shape

    sphere = pv.Sphere(radius=1.0, theta_resolution=width, phi_resolution=height)
    sphere.texture_map_to_sphere(inplace=True)
    points = sphere.points.copy()

    for i, (x, y, z) in enumerate(points):
        theta = np.arctan2(y, x)
        phi = np.arccos(z / np.linalg.norm([x, y, z]))
        u = int(((theta + np.pi) / (2 * np.pi)) * width) % width
        v = int((phi / np.pi) * height) % height
        alt = altitudes_2d[v, u]
        norm = sphere.point_normals[i]
        points[i] += norm * alt * 0.05

    sphere.points = points

    texture_biome = pv.read_texture(biome_path)
    texture_cloud = pv.read_texture(cloud_path)

    plotter = pv.Plotter(off_screen=True)
    plotter.add_mesh(sphere, texture=texture_biome)
    plotter.add_mesh(sphere.copy(), texture=texture_cloud, opacity=0.3)

    os.makedirs("data/tmp_gif", exist_ok=True)
    images = []

    for i in range(n_frames):
        angle = i * (360 / n_frames)
        plotter.camera_position = 'yz'
        plotter.camera.azimuth = angle
        plotter.render()
        img_path = f"data/tmp_gif/frame_{i:03d}.png"
        plotter.screenshot(img_path)
        images.append(imageio.imread(img_path))

    imageio.mimsave(output_path, images, duration=0.1)
    print(f"✅ GIF animé sauvegardé : {output_path}")


if __name__ == "__main__":
    generate_rotating_gif(
        altitude_path="data/altitude_map.png",
        biome_path="data/biome_map.png",
        cloud_path="data/cloud_map.png",
        output_path="data/planet.gif"
    )
