# Chuck Norris Jokes CLI

> A small, tested command line tool to fetch Chuck Norris jokes from https://api.chucknorris.io

[![Tests](https://github.com/stampejp/chuck-norris-cli/workflows/Tests/badge.svg)](https://github.com/stampejp/chuck-norris-cli/actions)
![Python](https://img.shields.io/badge/python-3.10+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Features
- `chuck random` — get a random joke (optionally `--category`).
- `chuck categories` — list available categories.
- `chuck search <query>` — search jokes (supports `--limit`).

## Quick start

```bash
git clone https://github.com/stampejp/chuck-norris-cli.git
cd chuck-norris-cli
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
