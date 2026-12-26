"""Zero-dependency HTTP client for the NewScience Evidence API and MCP endpoint.

Uses Python 3.9+ standard library only so computational biology notebooks, HPC clusters,
and CI pipelines can query live ClinicalTrials.gov v2, Europe PMC, and openFDA-linked
evidence without external package conflicts.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

DEFAULT_BASE_URL = "https://newscience.ac"
USER_AGENT = "newscience-bio/1.4.0 (+https://newscience.ac)"


class NewScienceAPIError(RuntimeError):
    """Raised when the NewScience API returns an HTTP error status."""

    def __init__(self, status: int, url: str, body: str, upgrade_url: Optional[str] = None) -> None:
        self.status = status
        self.url = url
        self.body = body
        self.upgrade_url = upgrade_url
        hint = f" Upgrade or generate an API key at {upgrade_url}" if upgrade_url else ""
        super().__init__(f"HTTP {status} from {url}.{hint} Detail: {body[:300]}")


def mcp_client_config(base_url: str = DEFAULT_BASE_URL) -> Dict[str, Any]:
    """Return a ready-to-paste Streamable HTTP MCP config for Claude Desktop, Cursor, or Codex."""
    return {
        "mcpServers": {
            "newscience": {
                "type": "http",
                "url": f"{base_url.rstrip('/')}/api/mcp",
            }
        }
    }


class NewScienceClient:
    """Typed client for https://newscience.ac/api/v1/* and /api/mcp.

    Public endpoints require no API key. Pass ``api_key`` (or set ``NEWSCIENCE_API_KEY``)
    for Researcher Pro ($49/mo) full dossiers and change history or Institutional Feed
    ($299/mo) bulk snapshots. See https://newscience.ac/pricing.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: int = 25,
    ) -> None:
        self.base_url = (base_url or os.environ.get("NEWSCIENCE_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")
        self.api_key = (api_key if api_key is not None else os.environ.get("NEWSCIENCE_API_KEY", "")).strip() or None
        self.timeout = timeout

    def _request_text(self, path: str, params: Optional[Dict[str, Any]] = None, accept: str = "application/json") -> str:
        url = f"{self.base_url}{path}"
        if params:
            cleaned = {k: str(v) for k, v in params.items() if v is not None and v != ""}
            if cleaned:
                url = f"{url}?{urllib.parse.urlencode(cleaned)}"

        headers = {"User-Agent": USER_AGENT, "Accept": accept}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return resp.read().decode("utf-8")
        except urllib.error.HTTPError as err:
            body = err.read().decode("utf-8", "ignore")
            upgrade_url = None
            if err.code == 402:
                upgrade_url = f"{self.base_url}/pricing"
                try:
                    parsed = json.loads(body)
                    if isinstance(parsed, dict) and isinstance(parsed.get("upgrade_url"), str):
                        upgrade_url = parsed["upgrade_url"]
                except Exception:
                    pass
            raise NewScienceAPIError(err.code, url, body, upgrade_url=upgrade_url) from err

    def _get_json(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        return json.loads(self._request_text(path, params=params, accept="application/json"))

    def outcomes(self) -> Dict[str, Any]:
        """Return the live empirical clinical scoreboard, FDA approvals, posted results, and stopped trials."""
        return self._get_json("/api/v1/outcomes")

    def ai_roles(self) -> Dict[str, Any]:
        """Return all 141 AI-linked drugs separated by primary-source AI attribution group."""
        return self._get_json("/api/v1/ai-roles")

    def programs(
        self,
        *,
        query: Optional[str] = None,
        stage: Optional[str] = None,
        ai_role: Optional[str] = None,
        origin: Optional[str] = None,
        posted_results_only: bool = False,
        limit: int = 50,
    ) -> Dict[str, Any]:
        """Search and filter tracked therapeutic programs."""
        params: Dict[str, Any] = {
            "q": query,
            "stage": stage,
            "ai_role": ai_role,
            "origin": origin,
            "limit": limit,
        }
        if posted_results_only:
            params["posted_results_only"] = "true"
        return self._get_json("/api/v1/programs", params=params)

    def methods(self, *, query: Optional[str] = None, layer: Optional[str] = None, limit: int = 50) -> Dict[str, Any]:
        """Search tracked AI biology foundation models, co-folding engines, and wet-lab platforms."""
        return self._get_json("/api/v1/methods", params={"q": query, "layer": layer, "limit": limit})

    def targets(self) -> Dict[str, Any]:
        """Return head-to-head biological target clusters across competing AI and conventional drugs."""
        return self._get_json("/api/v1/targets")

    def audits(self, *, query: Optional[str] = None, limit: int = 50) -> Dict[str, Any]:
        """Return independent third-party peer-reviewed AI biology benchmark audits (PMID/DOI verified)."""
        data = self._get_json("/api/v1/audits", params={"limit": limit})
        if query:
            needle = query.lower()
            filtered = [a for a in data.get("audits", []) if needle in json.dumps(a).lower()]
            data = {**data, "audits": filtered, "count": len(filtered)}
        return data

    def changes(self, *, limit: int = 20) -> Dict[str, Any]:
        """Return recent ClinicalTrials.gov and openFDA status, results, and approval transitions."""
        return self._get_json("/api/v1/changes", params={"limit": limit})

    def verify_trial(self, query: str) -> Dict[str, Any]:
        """Verify any ClinicalTrials.gov NCT ID or drug name live against CT.gov v2 and NewScience attribution records."""
        return self._get_json("/api/v1/verify-trial", params={"q": query})

    def dossier(self, slug: str, *, markdown: bool = False) -> Any:
        """Fetch a primary-source diligence dossier for one program slug.

        ``rly-4008-lirafugratinib`` is free without a key. All 720+ programs require a Researcher Pro
        or Institutional API key (https://newscience.ac/pricing).
        """
        fmt = "markdown" if markdown else "json"
        accept = "text/markdown" if markdown else "application/json"
        raw = self._request_text(f"/api/v1/dossier/{urllib.parse.quote(slug)}", params={"format": fmt}, accept=accept)
        return raw if markdown else json.loads(raw)

    def snapshot(self) -> Dict[str, Any]:
        """Fetch the full Institutional Feed registry snapshot (requires Institutional API key)."""
        return self._get_json("/api/v1/snapshot")

    def mcp_tools(self) -> List[Dict[str, Any]]:
        """Query the live Streamable HTTP MCP server (/api/mcp) and return its advertised tool list."""
        url = f"{self.base_url}/api/mcp"
        payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            method="POST",
            headers={
                "User-Agent": USER_AGENT,
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
            },
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            parsed = json.loads(resp.read().decode("utf-8"))
        return parsed.get("result", {}).get("tools", [])
