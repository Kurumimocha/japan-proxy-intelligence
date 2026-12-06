import json
from pathlib import Path

def main():
    report = json.loads(
        Path("data/analysis.json").read_text(
            encoding="utf-8"
        )
    )

    lines = [
        "# 議決権行使・反対理由分析",
        "",
        "## 分析対象",
        "",
        f"企業名：{report['company']}",
        f"機関投資家：{report['investor']}",
        f"検証基準数：{report['total_rules']}",
        ""
    ]

    if report.get("demo"):
        lines.append(
            "※架空データによる動作確認です。"
        )

    lines.extend([
        "",
        "## 判定結果の集計",
        ""
    ])

    for status, count in report["summary"].items():
        lines.append(f"- {status}：{count}件")

    lines.extend([
        "",
        "## 反対理由の候補",
        ""
    ])

    candidates = [
        r for r in report["results"]
        if r["status"].startswith("抵触")
    ]

    if not candidates:
        lines.append("抵触候補なし")

    for r in candidates:
        lines.extend([
            f"### {r['category']}",
            f"- 判断基準：{r['condition']}",
            f"- 実績値：{r.get('actual_value')}",
            f"- 判定：{r['status']}",
            f"- 出典：{r.get('source')}",
            f"- ページ：{r.get('page')}",
            ""
        ])

    lines.extend([
        "## 全基準の検証結果",
        "",
        "| 分類 | 判断基準 | 実績値 | 判定 |",
        "|---|---|---|---|"
    ])

    for r in report["results"]:
        lines.append(
            f"| {r['category']} "
            f"| {r['condition']} "
            f"| {r.get('actual_value', '不明')} "
            f"| {r['status']} |"
        )

    lines.extend([
        "",
        "## 留意事項",
        "",
        "基準への抵触は反対理由の候補であり、"
        "実際の反対理由を確定するものではありません。",
        "判定不能や例外規定については追加調査が必要です。"
    ])

    text = "\n".join(lines)

    Path("data/report.md").write_text(
        text,
        encoding="utf-8"
    )

    with open(
        "/dev/stdout", "w", encoding="utf-8"
    ) as f:
        f.write(text + "\n")

    import os

    summary = os.environ.get("GITHUB_STEP_SUMMARY")

    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(text + "\n")

if __name__ == "__main__":
    main()
