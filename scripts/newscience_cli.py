#!/usr/bin/env python3
"""Zero-dependency CLI for querying NewScience primary-source clinical evidence & AI biology benchmarks.

Python 3.9+ standard library only. No API key required for public endpoints.
Set NEWSCIENCE_API_KEY (Bearer nsci_live_...) for full Pro dossiers, 30d/full change history, and Institutional snapshots.

Examples:
  python3 scripts/newscience_cli.py scoreboard
  python3 scripts/newscience_cli.py search "rentosertib"
  python3 scripts/newscience_cli.py target tyk2
  python3 scripts/newscience_cli.py audits --query "AlphaFold 3"
  python3 scripts/newscience_cli.py changes --limit 5
  python3 scripts/newscience_cli.py dossier rly-4008-lirafugratinib --markdown
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_BASE = "https://newscience.ac"


def api_get(base: str, path: str, accept: str = "application/json") -> str:
    url = base.rstrip("/") + path
    headers = {"User-Agent": "newscience-cli/1.2.0", "Accept": accept}
    token = os.environ.get("NEWSCIENCE_API_KEY", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.read().decode("utf8")
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf8", "ignore")
        sys.stderr.write(f"HTTP {err.code} from {url}\n{body[:600]}\n")
        sys.exit(1)
    except Exception as err:
        sys.stderr.write(f"Request failed for {url}: {err}\n")
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base-url", default=os.environ.get("NEWSCIENCE_BASE_URL", DEFAULT_BASE))
    parser.add_argument("--json", action="store_true", help="Print raw JSON output")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("scoreboard", help="Show live empirical clinical scoreboard")

    p_search = sub.add_parser("search", help="Search tracked programs, methods, and organizations")
    p_search.add_argument("query", help="Drug, target, method, or lab query")

    p_target = sub.add_parser("target", help="Inspect a head-to-head biological target cluster")
    p_target.add_argument("cluster_id", help="Cluster id or keyword (e.g. tyk2, pik3ca, btk, nlrp3, kras)")

    p_audits = sub.add_parser("audits", help="List independent peer-reviewed AI biology benchmark audits")
    p_audits.add_argument("--query", default="", help="Optional filter (e.g. AlphaFold 3, Boltz, CASP16, scGPT)")

    p_changes = sub.add_parser("changes", help="Show latest ClinicalTrials.gov and openFDA changes")
    p_changes.add_argument("--limit", type=int, default=5)

    p_dossier = sub.add_parser("dossier", help="Fetch a structured program diligence dossier")
    p_dossier.add_argument("slug", help="Program slug (rly-4008-lirafugratinib is free without a key)")
    p_dossier.add_argument("--markdown", action="store_true", help="Output Markdown instead of JSON")

    args = parser.parse_args()
    base = args.base_url

    if args.cmd == "scoreboard":
        raw = api_get(base, "/api/v1/outcomes")
        if args.json:
            print(raw)
            return
        d = json.loads(raw)
        t = d.get("totals", {})
        print(f"NewScience Empirical Scoreboard (synced {d.get('synced_at')})")
        print(f"  Programs: {t.get('programs')} | Methods: {t.get('methods')} | Organizations: {t.get('organizations')}")
        print(f"  Posted CT.gov tables: {t.get('posted_results_tables')} | Target clusters: {t.get('target_clusters')} | Independent audits: {t.get('independent_benchmark_audits')}")
        return

    if args.cmd == "search":
        q = urllib.parse.urlencode({"q": args.query})
        raw = api_get(base, f"/api/v1/search?{q}")
        if args.json:
            print(raw)
            return
        d = json.loads(raw)
        for kind in ("programs", "methods", "organizations"):
            items = d.get(kind) or []
            if items:
                print(f"{kind.upper()} ({len(items)}):")
                for it in items[:8]:
                    name = it.get("code_name") or it.get("name")
                    extra = it.get("current_stage") or it.get("layer") or it.get("country") or ""
                    print(f"  - {name} [{extra}] ({base}/{kind}/{it.get('slug')})")
        return

    if args.cmd == "target":
        raw = api_get(base, "/api/v1/targets")
        d = json.loads(raw)
        q = args.cluster_id.lower()
        matches = [
            c for c in d.get("clusters", [])
            if c.get("id", "").lower() == q or q in (c.get("id", "") + " " + c.get("label", "")).lower()
        ]
        if args.json:
            print(json.dumps(matches, indent=2))
            return
        if not matches:
            print(f"No target cluster matching {args.cluster_id!r}.")
            return
        for c in matches[:3]:
            print(f"{c['label']} ({base}/targets/{c['id']})")
            print(f"  {c['takeaway']}")
            for p in c.get("programs", []):
                print(f"  - {p.get('code_name')} | {p.get('stage')} | {p.get('primary_nct_id') or 'no NCT'} | N={p.get('total_enrolled') or '-'}")
            print()
        return

    if args.cmd == "audits":
        raw = api_get(base, "/api/v1/audits")
        d = json.loads(raw)
        audits = d.get("audits", [])
        if args.query:
            q = args.query.lower()
            audits = [a for a in audits if q in json.dumps(a).lower()]
        if args.json:
            print(json.dumps(audits, indent=2))
            return
        print(f"Independent AI Biology Benchmark Audits ({len(audits)} matched):")
        for a in audits[:15]:
            print(f"  [{a['year']}] {a['benchmark']} ({a['journal']}, PMID:{a['pmid']}, DOI:{a['doi']})")
        return

    if args.cmd == "changes":
        raw = api_get(base, f"/api/v1/changes?limit={args.limit}")
        if args.json:
            print(raw)
            return
        d = json.loads(raw)
        print(f"Recent Trial Changes (tier={d.get('tier')}, count={d.get('count')}):")
        for c in d.get("changes", []):
            print(f"  [{c.get('change_type')}] {c.get('entity_name')} ({c.get('source_identifier') or '-'}): {c.get('summary')}")
        return

    if args.cmd == "dossier":
        fmt = "markdown" if args.markdown else "json"
        accept = "text/markdown" if args.markdown else "application/json"
        raw = api_get(base, f"/api/v1/dossier/{urllib.parse.quote(args.slug)}?format={fmt}", accept=accept)
        print(raw)


if __name__ == "__main__":
    main()
