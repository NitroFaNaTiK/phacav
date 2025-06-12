from unittest.mock import patch, MagicMock
from pathlib import Path
from PIL import Image
import numpy as np
import pytest

from phacav.render import load_altitude_map, apply_texture_with_button
from phacav.render_gif import generate_rotating_gif


@pytest.fixture
def test_assets(tmp_path: Path) -> dict:
    """Crée les fichiers de test pour altitude, biome et cloud."""
    paths = {}
    for name in ["altitude", "biome", "cloud"]:
        path = tmp_path / f"{name}_map.png"
        array = np.random.randint(0, 256, (512, 1024), dtype=np.uint8)
        Image.fromarray(array).save(path)
        paths[name] = str(path)
    paths["output"] = str(tmp_path / "planet.gif")
    return paths


def test_load_altitude_map(test_assets):  # pylint: disable=redefined-outer-name
    altitude_array = load_altitude_map(test_assets["altitude"])
    assert isinstance(altitude_array, np.ndarray)
    assert altitude_array.shape == (512, 1024)
    assert 0 <= altitude_array.min() <= 1
    assert 0 <= altitude_array.max() <= 1


def test_generate_rotating_gif(test_assets):  # pylint: disable=redefined-outer-name
    with patch("phacav.render_gif.imageio.mimsave") as mock_save:
        generate_rotating_gif(
            altitude_path=test_assets["altitude"],
            biome_path=test_assets["biome"],
            cloud_path=test_assets["cloud"],
            output_path=test_assets["output"],
            n_frames=2,
            fps=1
        )
        mock_save.assert_called_once()


def test_apply_texture_with_button(test_assets):  # pylint: disable=redefined-outer-name
    with patch("phacav.render.pv.Plotter") as mock_plotter_cls, \
         patch("phacav.render.pv.read_texture", return_value=MagicMock()):
        mock_plotter = mock_plotter_cls.return_value
        mock_plotter.add_mesh.return_value = MagicMock()
        mock_plotter.show.return_value = None
        mock_actor = MagicMock()
        mock_plotter.add_mesh.side_effect = [mock_actor, MagicMock()]

        captured_callback = {}

        def fake_checkbox_button_widget(callback, **kwargs):  # pylint: disable=unused-argument
            captured_callback["cb"] = callback

        mock_plotter.add_checkbox_button_widget.side_effect = fake_checkbox_button_widget

        apply_texture_with_button(
            altitude_path=test_assets["altitude"],
            biome_path=test_assets["biome"],
            cloud_path=test_assets["cloud"]
        )

        assert mock_plotter.add_mesh.call_count >= 2
        mock_plotter.add_checkbox_button_widget.assert_called_once()
        mock_plotter.add_text.assert_called()
        mock_plotter.show.assert_called_once()

        # ✅ Toggle 1 → texture = None
        captured_callback["cb"]()
        assert mock_actor.texture is None

        # ✅ Toggle 2 → texture = texture_biome
        captured_callback["cb"]()
        assert mock_actor.texture is not None
