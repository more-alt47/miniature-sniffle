"""Summarize local deployment records without deploying any resources."""

import argparse
from collections import Counter
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--environment", help="Only report releases in this environment")
    args = parser.parse_args()
    records = json.loads(args.input.read_text())
    if not isinstance(records, list) or not all(
        isinstance(row, dict)
        and all(isinstance(row.get(key), str) and row[key] for key in ("service", "environment"))
        and row.get("state") in ("passed", "failed", "pending") for row in records
    ):
        parser.error("expected service, environment, and state passed/failed/pending")
    if args.environment is not None:
        records = [row for row in records if row["environment"] == args.environment]
    states = Counter(row["state"] for row in records)
    failed = sorted({row["service"] for row in records if row["state"] == "failed"})
    print(json.dumps({"releases": len(records), "states": dict(sorted(states.items())), "failed_services": failed}, indent=2))


if __name__ == "__main__":
    main()
