from unittest.mock import patch
import numpy as np
from phacav import main


@patch("phacav.main.NASAExoplanetAPI.get_trappist1_planets_data")
@patch("phacav.main.save_data_to_file")
@patch("phacav.main.os.makedirs")
def test_step1_retrieve_success(_,mock_save, mock_get):
    mock_get.return_value = np.array([{"pl_name": "TRAPPIST-1 e"}])
    main.step1_retrieve()
    assert mock_save.call_count == 2


@patch("phacav.main.NASAExoplanetAPI.get_trappist1_planets_data", return_value=None)
@patch("phacav.main.save_data_to_file")
def test_step1_retrieve_failure(_mock_save, _mock_get):
    with patch("phacav.main.sys.exit") as mock_exit:
        main.step1_retrieve()
        mock_exit.assert_called_once()


@patch("phacav.main.generate_altitude_map")
@patch("phacav.main.generate_humidity_map")
@patch("phacav.main.generate_cloud_map")
@patch("phacav.main.os.makedirs")
def test_step2_generate_maps(_, _mock_humidity, mock_cloud, mock_altitude):
    mock_img = patch("PIL.Image.Image").start()
    mock_altitude.return_value = mock_img
    mock_cloud.return_value = mock_img
    main.step2_generate_maps()
    mock_altitude.assert_called_once()
    mock_cloud.assert_called_once()
    patch.stopall()


@patch("phacav.main.load_planet_data", return_value={"st_teff": 2550, "st_rad": 0.12})
@patch("phacav.main.compute_star_luminosity")
@patch("phacav.main.compute_global_temperature")
@patch("phacav.main.compute_zonal_profile", return_value=np.linspace(200, 300, 512))
@patch("phacav.main.plot_latitudinal_temperature")
@patch("phacav.main.generate_thermal_texture")
def test_step3_climate(_mock_tex, _mock_plot, _mock_profile, _mock_temp, _mock_lum, _mock_load):
    main.step3_climate()
    assert _mock_plot.called
    assert _mock_tex.called


@patch("phacav.main.compute_hydrosphere_map")
def test_step4_hydrosphere(mock_hydro):
    main.step4_hydrosphere()
    mock_hydro.assert_called_once()


@patch("phacav.main.export_quiver_map")
@patch("phacav.main.simulate_convection_field",
       return_value=(np.zeros((2, 2)), np.zeros((2, 2)), None))
def test_step5_atmosphere(mock_sim, mock_export):
    main.step5_atmosphere()
    assert mock_sim.called
    assert mock_export.called


@patch("phacav.main.generate_biome_map")
def test_step6_generate_biomes(mock_biome):
    main.step6_generate_biomes()
    mock_biome.assert_called_once()


@patch("phacav.main.apply_texture_with_button")
def test_step7_render(mock_render):
    main.step7_render()
    mock_render.assert_called_once()

@patch("phacav.main.display_interactive_map")
def test_step7_0_visual2d_success(mock_display):
    main.step7_0_visual2d()
    mock_display.assert_called_once_with("data/biome_map.png")


@patch("phacav.main.display_interactive_map", side_effect=FileNotFoundError("not found"))
@patch("phacav.main.logger")
def test_step7_0_visual2d_file_not_found(mock_logger, _mock_display):
    main.step7_0_visual2d()
    mock_logger.warning.assert_called_once()
    assert "Visualisation 2D non affichée" in mock_logger.warning.call_args[0][0]
