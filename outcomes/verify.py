#!/usr/bin/env python3
"""Checks rows of serious_health_problems_by_trial.csv against ClinicalTrials.gov.

    python3 verify.py             the first 10 rows
    python3 verify.py --sample 0  every row
    python3 verify.py --nct NCT03425643

A row passes when the trial has posted results and reports a group with the same
number of people and the same number of people with a serious adverse event.
Needs Python 3.9 or later and nothing else.
"""
import argparse, csv, json, os, sys, time, urllib.request


def groups(nct):
    request = urllib.request.Request(
        f"https://clinicaltrials.gov/api/v2/studies/{nct}?fields=resultsSection.adverseEventsModule.eventGroups",
        headers={"User-Agent": "serious-event-check/1.1"},
    )
    with urllib.request.urlopen(request, timeout=20) as answer:
        study = json.load(answer)
    return study.get("resultsSection", {}).get("adverseEventsModule", {}).get("eventGroups", [])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", type=int, default=10)
    parser.add_argument("--nct")
    args = parser.parse_args()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "serious_health_problems_by_trial.csv")
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    if args.nct:
        rows = [r for r in rows if r["results_trial"].upper() == args.nct.upper()]
    elif args.sample > 0:
        rows = rows[: args.sample]
    passed = 0
    for row in rows:
        want = (int(row["people_with_serious_health_problem"]), int(row["people_in_drug_group"]))
        try:
            found = {(g.get("seriousNumAffected"), g.get("seriousNumAtRisk")) for g in groups(row["results_trial"])}
            ok = want in found
        except Exception as problem:
            ok = False
            print(f"could not read {row['results_trial']}: {problem}")
        passed += ok
        print("OK  " if ok else "DIFF", row["results_trial"], row["drug"], f"{want[0]} of {want[1]}")
        time.sleep(0.3)
    print(f"{passed} of {len(rows)} rows match ClinicalTrials.gov")
    return 0 if rows and passed == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
