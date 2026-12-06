import json
import operator
from pathlib import Path

OPERATORS = {
    "<": operator.lt,
    "<=": operator.le,
    ">": operator.gt,
    ">=": operator.ge,
    "==": operator.eq,
    "!=": operator.ne
}

def evaluate_rule(rule, company):

    result = {
        "rule_id": rule["rule_id"],
        "category": rule["category"],
        "condition": rule["condition"],
        "metric": rule["metric"],
        "threshold": rule["threshold"],
        "source": rule.get("source"),
        "page": rule.get("page")
    }

    if company["proposal_type"] not in rule["targets"]:
        result["status"] = "適用対象外"
        return result

    value = company.get(rule["metric"])
    result["actual_value"] = value

    if value is None:
        result["status"] = "判定不能"
        return result

    compare = OPERATORS[rule["operator"]]

    if compare(value, rule["threshold"]):

        if rule.get("requires_exception_review"):
            result["status"] = "抵触候補・例外確認必要"
        else:
            result["status"] = "抵触"

    else:
        result["status"] = "非抵触"

    return result


def main():

    rules = json.loads(
        Path("rules.json").read_text(
            encoding="utf-8"
        )
    )

    company = json.loads(
        Path("company.json").read_text(
            encoding="utf-8"
        )
    )

    results = [
        evaluate_rule(rule, company)
        for rule in rules
    ]

    summary = {}

    for result in results:
        status = result["status"]
        summary[status] = summary.get(status, 0) + 1

    report = {
        "company": company["company_name"],
        "investor": company["investor"],
        "demo": company.get("demo", False),
        "total_rules": len(results),
        "summary": summary,
        "results": results
    }

    Path("data").mkdir(exist_ok=True)

    Path("data/analysis.json").write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print(json.dumps(
        report,
        ensure_ascii=False,
        indent=2
    ))


if __name__ == "__main__":
    main()
