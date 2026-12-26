"""Command-line interface for NewScience (installed as `newscience`)."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Optional, Sequence

from .client import NewScienceAPIError, NewScienceClient, mcp_client_config


def main(argv: Optional[Sequence[str]] = None) -> None:
    parser = argparse.ArgumentParser(
        prog="newscience",
        description="Query primary-source AI biology clinical evidence, posted CT.gov outcomes, and benchmark audits from newscience.ac.",
    )
    parser.add_argument("--base-url", default=None, help="Override API base URL (default: https://newscience.ac)")
    parser.add_argument("--api-key", default=None, help="NewScience API key (or set NEWSCIENCE_API_KEY)")
    parser.add_argument("--json", action="store_true", help="Print raw JSON output")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("scoreboard", help="Show live empirical clinical scoreboard")

    p_prog = sub.add_parser("programs", help="Filter tracked clinical and preclinical programs")
    p_prog.add_argument("--query", default=None)
    p_prog.add_argument("--stage", default=None)
    p_prog.add_argument("--ai-role", default=None)
    p_prog.add_argument("--posted-only", action="store_true")
    p_prog.add_argument("--limit", type=int, default=20)

    p_roles = sub.add_parser("ai-roles", help="Summarize the 7 primary-source AI attribution groups")
    p_roles.add_argument("--role", default=None, help="Optional filter (e.g. ai_designed)")

    p_target = sub.add_parser("target", help="Inspect head-to-head biological target clusters")
    p_target.add_argument("cluster", help="Target keyword or cluster slug (e.g. tyk2, btk, nlrp3, kras)")

    p_audits = sub.add_parser("audits", help="List independent peer-reviewed AI biology benchmark audits")
    p_audits.add_argument("--query", default=None)
    p_audits.add_argument("--limit", type=int, default=25)

    p_changes = sub.add_parser("changes", help="Show recent ClinicalTrials.gov and openFDA changes")
    p_changes.add_argument("--limit", type=int, default=10)

    p_dossier = sub.add_parser("dossier", help="Fetch a structured program diligence dossier")
    p_dossier.add_argument("slug", help="Program slug (rly-4008-lirafugratinib is free without a key)")
    p_dossier.add_argument("--markdown", action="store_true")

    p_verify = sub.add_parser("verify", help="Verify any ClinicalTrials.gov NCT ID or drug name live")
    p_verify.add_argument("query", help="NCT ID (e.g. NCT05938920) or drug name")

    sub.add_parser("mcp-config", help="Print Streamable HTTP MCP config for Claude, Cursor, or Codex")

    args = parser.parse_args(argv)
    client = NewScienceClient(api_key=args.api_key, base_url=args.base_url)

    try:
        if args.cmd == "mcp-config":
            print(json.dumps(mcp_client_config(client.base_url), indent=2))
            return

        if args.cmd == "scoreboard":
            d = client.outcomes()
            if args.json:
                print(json.dumps(d, indent=2))
                return
            t = d.get("totals", {})
            print(f"NewScience Empirical Scoreboard (synced {d.get('synced_at')})")
            print(f"  Programs: {t.get('programs')} | Methods: {t.get('methods')} | Organizations: {t.get('organizations')}")
            print(
                f"  Posted CT.gov tables: {t.get('posted_results_tables')} | Target clusters: {t.get('target_clusters')} | Independent audits: {t.get('independent_benchmark_audits')}"
            )
            return

        if args.cmd == "programs":
            d = client.programs(
                query=args.query,
                stage=args.stage,
                ai_role=args.ai_role,
                posted_results_only=args.posted_only,
                limit=args.limit,
            )
            if args.json:
                print(json.dumps(d, indent=2))
                return
            progs = d.get("programs", [])
            print(f"Matched {d.get('count', len(progs))} programs (showing {len(progs)}):")
            for p in progs:
                print(
                    f"  - {p.get('code_name')} | {p.get('current_stage')} | {p.get('ai_role') or '-'} | {p.get('primary_nct_id') or 'no NCT'} | {client.base_url}/programs/{p.get('slug')}"
                )
            return

        if args.cmd == "ai-roles":
            d = client.ai_roles()
            if args.json:
                print(json.dumps(d, indent=2))
                return
            print(f"NewScience AI Attribution Registry ({d.get('count')} drugs, synced {d.get('synced_at')}):")
            roles = d.get("roles", {})
            if isinstance(roles, dict):
                for role_id, info in roles.items():
                    if args.role and role_id != args.role:
                        continue
                    print(f"  - {role_id}: {info.get('count')} drugs ({info.get('label')})")
            if args.role:
                drugs = [x for x in d.get("drugs", []) if x.get("ai_role") == args.role]
                for drug in drugs[:10]:
                    stage = drug.get("stage") or drug.get("development_stage") or drug.get("current_stage") or "-"
                    print(f"      * {drug.get('drug')} ({drug.get('organization')}) | {stage} | {drug.get('nct_id') or 'no NCT'}")
            return

        if args.cmd == "target":
            d = client.targets()
            q = args.cluster.lower()
            matches = [
                c
                for c in d.get("clusters", [])
                if c.get("id", "").lower() == q or q in (c.get("id", "") + " " + c.get("label", "")).lower()
            ]
            if args.json:
                print(json.dumps(matches, indent=2))
                return
            if not matches:
                print(f"No target cluster matching {args.cluster!r}.")
                return
            for c in matches[:3]:
                print(f"{c['label']} ({client.base_url}/targets/{c['id']})")
                print(f"  {c['takeaway']}")
                for p in c.get("programs", []):
                    print(f"  - {p.get('code_name')} | {p.get('stage')} | {p.get('primary_nct_id') or 'no NCT'}")
            return

        if args.cmd == "audits":
            d = client.audits(query=args.query, limit=args.limit)
            if args.json:
                print(json.dumps(d, indent=2))
                return
            audits = d.get("audits", [])
            print(f"Independent AI Biology Benchmark Audits ({len(audits)} shown):")
            for a in audits:
                print(f"  [{a['year']}] {a['benchmark']} ({a['journal']}, PMID:{a['pmid']}, DOI:{a['doi']})")
            return

        if args.cmd == "changes":
            d = client.changes(limit=args.limit)
            if args.json:
                print(json.dumps(d, indent=2))
                return
            print(f"Recent Trial Changes (tier={d.get('tier')}, count={d.get('count')}):")
            for c in d.get("changes", []):
                print(f"  [{c.get('change_type')}] {c.get('entity_name')} ({c.get('source_identifier') or '-'}): {c.get('summary')}")
            if d.get("preview_limited") and d.get("upgrade_url"):
                print(f"\nFull 30-day & historical feed: {d['upgrade_url']}")
            return

        if args.cmd == "dossier":
            out = client.dossier(args.slug, markdown=args.markdown)
            if args.markdown:
                print(out)
            else:
                print(json.dumps(out, indent=2))
            return

        if args.cmd == "verify":
            d = client.verify_trial(args.query)
            if args.json:
                print(json.dumps(d, indent=2))
                return
            ct = d.get("live_ctgov")
            if ct:
                print(f"Live CT.gov: {ct.get('nctId')} | {ct.get('overallStatus')} | hasResults={ct.get('hasResults')} | {ct.get('leadSponsor')}")
            matches = d.get("registry_matches", [])
            print(f"NewScience matches ({len(matches)}):")
            for m in matches:
                print(f"  - {m.get('code_name')} | {m.get('stage_label')} | ai_role={m.get('ai_role')} | {client.base_url}{m.get('program_url')}")
            return
    except NewScienceAPIError as err:
        sys.stderr.write(f"{err}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
