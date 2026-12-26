"""Q1 2027 Computational Biology & Pharma R&D Target Diligence Starter.

Generates a reproducible Markdown evidence brief comparing AI-designed clinical candidates,
head-to-head biological target clusters, and independent model benchmark audits using live
https://newscience.ac primary-source data.
"""

from __future__ import annotations

import argparse
from newscience_bio import NewScienceClient


def build_brief(target_keyword: str, model_keyword: str) -> str:
    client = NewScienceClient()
    outcomes = client.outcomes()
    totals = outcomes.get("totals", {})
    targets = client.targets().get("clusters", [])
    audits = client.audits(query=model_keyword).get("audits", [])

    q = target_keyword.lower()
    matched_clusters = [c for c in targets if q in (c.get("id", "") + " " + c.get("label", "")).lower()][:2]

    lines = [
        f"# Primary-Source Diligence Brief: {target_keyword.upper()} & {model_keyword}",
        "",
        f"Registry synced: {outcomes.get('synced_at')} | Tracked programs: {totals.get('programs')} | Methods: {totals.get('methods')} | Posted CT.gov tables: {totals.get('posted_results_tables')}",
        "",
        "## 1. Head-to-Head Biological Target Clusters",
    ]
    if not matched_clusters:
        lines.append(f"- No cluster matched `{target_keyword}`.")
    for c in matched_clusters:
        lines.append(f"### {c['label']} (https://newscience.ac/targets/{c['id']})")
        lines.append(f"{c['takeaway']}")
        for p in c.get("programs", [])[:8]:
            lines.append(f"- **{p.get('code_name')}** | Stage: `{p.get('stage')}` | NCT: `{p.get('primary_nct_id') or 'none'}`")
        lines.append("")

    lines.append(f"## 2. Independent Peer-Reviewed Audits Matching `{model_keyword}` ({len(audits)})")
    for a in audits[:6]:
        lines.append(f"- [{a['year']}] **{a['benchmark']}** ({a['journal']}, PMID:{a['pmid']}, DOI:{a['doi']}): {a['finding']}")

    lines.extend([
        "",
        "## 3. Automated Watchlist Alerts & Full Dossiers",
        "- Free sample sourced dossier: https://newscience.ac/api/v1/dossier/rly-4008-lirafugratinib?format=markdown",
        "- Live NCT trial & AI claim verifier: https://newscience.ac/verify",
        "- Researcher Pro ($49/mo) & Institutional Feed ($299/mo): https://newscience.ac/pricing",
    ])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", default="tyk2", help="Biological target keyword (e.g. tyk2, btk, nlrp3, kras)")
    parser.add_argument("--model", default="Boltz-2", help="AI biology model keyword (e.g. AlphaFold 3, Boltz-2, scGPT)")
    args = parser.parse_args()
    print(build_brief(args.target, args.model))


if __name__ == "__main__":
    main()
