import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://www.smd-am.co.jp"

SOURCES = [
    BASE + "/corporate/responsible_investment/",
    BASE + "/corporate/responsible_investment/voting/",
    BASE + "/corporate/responsible_investment/voting/report/"
]

KEYWORDS = [
    "議決権",
    "判断基準",
    "行使結果",
    "改定",
    "別紙",
    "Excel",
    "PDF"
]

def main():
    results = []
    seen = set()

    for source in SOURCES:
        print("Checking:", source)

        response = requests.get(
            source,
            timeout=30,
            headers={
                "User-Agent": "JapanProxyIntelligence/0.2"
            }
        )
        response.raise_for_status()

        soup = BeautifulSoup(
            response.content,
            "html.parser"
        )

        for link in soup.find_all("a", href=True):
            title = link.get_text(" ", strip=True)
            url = urljoin(response.url, link["href"])
            parsed = urlparse(url)

            if parsed.scheme != "https":
                continue

            if parsed.hostname not in (
                "www.smd-am.co.jp",
                "ivswww.smd-am.co.jp"
            ):
                continue

            is_document = parsed.path.lower().endswith(
                (".pdf", ".xlsx", ".xls", ".csv")
            )

            is_relevant = any(
                word.lower() in title.lower()
                for word in KEYWORDS
            )

            if not (is_document or is_relevant):
                continue

            if url in seen:
                continue

            seen.add(url)

            results.append({
                "investor": "三井住友DSアセットマネジメント",
                "title": title,
                "url": url,
                "source_page": source,
                "collected_at": datetime.now(
                    timezone.utc
                ).isoformat()
            })

    Path("data").mkdir(exist_ok=True)

    with open(
        "data/policy_links.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            results,
            f,
            ensure_ascii=False,
            indent=2
        )

    print("Collected links:", len(results))

    for item in results:
        print(item["title"], item["url"])

    if not results:
        raise RuntimeError("No links collected.")

if __name__ == "__main__":
    main()
