#!/usr/bin/env python3
"""Search the bundled UI guidance using English words and Chinese topic tags."""

import argparse
import json
import math
from pathlib import Path
import re
import sys
import unicodedata

SKILL_ROOT = Path(__file__).resolve().parents[1]
DOMAINS = {
    "workflow": "workflows.md",
    "visual": "visuals.md",
    "component": "components.md",
    "chart": "data-views.md",
    "stack": "stacks.md",
}
WORD_PATTERN = re.compile(r"[a-z0-9]+(?:[.-][a-z0-9]+)*")
HAN_PATTERN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]+")
ENTRY_PATTERN = re.compile(r"^## ([a-z0-9-]+) \| (.+)$", re.MULTILINE)
TAG_PATTERN = re.compile(r"^<!-- tags: (.+) -->\n?", re.MULTILINE)
GENERIC_TERMS = frozenset({
    "a", "an", "and", "app", "build", "component", "create", "design", "for",
    "help", "interface", "of", "page", "please", "redesign", "review", "screen",
    "the", "to", "ui", "ux", "web",
})


def normalize(text):
    return unicodedata.normalize("NFKC", text).casefold()


def terms(text):
    normalized = normalize(text)
    return (set(WORD_PATTERN.findall(normalized)) - GENERIC_TERMS) | set(HAN_PATTERN.findall(normalized))


def load_entries():
    entries = []
    for domain, filename in DOMAINS.items():
        relative_path = Path("references") / "library" / filename
        content = (SKILL_ROOT / relative_path).read_text(encoding="utf-8")
        headings = list(ENTRY_PATTERN.finditer(content))
        for position, heading in enumerate(headings):
            end = headings[position + 1].start() if position + 1 < len(headings) else len(content)
            body = content[heading.end():end].strip()
            tag = TAG_PATTERN.search(body)
            if tag is None:
                raise ValueError(f"Missing search tags for {heading.group(1)}")
            entries.append({
                "id": heading.group(1),
                "domain": domain,
                "title": heading.group(2),
                "reference": relative_path.as_posix(),
                "guidance": TAG_PATTERN.sub("", body).strip(),
                "title_terms": terms(heading.group(2)),
                "tag_terms": terms(tag.group(1)),
            })
    return entries


def search(query, domain=None, limit=3):
    entries = [entry for entry in load_entries() if domain is None or entry["domain"] == domain]
    normalized_query = normalize(query)
    query_terms = set(WORD_PATTERN.findall(normalized_query)) - GENERIC_TERMS
    vocabulary = set().union(*(entry["title_terms"] | entry["tag_terms"] for entry in entries))
    for word in sorted(query_terms - vocabulary):
        candidates = (word[:-3] + "y", word[:-2], word[:-1])
        endings = ("ies", "es", "s")
        for ending, candidate in zip(endings, candidates):
            if word.endswith(ending) and candidate in vocabulary:
                query_terms.discard(word)
                query_terms.add(candidate)
                break
    for entry in entries:
        for term in entry["title_terms"] | entry["tag_terms"]:
            if HAN_PATTERN.fullmatch(term) and term in normalized_query:
                query_terms.add(term)
    frequencies = {
        term: sum(term in entry["title_terms"] | entry["tag_terms"] for entry in entries)
        for term in query_terms
    }
    results = []
    for entry in entries:
        matched = query_terms & (entry["title_terms"] | entry["tag_terms"])
        if not matched:
            continue
        score = sum(
            math.log(1 + len(entries) / frequencies[term]) *
            (2 if term in entry["title_terms"] else 1)
            for term in sorted(matched)
        )
        results.append({
            key: entry[key] for key in ("id", "domain", "title", "reference", "guidance")
        } | {"matched_terms": sorted(matched), "score": round(score, 6)})
    results.sort(key=lambda result: (-result["score"], result["id"]))
    return results[:limit]


def result_limit(value):
    number = int(value)
    if not 1 <= number <= 10:
        raise argparse.ArgumentTypeError("limit must be between 1 and 10")
    return number


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="One UI decision or behavior, in English or Chinese.")
    parser.add_argument("--domain", choices=DOMAINS, help="Search one part of the library.")
    parser.add_argument("--limit", type=result_limit, default=3)
    parser.add_argument("--json", action="store_true", help="Return structured results.")
    args = parser.parse_args()
    if not args.query.strip():
        parser.error("query must contain a UI topic")
    try:
        results = search(args.query, args.domain, args.limit)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not read the bundled UI library. {error}\n")

    response = {"query": args.query, "domain": args.domain, "matched": bool(results), "results": results}
    if args.json:
        print(json.dumps(response, ensure_ascii=False, indent=2))
        return
    if not results:
        print("No matching entry. Use the workflow guide and describe any remaining assumptions.")
        return
    for result in results:
        print(f"## {result['title']}")
        print(f"Entry {result['id']} | Domain {result['domain']}")
        print(f"Source {result['reference']}")
        print(f"Matched terms {', '.join(result['matched_terms'])}\n")
        print(result["guidance"])
        print()


if __name__ == "__main__":
    main()
