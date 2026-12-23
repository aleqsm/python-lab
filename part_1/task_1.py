from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup
import requests


URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0"}
BASE_DIR = Path(__file__).resolve().parent
OUT_FILE = BASE_DIR / "books_result.json"
TIMEOUT = (5, 10)

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def fetch_html(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    resp.raise_for_status()
    return resp.text


def parse_price(text: str):
    if not text:
        return None
    m = re.search(r"\d+(?:\.\d+)?", text)
    return float(m.group(0)) if m else None


def parse_books(html: str):
    soup = BeautifulSoup(html, "html.parser")
    books = []

    for card in soup.select("article.product_pod"):
        title_el = card.select_one("h3 a")
        price_el = card.select_one(".price_color")
        stock_el = card.select_one(".instock.availability")
        rating_el = card.select_one("p.star-rating")

        title = title_el.get("title", "").strip() if title_el else ""
        if not title:
            continue

        href = title_el.get("href", "") if title_el else ""
        link = urljoin(URL, href) if href else ""
        price_raw = price_el.get_text(strip=True) if price_el else ""
        price = parse_price(price_raw)
        stock = " ".join(stock_el.get_text(" ", strip=True).split()) if stock_el else ""

        rating = None
        if rating_el:
            for cls in rating_el.get("class", []):
                if cls in RATING_MAP:
                    rating = RATING_MAP[cls]
                    break

        books.append({
            "title": title,
            "price_raw": price_raw,
            "price": price,
            "rating": rating,
            "availability": stock,
            "url": link,
        })

    return books


def analyze_books(books):
    priced = [b for b in books if b["price"] is not None]
    prices = [b["price"] for b in priced]

    cheapest = min(priced, key=lambda x: x["price"]) if priced else None
    most_expensive = max(priced, key=lambda x: x["price"]) if priced else None

    ratings = [b["rating"] for b in books if b["rating"] is not None]
    top_rating, top_rating_count = (
        Counter(ratings).most_common(1)[0] if ratings else (None, 0)
    )

    return {
        "total_books": len(books),
        "min_price": min(prices) if prices else None,
        "max_price": max(prices) if prices else None,
        "avg_price": round(sum(prices) / len(prices), 2) if prices else None,
        "most_common_rating": top_rating,
        "most_common_rating_count": top_rating_count,
        "cheapest_book": cheapest,
        "most_expensive_book": most_expensive,
    }


def main():
    html = fetch_html(URL)
    books = parse_books(html)
    stats = analyze_books(books)

    result = {"stats": stats, "books": books}
    OUT_FILE.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Всего книг:", stats["total_books"])
    print("Мин. цена:", stats["min_price"])
    print("Макс. цена:", stats["max_price"])
    print("Средняя цена:", stats["avg_price"])
    print("Самый частый рейтинг:", stats["most_common_rating"], f"({stats['most_common_rating_count']} шт.)")
    if stats["cheapest_book"]:
        print("Самая дешёвая:", stats["cheapest_book"]["title"], stats["cheapest_book"]["price"])
    if stats["most_expensive_book"]:
        print("Самая дорогая:", stats["most_expensive_book"]["title"], stats["most_expensive_book"]["price"])
    print("Сохранено в:", OUT_FILE)


if __name__ == "__main__":
    main()
