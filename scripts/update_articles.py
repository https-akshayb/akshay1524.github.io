#!/usr/bin/env python3
from datetime import datetime
from email.utils import parsedate_to_datetime
import json
import urllib.request
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
from pathlib import Path


FEED_URL = "https://akshay1524.wordpress.com/feed/"
OUTPUT = Path(__file__).resolve().parents[1] / "articles.json"
ATOM = "{http://www.w3.org/2005/Atom}"


def text(element, path):
    child = element.find(path)
    return child.text.strip() if child is not None and child.text else ""


def iso_date(value):
    if not value:
        return ""
    try:
        return parsedate_to_datetime(value).isoformat()
    except (TypeError, ValueError):
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00")).isoformat()
        except ValueError:
            return ""


def read_articles(feed):
    root = ET.fromstring(feed)
    entries = root.findall(f".//{ATOM}entry")
    if entries:
        articles = []
        for entry in entries:
            link = next((node.get("href") for node in entry.findall(f"{ATOM}link")
                         if node.get("rel", "alternate") == "alternate"), "")
            articles.append({
                "title": text(entry, f"{ATOM}title"),
                "url": link,
                "date": iso_date(text(entry, f"{ATOM}published") or text(entry, f"{ATOM}updated")),
            })
    else:
        articles = [
            {
                "title": text(item, "title"),
                "url": text(item, "link"),
                "date": iso_date(text(item, "pubDate")),
            }
            for item in root.findall(".//item")
        ]
    return [
        article for article in articles
        if article["title"] and urlparse(article["url"]).scheme == "https"
        and urlparse(article["url"]).netloc
    ][:5]


def main():
    request = urllib.request.Request(
        FEED_URL,
        headers={"User-Agent": "akshay1524.github.io RSS updater"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        articles = read_articles(response.read())
    OUTPUT.write_text(json.dumps(articles, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
