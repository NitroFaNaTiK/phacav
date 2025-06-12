# tests/test_visual2d.py

from unittest.mock import patch, MagicMock
import numpy as np
from pytest import raises
from phacav.visual2d import display_interactive_map



@patch("phacav.visual2d.Image.open")
@patch("phacav.visual2d.plt.subplots")
@patch("phacav.visual2d.plt.show")
def test_display_interactive_map_success(mock_show, mock_subplots, mock_open):
    # Image fictive
    dummy_img = np.ones((512, 1024, 3), dtype=np.uint8)
    mock_open.return_value = MagicMock()
    with patch("phacav.visual2d.np.array", return_value=dummy_img):

        # Fakes pour matplotlib
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_fig.canvas = MagicMock()
        mock_ax.text.return_value = MagicMock()
        mock_subplots.return_value = (mock_fig, mock_ax)

        # Exécution
        display_interactive_map("data/biome_map.png")

        mock_open.assert_called_once()
        mock_subplots.assert_called_once()
        mock_ax.imshow.assert_called_once()
        mock_ax.set_title.assert_called_once()
        mock_ax.axis.assert_called_once_with("off")
        mock_ax.text.assert_called_once()
        mock_fig.canvas.mpl_connect.assert_called_once()
        mock_show.assert_called_once()


def test_display_interactive_map_file_not_found():
    with raises(FileNotFoundError):
        display_interactive_map("data/not_existing_image.png")

@patch("phacav.visual2d.Image.open")
@patch("phacav.visual2d.plt.subplots")
@patch("phacav.visual2d.plt.show")
def test_display_interactive_map_on_move_branches(_, mock_subplots, mock_open):
    dummy_img = np.ones((10, 20, 3), dtype=np.uint8)
    mock_open.return_value = MagicMock()
    with patch("phacav.visual2d.np.array", return_value=dummy_img):
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_ax.text.return_value = MagicMock()
        mock_fig.canvas = MagicMock()

        mock_subplots.return_value = (mock_fig, mock_ax)

        # Récupère la fonction on_move enregistrée par mpl_connect
        def fake_mpl_connect(_, callback):
            # Test 1: event.inaxes != ax
            callback(MagicMock(inaxes=None, xdata=5, ydata=5))

            # Test 2: coordonnées None
            callback(MagicMock(inaxes=mock_ax, xdata=None, ydata=5))
            callback(MagicMock(inaxes=mock_ax, xdata=5, ydata=None))

            # Test 3: hors image (x ou y out of bounds)
            callback(MagicMock(inaxes=mock_ax, xdata=100, ydata=5))
            callback(MagicMock(inaxes=mock_ax, xdata=5, ydata=100))

            # Test 4: dans l'image
            callback(MagicMock(inaxes=mock_ax, xdata=5, ydata=5))

        mock_fig.canvas.mpl_connect.side_effect = fake_mpl_connect

        display_interactive_map("data/biome_map.png")

        info_text = mock_ax.text.return_value
        # Vérifie simplement que set_text a bien été appelée une fois
        assert info_text.set_text.call_count == 1
        mock_fig.canvas.draw_idle.assert_called_once()
