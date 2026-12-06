import json
import requests
import hashlib
from pathlib import Path
from io import BytesIO
from pypdf import PdfReader
from urllib.parse import urlparse
from datetime import datetime, timezone

DATA = Path("data")

def main():
    links = json.loads(
        (DATA / "policy_links.json").read_text(
            encoding="utf-8"
        )
    )

    documents = []

    for item in links:
        url = item["url"]
        title = item["title"]
        parsed = urlparse(url)

        if not parsed.path.lower().endswith(".pdf"):
            continue

        if parsed.hostname not in (
            "www.smd-am.co.jp",
            "ivswww.smd-am.co.jp"
        ):
            continue

        if not any(
            word in title
            for word in ["判断基準", "行使基準"]
        ):
            continue

        documents.append(item)

    print("Policy PDF candidates:", len(documents))

    DATA.mkdir(exist_ok=True)

    (DATA / "policy_documents.json").write_text(
        json.dumps(
            documents,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    for item in documents:
        print(item["title"])
        print(item["url"])

    if not documents:
        raise RuntimeError("No policy PDFs found.")

if __name__ == "__main__":
    main()
