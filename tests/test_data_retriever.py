# tests/test_data_retriever.py

from unittest.mock import patch, mock_open
import pandas as pd
import pytest
from requests.exceptions import RequestException
from phacav.data_retriever import NASAExoplanetAPI, save_data_to_file

# 🔒 Empêche les warnings Pylint liés aux accès protégés
# pylint: disable=protected-access


def test_repr_affiche_bien():
    api = NASAExoplanetAPI()
    assert "NASAExoplanetAPI" in repr(api)


@patch("phacav.data_retriever.requests.get")
def test_make_request_json(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [{"pl_name": "Planet X"}]

    api = NASAExoplanetAPI()
    result = api._make_request("SELECT * FROM ps", output_format="json")
    assert isinstance(result, list)
    assert result[0]["pl_name"] == "Planet X"


@patch("phacav.data_retriever.requests.get")
def test_make_request_csv(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.text = "pl_name,pl_rade\nPlanet X,1.2"
    api = NASAExoplanetAPI()
    result = api._make_request("SELECT * FROM ps", output_format="csv")
    assert isinstance(result, pd.DataFrame)
    assert "pl_name" in result.columns


@patch("phacav.data_retriever.requests.get")
def test_make_request_unsupported_format(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.text = "pl_name,pl_rade\nPlanet X,1.2"
    api = NASAExoplanetAPI()
    result = api._make_request("SELECT * FROM ps", output_format="xml")
    assert result is None


@patch("phacav.data_retriever.requests.get", side_effect=RequestException("Boom"))
def test_make_request_exception(_mock_get):  # noqa: W0613
    api = NASAExoplanetAPI()
    result = api._make_request("SELECT * FROM ps")
    assert result is None


@patch("phacav.data_retriever.NASAExoplanetAPI._make_request")
def test_get_trappist1_planets_data_valid(mock_request):
    data = pd.DataFrame({
        "pl_name": ["TRAPPIST-1 e", "TRAPPIST-1 f", "TRAPPIST-1 g", "OTHER"],
        "sy_dist": [12.1, 12.1, 12.1, 12.1],
        "st_teff": [2550, 2550, 2550, 2550],
        "pl_rade": [0.91, 1.04, 1.13, 1.0],
        "pl_masse": [0.62, 0.68, 1.34, 1.0],
        "pl_orbper": [6.1, 9.2, 12.3, 1.0],
        "pl_eqt": [250, 220, 200, 300],
        "st_rad": [0.12, 0.12, 0.12, 0.12],
    })
    mock_request.return_value = data

    api = NASAExoplanetAPI()
    result = api.get_trappist1_planets_data()
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 3


@patch("phacav.data_retriever.NASAExoplanetAPI._make_request", return_value=None)
def test_get_trappist1_planets_data_none(_mock_request):  # noqa: W0613
    api = NASAExoplanetAPI()
    result = api.get_trappist1_planets_data()
    assert result is None


@patch("phacav.data_retriever.NASAExoplanetAPI._make_request", return_value=pd.DataFrame())
def test_get_trappist1_planets_data_empty(_mock_request):  # noqa: W0613
    api = NASAExoplanetAPI()
    result = api.get_trappist1_planets_data()
    assert result is None


@patch("phacav.data_retriever.NASAExoplanetAPI._make_request")
def test_get_trappist1_planets_data_no_target_planets(mock_request):
    # Couvre les lignes 88-89 → warning + return None
    data = pd.DataFrame({
        "pl_name": ["OTHER"],
        "sy_dist": [12.1],
        "st_teff": [2550],
        "pl_rade": [1.0],
        "pl_masse": [1.0],
        "pl_orbper": [1.0],
        "pl_eqt": [300],
        "st_rad": [0.12],
    })
    mock_request.return_value = data
    api = NASAExoplanetAPI()
    result = api.get_trappist1_planets_data()
    assert result is None


@pytest.mark.parametrize("data,fmt", [
    (pd.DataFrame({"a": [1, 2]}), "json"),
    (pd.DataFrame({"a": [1, 2]}), "csv"),
])
@patch("builtins.open", new_callable=mock_open)
@patch("os.makedirs")
def test_save_data_to_file_valid(_mock_makedirs, _mock_open_file, data, fmt):  # noqa: W0613
    save_data_to_file(data, f"test.{fmt}", output_format=fmt)


def test_save_data_to_file_empty():
    df = pd.DataFrame()
    assert save_data_to_file(df, "test.json") is None


@patch("os.makedirs")
@patch("builtins.open", new_callable=mock_open)
def test_save_data_to_file_invalid_format(_mock_open_file, _mock_makedirs):  # noqa: W0613
    df = pd.DataFrame({"x": [1, 2]})
    assert save_data_to_file(df, "invalid.xyz", output_format="xyz") is None


@patch("phacav.data_retriever.pd.DataFrame.to_json", side_effect=OSError("write error"))
@patch("os.makedirs")
def test_save_data_oserror(_mock_makedirs, _mock_to_json):  # noqa: W0613
    df = pd.DataFrame({"x": [1, 2]})
    assert save_data_to_file(df, "fail.json", output_format="json") is None
