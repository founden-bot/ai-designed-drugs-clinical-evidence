#!/usr/bin/env python3
"""Verify all 50 independent AI biology benchmark audits live against EMBL-EBI Europe PMC.

Python 3.9+ standard library only. No third-party packages required.

Usage:
  python3 verify_audits.py
  python3 verify_audits.py --summary
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import csv
import json
import pathlib
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT / "data" / "independent_benchmark_audits.csv"
if not DATA.exists():
    DATA = ROOT / "independent_benchmark_audits.csv"
AGENT = "Mozilla/5.0 (compatible; newscience-audit-verify/1.0)"


def load_rows() -> list[dict[str, str]]:
    with DATA.open(newline="", encoding="utf8") as f:
        return list(csv.DictReader(f))


def check_one(row: dict[str, str]) -> dict:
    pmid = row["pmid"].strip()
    expected_doi = row["doi"].strip().lower()
    q = urllib.parse.urlencode({"query": f"EXT_ID:{pmid} AND SRC:MED", "format": "json", "resultType": "lite"})
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q}"
    req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf8"))
        hits = data.get("resultList", {}).get("result", [])
        if not hits:
            return {"pmid": pmid, "benchmark": row["benchmark"], "status": "not_found"}
        hit = hits[0]
        live_doi = (hit.get("doi") or "").strip().lower()
        return {
            "pmid": pmid,
            "benchmark": row["benchmark"],
            "status": "verified",
            "doi_match": (live_doi == expected_doi) if live_doi else None,
            "live_citations": hit.get("citedByCount"),
            "live_journal": hit.get("journalTitle"),
            "live_year": hit.get("pubYear"),
        }
    except Exception as err:
        return {"pmid": pmid, "benchmark": row["benchmark"], "status": f"error: {err}"}


def print_summary(rows: list[dict[str, str]]) -> None:
    years = collections.Counter(r["year"] for r in rows)
    models = collections.Counter()
    for r in rows:
        for m in [x.strip() for x in r["target_model_labels"].split(";") if x.strip()]:
            models[m] += 1
    print(f"Independent AI Biology Benchmark Audits: {len(rows)} peer-reviewed papers")
    print("By year:", ", ".join(f"{y}: {years[y]}" for y in sorted(years)))
    print("Most-audited AI biology models:")
    for model, cnt in models.most_common(12):
        print(f"  - {model}: {cnt} audits")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", action="store_true", help="Print local dataset summary without network calls")
    args = parser.parse_args()
    rows = load_rows()
    print_summary(rows)
    if args.summary:
        return
    print("\nVerifying all PMIDs against live EMBL-EBI Europe PMC REST API...")
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        results = list(pool.map(check_one, rows))
    verified = [r for r in results if r["status"] == "verified"]
    doi_matches = [r for r in verified if r.get("doi_match") is True]
    missing = [r for r in results if r["status"] != "verified"]
    print(f"Verified in Europe PMC: {len(verified)}/{len(rows)} (exact DOI matches: {len(doi_matches)}/{len(verified)})")
    for m in missing:
        print(f"  [{m['status']}] PMID:{m['pmid']} {m['benchmark']}")


if __name__ == "__main__":
    main()
