import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from datetime import datetime, timezone
from pathlib import Path

SOURCES = [
    {
        "investor": "三井住友DSアセットマネジメント",
        "url": "https://www.smd-am.co.jp/"
    }
]

KEYWORDS = [
    "議決権",
    "スチュワードシップ",
    "責任投資",
    "行使基準",
    "行使結果",
    "stewardship",
    "proxy voting"
]

def collect_links(source):
    response = requests.get(
        source["url"],
        timeout=30,
        headers={
            "User-Agent": "JapanProxyIntelligence/0.1"
        }
    )
    response.raise_for_status()

    soup = BeautifulSoup(
        response.content, "html.parser"
    )

    results = []
    seen = set()

    for link in soup.find_all("a", href=True):
        title = link.get_text(" ", strip=True)
        url = urljoin(response.url, link["href"])

        if urlparse(url).scheme not in ("http", "https"):
            continue

        if not any(
            word.lower() in title.lower()
            for word in KEYWORDS
        ):
            continue

        if url in seen:
            continue

        seen.add(url)

        results.append({
            "investor": source["investor"],
            "title": title,
            "url": url,
            "collected_at": datetime.now(
                timezone.utc
            ).isoformat()
        })

    return results

def main():
    results = []

    for source in SOURCES:
        print("Collecting:", source["investor"])
        results.extend(collect_links(source))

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

if __name__ == "__main__":
    main()
