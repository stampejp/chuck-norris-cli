"""
CLI entrypoint for Chuck Norris Jokes CLI.

Usage:
    python -m src.main [command] [options]

Commands:
    random      Get a random joke (optional --category)
    categories  List joke categories
    search      Search jokes by query
"""

from __future__ import annotations
import argparse
import sys
from typing import List
from src import api

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chuck",
        description="CLI for Chuck Norris Jokes (api.chucknorris.io)"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # random
    p_random = subparsers.add_parser("random", help="Fetch a random joke")
    p_random.add_argument("--category", "-c", help="Optional category for the random joke")

    # categories
    subparsers.add_parser("categories", help="List all available categories")

    # search
    p_search = subparsers.add_parser("search", help="Search jokes by query")
    p_search.add_argument("query", help="Search term")
    p_search.add_argument("--limit", "-n", type=int, default=5, help="Max results to show (default 5)")

    return parser

def run(argv: List[str] | None = None) -> int:
    """
    Run CLI using given argv (list of args). If argv is None, parse from sys.argv.

    Returns:
        exit code (0 success, >0 failure)
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "random":
            joke = api.get_random_joke(category=getattr(args, "category", None))
            print(joke.get("value", "<no joke text returned>"))
            return 0

        if args.command == "categories":
            cats = api.get_categories()
            for c in cats:
                print(f"- {c}")
            return 0

        if args.command == "search":
            results = api.search_jokes(args.query, limit=args.limit)
            if not results:
                print("No results found.")
                return 0
            for idx, item in enumerate(results, start=1):
                text = item.get("value", "<no text>")
                print(f"{idx}. {text}")
            return 0

        # should not reach
        parser.print_help()
        return 2

    except api.APIError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

def main() -> None:
    """Standard entrypoint for python -m src.main"""
    exit_code = run()
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
