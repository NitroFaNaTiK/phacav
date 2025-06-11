import os
import numpy as np
import matplotlib.pyplot as plt

WIDTH = 1024
HEIGHT = 512
DATA_DIR = "data"


def simulate_convection_field(
    height: int = HEIGHT,
    width: int = WIDTH
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Simule les vents de convection (Hadley, Ferrel, Polaire) + Coriolis.
    Retourne trois champs : u (est-ouest), v (nord-sud), et vitesse totale.
    """
    wind_u = np.zeros((height, width))
    wind_v = np.zeros((height, width))
    wind_speed = np.zeros((height, width))

    for j in range(height):
        latitude_rad = (j / (height - 1)) * np.pi - (np.pi / 2)
        lat_deg = abs((j / (height - 1)) * 180 - 90)

        # Zones : Hadley (0–30), Ferrel (30–60), Polaire (60–90)
        if 0 <= lat_deg < 30:
            base_u, base_v = -1.0, -np.sign(latitude_rad) * 0.2
        elif 30 <= lat_deg < 60:
            base_u, base_v = 1.0, np.sign(latitude_rad) * 0.1
        else:
            base_u, base_v = -0.8, -np.sign(latitude_rad) * 0.3

        # Coriolis
        coriolis = np.sin(latitude_rad) * 0.8
        lat_sign = np.sign(latitude_rad + 1e-9)
        u_final = base_u - coriolis * base_v * lat_sign
        v_final = base_v + coriolis * base_u * lat_sign

        norm = np.sqrt(u_final**2 + v_final**2)
        wind_u[j, :] = u_final / norm if norm else base_u
        wind_v[j, :] = v_final / norm if norm else 0.0
        wind_speed[j, :] = norm

    return wind_u, wind_v, wind_speed


def export_quiver_map(
    u_field: np.ndarray,
    v_field: np.ndarray,
    step: int = 32,
    output: str = f"{DATA_DIR}/wind_quiver_map.png"
):
    """
    Génère une carte 2D vectorielle avec flèches de vents.
    Plus la flèche est longue, plus le vent est rapide.
    """
    os.makedirs(os.path.dirname(output), exist_ok=True)
    height, width = u_field.shape

    fig = plt.figure(figsize=(width / 100, height / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1], frameon=False)
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")

    x, y = np.meshgrid(
        np.arange(0, width, step),
        np.arange(0, height, step)
    )
    u = u_field[::step, ::step]
    v = v_field[::step, ::step]

    ax.quiver(
        x, y, u, -v,  # y inversé car image top-down
        angles="xy",
        scale_units="xy",
        scale=None,
        color="navy",
        width=0.003,
        headwidth=3,
        headlength=4
    )

    ax.invert_yaxis()
    fig.savefig(output, dpi=100)
    plt.close(fig)
    print(f"✅ {output} généré")
