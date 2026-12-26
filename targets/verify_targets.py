#!/usr/bin/env python3
"""
Standalone zero-dependency verifier for the NewScience 177 Head-to-Head Biological
Target & Pathway Clusters dataset.

Samples programs with NCT identifiers from target_cluster_programs.csv and checks
each trial live against ClinicalTrials.gov REST API v2.
"""

import argparse
import csv
import json
import os
import sys
import urllib.request


def fetch_ctgov(nct_id: str, timeout: int = 15) -> dict:
    url = f"https://clinicaltrials.gov/api/v2/studies/{nct_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "NewScience-Targets-Verifier/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Live-verify NCT identifiers inside target_cluster_programs.csv")
    parser.add_argument("--csv", default=os.path.join(os.path.dirname(__file__), "target_cluster_programs.csv"))
    parser.add_argument("--sample", type=int, default=5)
    parser.add_argument("--cluster", help="Filter to a single cluster_id (e.g. tyk2)")
    args = parser.parse_args()

    with open(args.csv, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("primary_nct_id") or "").startswith("NCT")]

    if args.cluster:
        rows = [r for r in rows if r.get("cluster_id") == args.cluster]
    seen = set()
    uniq = []
    for r in rows:
        nct = r["primary_nct_id"].strip()
        if nct not in seen:
            seen.add(nct)
            uniq.append(r)

    if args.sample > 0:
        uniq = uniq[: args.sample]

    passed = 0
    for r in uniq:
        nct = r["primary_nct_id"].strip()
        try:
            study = fetch_ctgov(nct)
            ps = study.get("protocolSection", {})
            st = ps.get("statusModule", {}).get("overallStatus", "UNKNOWN")
            has_res = bool(study.get("hasResults"))
            print(f"OK [{r['cluster_id']}] {r['code_name']} ({nct}): CT.gov status={st}, hasResults={has_res}")
            passed += 1
        except Exception as exc:
            print(f"FAIL [{r['cluster_id']}] {r['code_name']} ({nct}): {exc}")

    print(f"Verified {passed}/{len(uniq)} target-cluster clinical trials live against ClinicalTrials.gov v2.")
    return 0 if passed == len(uniq) else 1


if __name__ == "__main__":
    raise SystemExit(main())
