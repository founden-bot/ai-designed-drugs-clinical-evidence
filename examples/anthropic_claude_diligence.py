"""Anthropic Claude tool-use definitions and local dispatcher for NewScience primary-source evidence.

Use these tool definitions directly with `anthropic.Anthropic().messages.create(tools=NEWSCIENCE_CLAUDE_TOOLS, ...)`
or connect your agent directly to our Streamable HTTP MCP server at https://newscience.ac/api/mcp.
"""

from __future__ import annotations

import json
from typing import Any, Dict, List, Optional

from newscience_bio import NewScienceClient

NEWSCIENCE_CLAUDE_TOOLS: List[Dict[str, Any]] = [
    {
        "name": "get_clinical_scoreboard",
        "description": "Return the live empirical scoreboard of tracked AI biology programs, methods, posted ClinicalTrials.gov tables, and independent audits.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "verify_clinical_trial",
        "description": "Verify a ClinicalTrials.gov NCT ID (e.g. NCT05938920) or drug name live against ClinicalTrials.gov v2 and NewScience primary-source AI attribution records.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "NCT ID (NCT########) or drug code name"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "list_independent_audits",
        "description": "Search 50 independent third-party peer-reviewed AI biology benchmark audits (AlphaFold 3, Boltz-2, Chai-1, scGPT, Med-PaLM 2).",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Model or benchmark keyword"},
            },
        },
    },
]


def dispatch_tool_call(name: str, tool_input: Dict[str, Any], api_key: Optional[str] = None) -> str:
    """Execute one Claude tool call against live https://newscience.ac."""
    client = NewScienceClient(api_key=api_key)
    if name == "get_clinical_scoreboard":
        return json.dumps(client.outcomes(), indent=2)
    if name == "verify_clinical_trial":
        return json.dumps(client.verify_trial(str(tool_input["query"])), indent=2)
    if name == "list_independent_audits":
        return json.dumps(client.audits(query=tool_input.get("query")), indent=2)
    raise ValueError(f"Unknown tool: {name}")


if __name__ == "__main__":
    scoreboard = json.loads(dispatch_tool_call("get_clinical_scoreboard", {}))
    print("Claude tool smoke test passed:", scoreboard.get("totals"))
