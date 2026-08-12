#!/usr/bin/env python3
"""Validate a normalized Reddit voice-of-customer CSV and print a JSON summary."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse


REQUIRED_COLUMNS = {
    "recordType",
    "brand",
    "username",
    "community",
    "postTitle",
    "text",
    "upvotes",
    "createdAt",
    "url",
    "sourceWindow",
    "promotionalRisk",
    "medicalOrSafetyClaim",
    "sentimentDirection",
    "themes",
    "competitorsMentioned",
    "quoteCandidate",
}


def as_bool(value: str) -> bool:
    return value.strip().lower() in {"true", "1", "yes", "y"}


def reddit_thread(url: str) -> str:
    parsed = urlparse(url)
    parts = [part for part in parsed.path.split("/") if part]
    if "comments" in parts:
        index = parts.index("comments")
        return "/".join(parts[: min(index + 3, len(parts))])
    return parsed.path.rstrip("/")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--brand")
    args = parser.parse_args()

    with args.csv_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = sorted(REQUIRED_COLUMNS - columns)
        if missing:
            raise SystemExit(f"Missing required columns: {', '.join(missing)}")
        rows = list(reader)

    if args.brand:
        rows = [row for row in rows if row["brand"].strip().lower() == args.brand.lower()]
    if not rows:
        raise SystemExit("No rows found for validation")

    invalid_upvotes = []
    invalid_dates = []
    blank_required = Counter()
    duplicate_texts = Counter()
    communities = set()
    threads = set()
    themes = Counter()
    upvotes = []
    candidate_upvotes = []
    usable_rows = 0

    for index, row in enumerate(rows, start=2):
        for field in ("brand", "username", "community", "text", "createdAt", "url"):
            if not row[field].strip():
                blank_required[field] += 1
        try:
            score = int(float(row["upvotes"] or 0))
            upvotes.append(score)
        except ValueError:
            invalid_upvotes.append(index)
            score = 0
        try:
            datetime.fromisoformat(row["createdAt"].replace("Z", "+00:00"))
        except ValueError:
            invalid_dates.append(index)
        communities.add(row["community"].strip())
        threads.add(reddit_thread(row["url"]))
        normalized_text = " ".join(row["text"].lower().split())
        duplicate_texts[normalized_text] += 1
        for theme in re.split(r"[;|]", row["themes"]):
            if theme.strip():
                themes[theme.strip()] += 1
        excluded = as_bool(row["promotionalRisk"])
        if not excluded:
            usable_rows += 1
        if as_bool(row["quoteCandidate"]) and not excluded:
            candidate_upvotes.append(score)

    duplicates = sum(count - 1 for count in duplicate_texts.values() if count > 1)
    summary = {
        "status": "pass" if not invalid_upvotes and not invalid_dates and not blank_required else "review",
        "file": str(args.csv_path),
        "records": len(rows),
        "usable_records": usable_rows,
        "threads": len({item for item in threads if item}),
        "communities": len({item for item in communities if item}),
        "promotional_risk_records": len(rows) - usable_rows,
        "exact_duplicate_text_rows": duplicates,
        "quote_candidates": len(candidate_upvotes),
        "quote_candidates_with_5_plus_upvotes": sum(score >= 5 for score in candidate_upvotes),
        "records_with_25_plus_upvotes": sum(score >= 25 for score in upvotes),
        "top_themes": themes.most_common(10),
        "blank_required_fields": dict(blank_required),
        "invalid_upvote_rows": invalid_upvotes,
        "invalid_date_rows": invalid_dates,
    }
    print(json.dumps(summary, indent=2))
    return 0 if summary["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
