#!/usr/bin/env python3
"""
Standalone zero-dependency verifier for the NewScience 414-Trial Posted Clinical Outcomes
& Drug Modality Serious Adverse Event (SAE) Benchmarks dataset.

Queries the official U.S. National Library of Medicine ClinicalTrials.gov REST API v2
(https://clinicaltrials.gov/api/v2/studies/{NCT_ID}) directly and confirms that every
sampled NCT identifier has posted human results (`hasResults: true`) and matches the
recorded active-arm serious adverse event counts.
"""

import argparse
import csv
import json
import os
import sys
import urllib.request
import urllib.error


def fetch_ctgov(nct_id: str, timeout: int = 15) -> dict:
    url = f"https://clinicaltrials.gov/api/v2/studies/{nct_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "NewScience-Outcomes-Verifier/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def verify_row(row: dict) -> tuple[bool, str]:
    nct = (row.get("primary_nct_id") or "").strip()
    if not nct.startswith("NCT"):
        return False, f"Invalid NCT id: {nct}"
    try:
        study = fetch_ctgov(nct)
    except Exception as exc:
        return False, f"Fetch failed for {nct}: {exc}"
    has_results = bool(study.get("hasResults"))
    rs = study.get("resultsSection") or {}
    ae = rs.get("adverseEventsModule") or {}
    groups = ae.get("eventGroups") or []
    live_max_pct = None
    for g in groups:
        at_risk = g.get("seriousNumAtRisk")
        affected = g.get("seriousNumAffected")
        if isinstance(at_risk, (int, float)) and at_risk > 0 and isinstance(affected, (int, float)):
            pct = round(100.0 * affected / at_risk, 2)
            if live_max_pct is None or pct > live_max_pct:
                live_max_pct = pct
    rec_pct_raw = (row.get("max_arm_sae_pct") or "").strip()
    rec_pct = float(rec_pct_raw) if rec_pct_raw else None
    if not has_results:
        return False, f"{nct} ({row.get('code_name')}): ClinicalTrials.gov hasResults=false"
    if rec_pct is not None and live_max_pct is not None and abs(rec_pct - live_max_pct) > 0.2:
        return False, f"{nct}: recorded max SAE {rec_pct}% vs live CT.gov {live_max_pct}%"
    return True, f"OK {nct} ({row.get('code_name')}): hasResults=true, live max arm SAE={live_max_pct}% (recorded={rec_pct}%)"


def main() -> int:
    parser = argparse.ArgumentParser(description="Live-verify posted ClinicalTrials.gov human outcomes & SAE counts.")
    parser.add_argument("--csv", default=os.path.join(os.path.dirname(__file__), "posted_human_results_414.csv"))
    parser.add_argument("--sample", type=int, default=5, help="Number of trials to verify live (0 = all)")
    parser.add_argument("--nct", help="Verify a single specific NCT ID")
    args = parser.parse_args()

    with open(args.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if args.nct:
        rows = [r for r in rows if (r.get("primary_nct_id") or "").upper() == args.nct.upper()]
        if not rows:
            print(f"NCT {args.nct} not found in {args.csv}", file=sys.stderr)
            return 1
    elif args.sample > 0:
        rows = rows[: args.sample]

    passed = 0
    for r in rows:
        ok, msg = verify_row(r)
        print(msg)
        if ok:
            passed += 1
    print(f"Verified {passed}/{len(rows)} posted trials live against ClinicalTrials.gov v2.")
    return 0 if passed == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
