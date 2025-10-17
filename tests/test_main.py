import sys
from unittest.mock import patch, MagicMock
from src import main, api

def capture_run_print(args_list, monkeypatch, capsys):
    """
    Helper: run CLI with args_list and return captured stdout and stderr after call
    """
    rc = main.run(args_list)
    out = capsys.readouterr()
    return rc, out

@patch("src.api.get_random_joke")
def test_cli_random(mock_random, capsys):
    mock_random.return_value = {"value": "The funniest Chuck Norris joke."}
    rc, out = capture_run_print(["random"], None, capsys)
    assert rc == 0
    assert "funniest Chuck Norris" in out.out

@patch("src.api.get_categories")
def test_cli_categories(mock_cats, capsys):
    mock_cats.return_value = ["animal", "dev"]
    rc, out = capture_run_print(["categories"], None, capsys)
    assert rc == 0
    assert "- animal" in out.out

@patch("src.api.search_jokes")
def test_cli_search_no_results(mock_search, capsys):
    mock_search.return_value = []
    rc, out = capture_run_print(["search", "nope"], None, capsys)
    assert rc == 0
    assert "No results found." in out.out

@patch("src.api.search_jokes")
def test_cli_search_with_results(mock_search, capsys):
    mock_search.return_value = [{"value": "joke 1"}, {"value": "joke 2"}]
    rc, out = capture_run_print(["search", "x", "--limit", "2"], None, capsys)
    assert rc == 0
    assert "1. joke 1" in out.out
    assert "2. joke 2" in out.out

@patch("src.api.get_random_joke")
def test_api_error_prints_stderr(mock_random, capsys):
    from src.api import APIError
    mock_random.side_effect = APIError("boom")
    rc, out = capture_run_print(["random"], None, capsys)
    assert rc == 1
    assert "Error: boom" in out.err
