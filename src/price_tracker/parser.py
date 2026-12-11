import re
import requests
from bs4 import BeautifulSoup


class ParseError(Exception):
    pass


def fetch_html(url: str, timeout: int = 10) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        )
    }
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        raise ParseError(f"Не удалось загрузить страницу: {e}") from e


def extract_price(text: str) -> float | None:
    if not text:
        return None
    cleaned = re.sub(r"[^\d,.]", "", text.replace(" ", "").replace("\xa0", ""))
    cleaned = cleaned.replace(",", ".")
    try:
        return float(cleaned)
    except ValueError:
        return None


def parse_product(url: str, title_selector: str, price_selector: str) -> dict:
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")

    title_el = soup.select_one(title_selector)
    price_el = soup.select_one(price_selector)

    if title_el is None:
        raise ParseError(f"Не найден элемент заголовка по селектору: {title_selector}")
    if price_el is None:
        raise ParseError(f"Не найден элемент цены по селектору: {price_selector}")

    title = title_el.get_text(strip=True)
    price = extract_price(price_el.get_text(strip=True))

    if price is None:
        raise ParseError(f"Не удалось извлечь число из текста цены: {price_el.get_text(strip=True)!r}")

    return {"url": url, "title": title, "price": price}
