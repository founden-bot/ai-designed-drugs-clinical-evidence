"""Drop-in LangChain / LangGraph tool wrappers for NewScience primary-source bio-ML evidence.

Works immediately with `pip install "git+https://github.com/founden-bot/ai-designed-drugs-clinical-evidence.git"`.
If `langchain_core` is installed, returns native StructuredTool objects; otherwise returns plain callables
so CI and notebooks can smoke-test without optional dependencies.
"""

from __future__ import annotations

import json
from typing import Any, List, Optional

from newscience_bio import NewScienceClient


def build_newscience_tools(api_key: Optional[str] = None) -> List[Any]:
    """Build LangChain/LangGraph tools backed by live https://newscience.ac/api/v1/* data."""
    client = NewScienceClient(api_key=api_key)

    def newscience_verify_trial(query: str) -> str:
        """Verify any ClinicalTrials.gov NCT ID or drug name live against CT.gov v2 and NewScience AI attribution records."""
        return json.dumps(client.verify_trial(query), indent=2)

    def newscience_search_ai_drugs(ai_role: str = "ai_designed", limit: int = 20) -> str:
        """Filter tracked clinical programs by primary-source AI attribution role (e.g. ai_designed, physics_simulation)."""
        return json.dumps(client.programs(ai_role=ai_role, limit=limit), indent=2)

    def newscience_benchmark_audits(query: str = "AlphaFold 3") -> str:
        """Search 50 independent third-party peer-reviewed AI biology benchmark audits with verified Europe PMC PMIDs and DOIs."""
        return json.dumps(client.audits(query=query, limit=15), indent=2)

    def newscience_program_dossier(slug: str) -> str:
        """Fetch a sourced Markdown diligence dossier for a program slug (rly-4008-lirafugratinib is free; all 731 require Pro)."""
        return str(client.dossier(slug, markdown=True))

    raw_fns = [
        newscience_verify_trial,
        newscience_search_ai_drugs,
        newscience_benchmark_audits,
        newscience_program_dossier,
    ]

    try:
        from langchain_core.tools import tool  # type: ignore

        return [tool(fn) for fn in raw_fns]
    except ImportError:
        return raw_fns


if __name__ == "__main__":
    tools = build_newscience_tools()
    print(f"Loaded {len(tools)} NewScience tools:", [getattr(t, "name", t.__name__) for t in tools])
    audits_fn = tools[2]
    out = audits_fn.invoke({"query": "Boltz-2"}) if hasattr(audits_fn, "invoke") else audits_fn("Boltz-2")
    parsed = json.loads(out)
    print(f"Matched {parsed.get('count')} Boltz-2 independent audits.")
