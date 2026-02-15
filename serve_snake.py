#!/usr/bin/env python3
"""Serve the Snake game from this repository directory.

Usage:
  python serve_snake.py
  python serve_snake.py 9000
  python serve_snake.py --where
"""

from __future__ import annotations

import argparse
import http.server
import socketserver
import webbrowser
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GAME_FILE = ROOT / "index.html"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Snake game server")
    parser.add_argument("port", nargs="?", type=int, default=8000, help="server port")
    parser.add_argument("--where", action="store_true", help="print absolute game paths and exit")
    return parser.parse_args()


def print_paths() -> None:
    print(f"Game file: {GAME_FILE}")
    print(f"Serve root: {ROOT}")
    print(f"Game exists: {GAME_FILE.exists()}")


def run_server(port: int) -> None:
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    with socketserver.TCPServer(("", port), handler) as httpd:
        url = f"http://127.0.0.1:{port}/index.html"
        print(f"Snake game is running: {url}")
        print(f"Serving directory: {ROOT}")

        try:
            webbrowser.open(url)
        except Exception:
            pass

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


def main() -> None:
    args = parse_args()
    if args.where:
        print_paths()
        return

    if not GAME_FILE.exists():
        print_paths()
        raise SystemExit("index.html not found. Please run this script from the project folder.")

    run_server(args.port)


if __name__ == "__main__":
    main()
