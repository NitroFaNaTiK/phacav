"""
phacav/utils.py

Fonctions utilitaires partagées par plusieurs modules de PHACAV.
"""

import json
import numpy as np
import pyvista as pv


def load_planet_data(json_path: str, planet_name: str = "TRAPPIST-1 e") -> dict:
    with open(json_path, encoding="utf-8") as f:
        dataset = json.load(f)
    for entry in dataset:
        if entry["pl_name"] == planet_name:
            return entry
    raise ValueError(f"Planète {planet_name} introuvable dans {json_path}")


def generate_deformed_sphere(altitudes_2d: np.ndarray, scale: float = 0.05) -> pv.PolyData:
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
        points[i] += norm * alt * scale

    sphere.points = points
    return sphere
