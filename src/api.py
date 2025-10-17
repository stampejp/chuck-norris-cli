"""
API client functions for Chuck Norris Jokes CLI.

Provides:
- get_random_joke(category: Optional[str]) -> dict
- get_categories() -> list[str]
- search_jokes(query: str, limit: int = 10) -> list[dict]
"""

from typing import Optional
import requests

BASE_URL = "https://api.chucknorris.io/jokes"

class APIError(Exception):
    """Raised when an API request fails (network or bad response)."""

def _request_json(path: str, params: dict | None = None) -> dict:
    """
    Internal helper: perform GET request and return parsed JSON.
    Raises APIError on network failure or invalid response.
    """
    url = f"{BASE_URL}{path}"
    try:
        resp = requests.get(url, params=params, timeout=10)
    except requests.RequestException as exc:
        raise APIError(f"Network error contacting {url}: {exc}") from exc

    if resp.status_code != 200:
        raise APIError(f"Unexpected status {resp.status_code} from {url}")

    try:
        return resp.json()
    except ValueError as exc:
        raise APIError(f"Invalid JSON response from {url}") from exc

def get_random_joke(category: Optional[str] = None) -> dict:
    """
    Fetch a random Chuck Norris joke.

    Args:
        category: Optional category to restrict joke to. If provided, the API
                  will return a random joke in that category.

    Returns:
        The JSON object returned by the API (dict with 'value', 'id', ...).

    Raises:
        APIError if request fails or response is invalid.
    """
    params = {"category": category} if category else None
    return _request_json("/random", params=params)

def get_categories() -> list[str]:
    """
    Get list of joke categories.

    Returns:
        List of category strings.

    Raises:
        APIError on network / parsing issues.
    """
    return _request_json("/categories")

def search_jokes(query: str, limit: int = 10) -> list[dict]:
    """
    Search jokes by query.

    Args:
        query: search text
        limit: maximum number of jokes to return (truncate result)

    Returns:
        List of joke objects returned by the API.

    Raises:
        APIError on network / parsing issues.
    """
    if not query:
        return []
    data = _request_json("/search", params={"query": query})
    results = data.get("result", [])
    return results[:limit]
