from collections import Counter
import json
import re
import requests
from bs4 import BeautifulSoup


URL = "https://afisha.relax.by/conserts/minsk/"
HEADERS = {"User-Agent": "Mozilla/5.0"}
OUT_FILE = "concerts_result.json"


def fetch_html(url):
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    return resp.text


def parse_price(text):
    if not text:
        return None
    nums = re.findall(r"\d+(?:[.,]\d+)?", text.replace(" ", ""))
    if not nums:
        return None
    vals = [float(x.replace(",", ".")) for x in nums]
    return min(vals)


def parse_detail(url, cache):
    if not url:
        return "", ""
    if url in cache:
        return cache[url]

    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")
    price_raw = ""
    age = ""

    for li in soup.select("li"):
        name_el = li.select_one(".b-afisha_cinema_description_table_name")
        desc_el = li.select_one(".b-afisha_cinema_description_table_desc")
        if not name_el or not desc_el:
            continue
        label = name_el.get_text(" ", strip=True)
        value = desc_el.get_text(" ", strip=True)
        if "Стоимость" in label:
            price_raw = value
        elif "Возраст" in label:
            age = value

    cache[url] = (price_raw, age)
    return price_raw, age


def parse_events(html):
    soup = BeautifulSoup(html, "html.parser")
    day_blocks = soup.select(".schedule__list.schedule-place-card")
    events = []
    cache = {}

    for block in day_blocks:
        date_el = block.select_one(".schedule-place-card__date")
        date_str = " ".join(date_el.get_text(" ", strip=True).split()) if date_el else ""

        for item in block.select(".schedule__item"):
            link_el = item.select_one("a.schedule__event-link")
            title_el = item.select_one(".schedule__event-title")
            place_el = item.select_one("a.schedule__place-link")
            time_els = item.select(".schedule__seance-time")

            title = title_el.get_text(" ", strip=True) if title_el else ""
            if not title:
                continue

            times = ", ".join(t.get_text(" ", strip=True) for t in time_els if t.get_text(strip=True))
            dt = f"{date_str} {times}".strip()
            place = place_el.get_text(" ", strip=True) if place_el else ""
            detail_url = link_el.get("href", "") if link_el else ""

            price_raw, age = parse_detail(detail_url, cache)
            price = parse_price(price_raw)

            events.append({
                "title": title,
                "datetime": dt,
                "venue": place,
                "price_raw": price_raw,
                "price": price,
                "age": age,
            })

    return events


def analyze_events(events):
    priced = [e for e in events if e["price"] is not None]
    prices = [e["price"] for e in priced]

    min_price = min(prices) if prices else None
    max_price = max(prices) if prices else None
    avg_price = round(sum(prices) / len(prices), 2) if prices else None

    cheapest = min(priced, key=lambda x: x["price"]) if priced else None
    most_expensive = max(priced, key=lambda x: x["price"]) if priced else None

    venues = [e["venue"] for e in events if e["venue"]]
    top_venue = None
    top_venue_count = 0
    if venues:
        top_venue, top_venue_count = Counter(venues).most_common(1)[0]

    return {
        "total_events": len(events),
        "min_price": min_price,
        "max_price": max_price,
        "avg_price": avg_price,
        "busiest_venue": top_venue,
        "busiest_venue_events": top_venue_count,
        "cheapest_event": cheapest,
        "most_expensive_event": most_expensive,
    }


def main():
    html = fetch_html(URL)
    events = parse_events(html)
    stats = analyze_events(events)

    result = {
        "stats": stats,
        "events": events,
    }

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print("Всего событий:", stats["total_events"])
    print("Мин. цена:", stats["min_price"])
    print("Макс. цена:", stats["max_price"])
    print("Средняя цена:", stats["avg_price"])
    print("Самая загруженная площадка:", stats["busiest_venue"], stats["busiest_venue_events"])
    if stats["cheapest_event"]:
        print("Самый дешевый билет:", stats["cheapest_event"]["title"], stats["cheapest_event"]["price"])
    if stats["most_expensive_event"]:
        print("Самый дорогой билет:", stats["most_expensive_event"]["title"], stats["most_expensive_event"]["price"])
    print("Сохранено в:", OUT_FILE)


if __name__ == "__main__":
    main()
