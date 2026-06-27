from bs4 import BeautifulSoup


class BaseParser:
    def parse(self, soup: BeautifulSoup):
        raise NotImplementedError("Parser missing")