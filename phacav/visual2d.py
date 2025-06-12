# visual2d.py

import os
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

def display_interactive_map(image_path: str):
    """
    Affiche une carte 2D interactive à partir d'une image PNG.
    Montre les coordonnées et la couleur RGB sous la souris.

    Args:
        image_path (str): Chemin du fichier image.
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"❌ Fichier introuvable : {image_path}")

    img = np.array(Image.open(image_path))
    fig, ax = plt.subplots()
    ax.imshow(img)
    ax.set_title("🌍 Carte interactive PHACAV")
    ax.axis("off")

    info = ax.text(
        0.02, 0.98, "", transform=ax.transAxes, color="white",
        fontsize=10, verticalalignment='top', bbox={"facecolor": "black", "alpha": 0.5}
    )

    def on_move(event):
        if event.inaxes == ax and event.xdata and event.ydata:
            x, y = int(event.xdata), int(event.ydata)
            if 0 <= x < img.shape[1] and 0 <= y < img.shape[0]:
                pixel = img[y, x]
                info.set_text(f"Coord: ({x}, {y}) - RGB: {tuple(pixel)}")
                fig.canvas.draw_idle()

    fig.canvas.mpl_connect("motion_notify_event", on_move)
    plt.show()
