import pytest
from unittest.mock import patch, MagicMock
from src import api

# Helper to create a fake response object with .json() and .status_code
def make_mock_response(status_code=200, json_data=None):
    mock = MagicMock()
    mock.status_code = status_code
    mock.json.return_value = json_data
    return mock

@patch("src.api.requests.get")
def test_get_random_joke_success(mock_get):
    expected = {"id": "abc", "value": "Chuck Norris can divide by zero."}
    mock_get.return_value = make_mock_response(json_data=expected)

    result = api.get_random_joke()
    assert isinstance(result, dict)
    assert result["id"] == expected["id"]
    assert "Chuck Norris" in result["value"]

@patch("src.api.requests.get")
def test_get_random_joke_category_success(mock_get):
    expected = {"id": "c1", "value": "Category joke"}
    mock_get.return_value = make_mock_response(json_data=expected)

    result = api.get_random_joke(category="nerdy")
    mock_get.assert_called_once()
    assert result["value"] == expected["value"]

@patch("src.api.requests.get")
def test_get_categories_success(mock_get):
    expected = ["animal", "career", "celebrity"]
    mock_get.return_value = make_mock_response(json_data=expected)

    result = api.get_categories()
    assert isinstance(result, list)
    assert "career" in result

@patch("src.api.requests.get")
def test_search_jokes_success(mock_get):
    fake_api_return = {"total": 1, "result": [{"id": "x", "value": "a joke"}]}
    mock_get.return_value = make_mock_response(json_data=fake_api_return)

    res = api.search_jokes("something")
    assert isinstance(res, list)
    assert res[0]["value"] == "a joke"

@patch("src.api.requests.get")
def test_non_200_raises_api_error(mock_get):
    mock_get.return_value = make_mock_response(status_code=500, json_data={})
    with pytest.raises(api.APIError):
        api.get_random_joke()

@patch("src.api.requests.get")
def test_invalid_json_raises_api_error(mock_get):
    # cause json() to raise ValueError
    mock = MagicMock()
    mock.status_code = 200
    mock.json.side_effect = ValueError("bad json")
    mock_get.return_value = mock
    with pytest.raises(api.APIError):
        api.get_categories()
