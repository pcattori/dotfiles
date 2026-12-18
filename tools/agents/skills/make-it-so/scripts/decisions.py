#!/usr/bin/env python3
"""Check one decision row from stdin and append it to the log at LOG.

Adds "id" and "ts" and prints the id. If the row is malformed, writes nothing,
names each problem, and exits 1.

Usage: decisions.py LOG < row.json
"""

from __future__ import annotations

import json
import os
import sys
import time
from typing import cast

TEXT = ("title", "summary", "motivation", "proposal")
REQUIRED = {"priority", "status", "raised_by", *TEXT}
OPTIONAL = {"evidence", "supersedes"}


def is_text(value: object) -> bool:
    return isinstance(value, str) and value.strip() != ""


def is_text_list(value: object) -> bool:
    return isinstance(value, list) and all(
        is_text(v) for v in cast("list[object]", value)
    )


def problems(row: dict[str, object], ids: set[str]) -> list[str]:
    found = [f"missing field: {f}" for f in sorted(REQUIRED - row.keys())]
    found += [f"unknown field: {f}" for f in sorted(row.keys() - REQUIRED - OPTIONAL)]
    if "priority" in row and row["priority"] not in ("P0", "P1", "P2", "P3"):
        found.append("priority must be P0, P1, P2, or P3")
    if "status" in row and row["status"] not in ("accepted", "declined", "deferred"):
        found.append("status must be accepted, declined, or deferred")
    if "raised_by" in row and not (row["raised_by"] and is_text_list(row["raised_by"])):
        found.append("raised_by must be a non-empty list of names")
    found += [
        f"{f} must be non-empty text" for f in TEXT if f in row and not is_text(row[f])
    ]
    title, proposal = row.get("title"), row.get("proposal")
    if isinstance(title, str) and len(title.split()) > 8:
        found.append("title must be 8 words or fewer")
    if (
        isinstance(proposal, str)
        and proposal.strip()
        and not proposal.rstrip().endswith("?")
    ):
        found.append("proposal must be a question ending in '?'")
    if "evidence" in row and not is_text_list(row["evidence"]):
        found.append("evidence must be a list of references")
    if "supersedes" in row and row["supersedes"] not in ids:
        found.append(f"supersedes names no row in the log: {row['supersedes']!r}")
    return found


def main() -> int:
    if len(sys.argv) != 2:
        sys.exit("Usage: decisions.py LOG < row.json")
    path = os.path.expanduser(sys.argv[1])
    raw = cast(object, json.load(sys.stdin))
    if not isinstance(raw, dict):
        sys.exit("the row must be a JSON object")
    row = cast("dict[str, object]", raw)

    ids: set[str] = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as log:
            logged = [
                cast("dict[str, str]", json.loads(line)) for line in log if line.strip()
            ]
            ids = {r["id"] for r in logged}
    if found := problems(row, ids):
        sys.exit("\n".join(found))

    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    row_id = f"d{len(ids) + 1}"
    row = {"id": row_id, "ts": ts, **row}
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a", encoding="utf-8") as log:
        _ = log.write(json.dumps(row) + "\n")
    print(row_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
