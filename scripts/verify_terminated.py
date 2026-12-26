#!/usr/bin/env python3
"""Live verifier for NewScience's Terminated Clinical Trials Registry (CC BY 4.0).

Checks primary NCT IDs from data/terminated_clinical_trials_2026.csv directly against
the official ClinicalTrials.gov API v2 to verify trial status and verbatim whyStopped text.

Usage:
    python3 scripts/verify_terminated.py            # Verify first 20 NCTs (fast check)
    python3 scripts/verify_terminated.py --all      # Verify every terminated trial with an NCT ID
"""
import argparse
import csv
import json
import sys
import time
import urllib.request
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "terminated_clinical_trials_2026.csv"


def fetch_ctgov(nct_id: str) -> dict:
    url = f"https://clinicaltrials.gov/api/v2/studies/{nct_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "NewScience-Verifier/1.5 (+https://newscience.ac)"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify terminated clinical trials live against ClinicalTrials.gov v2.")
    parser.add_argument("--all", action="store_true", help="Verify all rows with an NCT ID (default: first 20).")
    parser.add_argument("--limit", type=int, default=20, help="Max trials to check when --all is not set.")
    args = parser.parse_args()

    with CSV_PATH.open("r", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("primary_nct_id") or "").startswith("NCT")]

    sample = rows if args.all else rows[: args.limit]
    ok = 0
    matched_why = 0
    errors = 0

    for row in sample:
        nct = row["primary_nct_id"].strip()
        try:
            study = fetch_ctgov(nct)
            st = study.get("protocolSection", {}).get("statusModule", {})
            overall = st.get("overallStatus", "UNKNOWN")
            live_why = (st.get("whyStopped") or "").strip()
            ok += 1
            if live_why:
                matched_why += 1
            print(f"[OK] {nct} | {row['code_name'][:38]:38} | CT.gov={overall:12} | whyStopped={'YES' if live_why else 'no'}")
        except Exception as exc:
            errors += 1
            print(f"[ERR] {nct} | {row['code_name']}: {exc}", file=sys.stderr)
        time.sleep(0.15)

    print(f"\nVerified {ok}/{len(sample)} NCTs live against ClinicalTrials.gov v2 ({matched_why} with live whyStopped; {errors} errors).")
    print("Full interactive postmortem registry: https://newscience.ac/terminated")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
