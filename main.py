import json
import re
from datetime import datetime
from parser import PARSERS
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from decouple import config


def get_output_dir() -> Path:
    path = Path(config("JSON_OUTPUT_FILE_DIRECTORY", default="."))
    path.mkdir(parents=True, exist_ok=True)
    return path

output_dir = get_output_dir()
OUTPUT_FILE = output_dir / "menu.json"

print(output_dir)
print(OUTPUT_FILE)

SOURCES = [
    {
        "name": "Mairela",
        "url": "https://www.mairella.fi/3-Lounaslista",
        "parser": "mairela_menu"
    },
    {
        "name": "Remar",
        "url": "https://remar.fi/ravintola-portti/",
        "parser": "remar_menu"
    },

    # {
    #     "name": "Ravintola 2",
    #     "url": "https://toinen.fi/lounas",
    #     "parser": "generic_menu"
    # }
]

def fetch(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers, timeout=20)
    r.raise_for_status()
    return BeautifulSoup(r.text, "html.parser")


def main():
    all_data = []

    for src in SOURCES:
        print(f"Retrieving {src['name']}")

        soup = fetch(src["url"])
        parser = PARSERS[src["parser"]]

        menu = parser.parse(soup)

        all_data.append({
            "restaurant": src["name"],
            "url": src["url"],
            "menu": menu
        })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()