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
    normalized = value.strip().lower()
    if normalized in {"true", "1", "yes", "y"}:
        return True
    if normalized in {"false", "0", "no", "n"}:
        return False
    raise ValueError("Expected an explicit true/false value")


def is_reddit_url(value: str) -> bool:
    try:
        parsed = urlparse(value)
        host = (parsed.hostname or "").lower()
        if parsed.scheme not in {"http", "https"} or parsed.username or parsed.password:
            return False
        if parsed.port not in {None, 80, 443}:
            return False
        if host == "redd.it":
            return bool(re.fullmatch(r"/[A-Za-z0-9]+/?", parsed.path))
        if host != "reddit.com" and not host.endswith(".reddit.com"):
            return False
        return bool(re.search(r"/comments/[A-Za-z0-9]+(?:/|$)", parsed.path))
    except ValueError:
        return False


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
        rows = [row for row in rows if (row.get("brand") or "").strip().lower() == args.brand.lower()]
    if not rows:
        raise SystemExit("No rows found for validation")

    invalid_upvotes = []
    invalid_dates = []
    invalid_types = []
    invalid_urls = []
    invalid_booleans = []
    malformed_rows = []
    seen_urls = Counter()
    blank_required = Counter()
    duplicate_texts = Counter()
    communities = set()
    threads = set()
    themes = Counter()
    upvotes = []
    candidate_upvotes = []
    usable_rows = 0

    for index, row in enumerate(rows, start=2):
        if None in row or any(value is None for value in row.values()):
            malformed_rows.append(index)
            row = {key: value or "" for key, value in row.items() if key is not None}
        for field in ("brand", "username", "community", "text", "createdAt", "url", "sourceWindow"):
            if not row[field].strip():
                blank_required[field] += 1
        if row["recordType"].strip().lower() not in {"post", "comment"}:
            invalid_types.append(index)
        if not is_reddit_url(row["url"].strip()):
            invalid_urls.append(index)
        try:
            source = urlparse(row["url"].strip())
            host = (source.hostname or "").lower()
            if host in {"www.reddit.com", "old.reddit.com", "new.reddit.com"}:
                host = "reddit.com"
            source_key = host + source.path.rstrip("/")
        except ValueError:
            source_key = row["url"].strip()
        seen_urls[source_key] += 1
        parsed_booleans = {}
        for field in ("promotionalRisk", "medicalOrSafetyClaim", "quoteCandidate"):
            try:
                parsed_booleans[field] = as_bool(row[field])
            except ValueError:
                invalid_booleans.append({"row": index, "field": field})
                # Unknown risk cannot silently enter the usable evidence count.
                parsed_booleans[field] = field == "promotionalRisk"
        try:
            if not re.fullmatch(r"-?\d+", row["upvotes"].strip()):
                raise ValueError("Upvotes must be an integer")
            score = int(row["upvotes"])
            upvotes.append(score)
        except ValueError:
            invalid_upvotes.append(index)
            score = 0
        try:
            datetime.fromisoformat(row["createdAt"].replace("Z", "+00:00"))
        except ValueError:
            invalid_dates.append(index)
        communities.add(row["community"].strip())
        if is_reddit_url(row["url"].strip()):
            threads.add(reddit_thread(row["url"]))
        normalized_text = " ".join(row["text"].lower().split())
        duplicate_texts[normalized_text] += 1
        excluded = parsed_booleans["promotionalRisk"]
        if not excluded:
            for theme in re.split(r"[;|]", row["themes"]):
                if theme.strip():
                    themes[theme.strip()] += 1
        if not excluded:
            usable_rows += 1
        if parsed_booleans["quoteCandidate"] and not excluded:
            candidate_upvotes.append(score)

    duplicates = sum(count - 1 for count in duplicate_texts.values() if count > 1)
    duplicate_urls = sum(count - 1 for count in seen_urls.values() if count > 1)
    issues = any((invalid_upvotes, invalid_dates, blank_required, invalid_types,
                  invalid_urls, invalid_booleans, malformed_rows, duplicates, duplicate_urls))
    summary = {
        "status": "review" if issues else "pass",
        "file": str(args.csv_path),
        "records": len(rows),
        "usable_records": usable_rows,
        "threads": len({item for item in threads if item}),
        "communities": len({item for item in communities if item}),
        "promotional_risk_records": len(rows) - usable_rows,
        "exact_duplicate_text_rows": duplicates,
        "duplicate_url_rows": duplicate_urls,
        "counts_ready_for_analysis": not issues,
        "quote_candidates": len(candidate_upvotes),
        "quote_candidates_with_5_plus_upvotes": sum(score >= 5 for score in candidate_upvotes),
        "records_with_25_plus_upvotes": sum(score >= 25 for score in upvotes),
        "top_themes": themes.most_common(10),
        "blank_required_fields": dict(blank_required),
        "invalid_upvote_rows": invalid_upvotes,
        "invalid_date_rows": invalid_dates,
        "invalid_record_type_rows": invalid_types,
        "invalid_url_rows": invalid_urls,
        "invalid_boolean_fields": invalid_booleans,
        "malformed_csv_rows": malformed_rows,
    }
    print(json.dumps(summary, indent=2))
    return 0 if summary["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
