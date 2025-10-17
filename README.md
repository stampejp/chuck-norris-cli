# Chuck Norris Jokes CLI — Midterm Project

> A small, tested command-line tool to fetch Chuck Norris jokes from [https://api.chucknorris.io](https://api.chucknorris.io)

[![Tests](https://github.com/stampejp/chuck-norris-cli/workflows/Tests/badge.svg)](https://github.com/stampejp/chuck-norris-cli/actions)
![Python](https://img.shields.io/badge/python-3.10+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Features
- `chuck random` — get a random joke (optionally `--category`).
- `chuck categories` — list available categories.
- `chuck search <query>` — search jokes (supports `--limit`).

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/stampejp/chuck-norris-cli.git
cd chuck-norris-cli

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

---

## Usage

# Get a random joke
python -m src.main random

# Get a random joke from a specific category
python -m src.main random --category dev

# List all available categories
python -m src.main categories

# Search for jokes containing a keyword
python -m src.main search chicken --limit 3

# Example Output
"Chuck Norris can divide by zero."

## Running Tests

To verify everything works correctly, run:
pytest -q

Expected output:
.....                                            [100%]
5 passed in 0.3s

## Project Structure
chuck-norris-cli/
├── src/
│   ├── __init__.py
│   ├── api.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   └── test_main.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── requirements.txt
├── AGENTS.md
└── README.md

## License
This project is licensed under the MIT License

## Author
Developed by Jacob Stamper for the Midterm Project.
