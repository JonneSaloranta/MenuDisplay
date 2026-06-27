import re
from datetime import datetime

from .base import BaseParser


class RemarMenuParser(BaseParser):

    def parse(self, soup):
        result = []

        for day in soup.select("div.fp-hl-inner"):

            title = day.select_one("h2.fp-hl-title")
            if not title:
                continue

            title_text = title.get_text(" ", strip=True)

            match = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", title_text)

            if match:
                d, m, y = match.groups()
                date = datetime.strptime(
                    f"{d}.{m}.{y}",
                    "%d.%m.%Y"
                ).strftime("%Y-%m-%d")
            else:
                date = None

            menu = [
                p.get_text(" ", strip=True)
                for p in day.find_all("p")
                if p.get_text(strip=True)
            ]

            result.append({
                "date": date,
                "day": title_text,
                "menu": menu
            })

        return result