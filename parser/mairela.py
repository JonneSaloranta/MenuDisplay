from .base import BaseParser


class MairelaMenuParser(BaseParser):

    def parse(self, soup):
        menu_div = soup.find("div", class_="menu")
        if menu_div is None:
            raise Exception("No menu found!")

        result = []

        for section in menu_div.find_all("section"):
            time_tag = section.find("time")
            p_tag = section.find("p")

            if not time_tag or not p_tag:
                continue

            rows = p_tag.get_text("\n", strip=True).split("\n")
            rows = [r.strip() for r in rows if r.strip()]

            foods = []
            for row in rows:
                if row.startswith("Huom"):
                    break
                foods.append(row)

            result.append({
                "date": time_tag.get("datetime"),
                "day": time_tag.get_text(strip=True),
                "menu": foods
            })

        return result