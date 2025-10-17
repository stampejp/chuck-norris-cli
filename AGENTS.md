# AGENTS.md — AI assistant context for Chuck Norris CLI
Jacob Stamper, Midterm Project, IS4010-001

## Project overview
A Python CLI named `chuck` that interacts with the Chuck Norris Jokes API (https://api.chucknorris.io) to fetch random jokes, list categories, and search jokes. Designed for coursework: use argparse, pytest, and GitHub Actions.

## Goals
- Provide a small, well-tested CLI with 3 subcommands.
- Demonstrate AI-assisted development process and include this file documenting prompts and decisions.
- Make tests deterministic by mocking network calls.

## API details
- Base URL: https://api.chucknorris.io/jokes
- Endpoints:
  - `/random` (GET) — random joke. Query param `category` supported.
  - `/categories` (GET) — list of categories (array).
  - `/search?query={q}` (GET) — search results in `result` key.

## CLI commands
- `random` — fetch random joke. Option: `--category`
- `categories` — list categories
- `search <query>` — search jokes, option `--limit`

## File layout
- `src/api.py` — functions for API calls, single responsibility.
- `src/main.py` — argparse CLI, `run(argv)` for testability.
- `tests/` — pytest tests; mocking via `unittest.mock.patch`.

## Development prompts used with AI (examples)
- "Create an API client for Chuck Norris Jokes with functions: get_random_joke, get_categories, search_jokes — include robust error handling and custom APIError."
- "Write pytest tests that mock `requests.get` for the API functions, verifying success, non-200 status handling, and invalid JSON handling."
- "Generate argparse-based CLI with subcommands 'random', 'categories', 'search' and a run(argv) function usable by tests."

## Conventions & standards
- Docstrings on all public functions.
- Catch and wrap networking errors in `APIError`.
- Mock `src.api.requests.get` in tests to avoid external calls.
- CI runs pytest on push / pull requests.

