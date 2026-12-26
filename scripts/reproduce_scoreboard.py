#!/usr/bin/env python3
"""Reproduce NewScience's AI-linked clinical drugs scoreboard from primary-source data.

Python 3.9+ standard library only. No third-party packages required.

Usage:
  python3 scripts/reproduce_scoreboard.py
  python3 scripts/reproduce_scoreboard.py --json
  python3 scripts/reproduce_scoreboard.py --live
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_CSV = ROOT / "data" / "ai_role_of_drugs.csv"

ROLE_ORDER = [
    ("ai_designed", "AI designed the molecule"),
    ("ai_target_or_indication", "AI chose the target or disease"),
    ("ai_supported_screening", "AI read the screen"),
    ("ai_patient_specific", "AI picks each patient's targets"),
    ("physics_simulation", "Physics simulation"),
    ("unclear", "Source does not say"),
    ("not_ai", "No AI in the source"),
]

STAGE_ORDER = ["approved", "phase_3", "phase_2", "phase_1", "terminated"]


def load_rows() -> list[dict[str, str]]:
    with DATA_CSV.open(newline="", encoding="utf8") as f:
        return list(csv.DictReader(f))


def summarize(rows: list[dict[str, str]]) -> dict:
    by_role: dict[str, dict] = {}
    for role_key, role_label in ROLE_ORDER:
        subset = [r for r in rows if r["ai_role"] == role_key]
        stages = collections.Counter(r["development_stage"] for r in subset)
        posted = [r for r in subset if r.get("results_first_posted") or r.get("trial_with_posted_results")]
        by_role[role_key] = {
            "label": role_label,
            "total": len(subset),
            "approved": stages["approved"],
            "phase_3": stages["phase_3"],
            "phase_2": stages["phase_2"],
            "phase_1": stages["phase_1"],
            "terminated": stages["terminated"],
            "other_stage": len(subset) - sum(stages[s] for s in STAGE_ORDER),
            "with_nct_id": sum(1 for r in subset if r.get("nct_id")),
            "with_posted_results": len(posted),
        }

    ai_designed = [r for r in rows if r["ai_role"] == "ai_designed"]
    stopped_ai = [
        {
            "drug": r["drug"],
            "organization": r["organization"],
            "target": r["target"],
            "indication": r["indication"],
            "nct_id": r["nct_id"],
            "trial_status": r["trial_status"],
            "why_stopped": r["why_stopped"],
            "record_url": r["record_url"],
        }
        for r in ai_designed
        if r["development_stage"] == "terminated"
    ]
    top_orgs = collections.Counter(r["organization"] for r in ai_designed).most_common(10)
    modalities = collections.Counter(r["modality"] for r in ai_designed).most_common()

    return {
        "dataset_doi": "10.5281/zenodo.25650586",
        "concept_doi": "10.5281/zenodo.25650585",
        "source_url": "https://newscience.ac/ai-designed-drugs",
        "total_drugs": len(rows),
        "by_role": by_role,
        "stopped_ai_designed": stopped_ai,
        "ai_designed_top_organizations": top_orgs,
        "ai_designed_modalities": modalities,
    }


def fetch_live_checks(base_url: str = "https://newscience.ac") -> dict:
    out: dict = {}
    base = base_url.rstrip("/")
    headers = {"User-Agent": "newscience-reproduce/1.0", "Accept": "application/json"}
    for key, url in [
        ("changes", f"{base}/api/v1/changes?limit=5"),
        ("sample_dossier", f"{base}/api/v1/dossier/rly-4008-lirafugratinib?format=json"),
    ]:
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf8"))
        except Exception as err:
            out[key] = {"error": str(err), "url": url}
            continue
        if key == "changes":
            out[key] = {
                "count": data.get("count"),
                "latest": [
                    {
                        "entity": c.get("entity_name"),
                        "type": c.get("change_type"),
                        "source": c.get("source_identifier"),
                        "detected_at": c.get("detected_at"),
                    }
                    for c in data.get("changes", [])[:3]
                ],
            }
        else:
            prog = data.get("program", {})
            out[key] = {
                "slug": prog.get("slug"),
                "code_name": prog.get("code_name"),
                "stage": prog.get("stage"),
                "provenance_tier": prog.get("provenance_tier"),
            }
    return out


def print_report(summary: dict) -> None:
    print(f"NewScience Primary-Source Clinical Scoreboard ({summary['total_drugs']} drugs)")
    print(f"Zenodo DOI: https://doi.org/{summary['dataset_doi']}")
    print()
    header = f"{'AI Role':<34} {'Total':>5} {'Appr':>5} {'Ph3':>4} {'Ph2':>4} {'Ph1':>4} {'Stop':>5} {'Posted':>6}"
    print(header)
    print("-" * len(header))
    for role_key, _ in ROLE_ORDER:
        d = summary["by_role"][role_key]
        print(
            f"{d['label']:<34} {d['total']:>5} {d['approved']:>5} {d['phase_3']:>4} "
            f"{d['phase_2']:>4} {d['phase_1']:>4} {d['terminated']:>5} {d['with_posted_results']:>6}"
        )
    print()
    print(f"Stopped AI-designed drugs ({len(summary['stopped_ai_designed'])}):")
    for item in summary["stopped_ai_designed"]:
        reason = item["why_stopped"] or "Not listed on ClinicalTrials.gov"
        print(f"  - {item['drug']} ({item['organization']}, {item['target']}) [{item['nct_id'] or 'no NCT'}]: {reason}")
    print()
    print("Top organizations with AI-designed clinical drugs:")
    for org, count in summary["ai_designed_top_organizations"]:
        print(f"  - {org}: {count}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON output")
    parser.add_argument("--live", action="store_true", help="Also query live NewScience REST API endpoints")
    parser.add_argument("--base-url", default="https://newscience.ac", help="Override API base URL for --live")
    args = parser.parse_args()

    summary = summarize(load_rows())
    if args.live:
        summary["live_api"] = fetch_live_checks(args.base_url)
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print_report(summary)
        if args.live:
            print()
            print(f"Live API check ({args.base_url}):")
            print(json.dumps(summary["live_api"], indent=2))


if __name__ == "__main__":
    main()
