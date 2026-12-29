# AGENTS.md - NewScience Clinical Evidence & AI Biology Dataset

This repository is the open CC BY 4.0 data companion to **NewScience** (`https://newscience.ac`), a live primary-source registry of AI-linked clinical drug trials, computational biology models, head-to-head biological target comparisons, and independent peer-reviewed benchmark audits.

## Quick Access for AI Agents

1. **Remote Streamable HTTP MCP Server (read-only, no API key required. Start with `look_up` for one drug, company, ticker or trial):**
   - Endpoint: `https://newscience.ac/api/mcp`
   - Official MCP Registry ID: `ac.newscience/clinical-evidence`
   - Drop-in config: `.mcp.json` at the root of this repository
   - Reusable Agent Skill: `skills/newscience-clinical-evidence/SKILL.md`

2. **Public REST API (JSON, no authentication required for read endpoints):**
   - OpenAPI 3.1 spec: `https://newscience.ac/api/v1/openapi.json`
   - One drug, company, ticker or trial: `https://newscience.ac/api/v1/verify-trial?q=rentosertib` (readable page: `https://newscience.ac/verify/rentosertib`)
   - Scoreboard: `https://newscience.ac/api/v1/outcomes`
   - Programs: `https://newscience.ac/api/v1/programs`
   - Head-to-head target clusters (177 targets): `https://newscience.ac/api/v1/targets`
   - Independent peer-reviewed tests (39 studies): `https://newscience.ac/api/v1/audits`
   - Upcoming clinical readouts (2026-2029+): `https://newscience.ac/api/v1/calendar`
   - Free sample sourced diligence brief: `https://newscience.ac/api/v1/dossier/rly-4008-lirafugratinib?format=markdown`

3. **Zero-Dependency Local Python CLI:**
   ```bash
   python3 scripts/newscience_cli.py scoreboard
   python3 scripts/newscience_cli.py target tyk2
   python3 scripts/newscience_cli.py audits --query "AlphaFold 3"
   ```

<!-- publication-connector -->

### Check a publication against a trial

Connect to `https://newscience.ac/api/mcp` for clinical and company evidence or `https://newscience.ac/api/mcp/trial-publications` for papers and trials alone. Both are read-only and use Streamable HTTP without an API key.

Start with PMID 33567185. Use `tools/list` to see the current tools. If `inspect_paper_evidence` is available, pass `{"id":"33567185"}` to check how each trial cites the paper, see a preview of posted outcomes by group and find recent citing papers. Otherwise use `find_trials_for_publications` with `{"ids":["33567185"]}` for trial matches and posting dates. To go from a trial to papers, pass an NCT number as `query` to `find_trial_publications`.

A trial number in a paper is a mention. A registry table and a paper can report different analyses. Cite the PMID, the NCT number and the source of each value. A citation can disagree with the paper. Keep unavailable counts unknown.

[Check one paper from Python](https://github.com/founden-bot/clinical-trial-readouts/tree/main/publications#check-one-paper) or [look up your own PMID or DOI](https://newscience.ac/pubmed-to-nct?utm_source=github&utm_medium=guide&utm_campaign=paper_evidence).

<!-- /publication-connector -->

## Scientific Provenance Rules (Follow Strictly)

- **Separate what AI actually did:** Never conflate `ai_designed` (generative de novo molecule design) with `ai_screened`, `ai_target`, `physics_simulated`, or `clinical_ai_samd`.
- **Verify against primary registries:** Every clinical status is traceable to a ClinicalTrials.gov v2 NCT ID (`verify.py` verifies 136/136 trials live) and every benchmark audit to an EMBL-EBI Europe PMC PMID and DOI (`benchmarks/verify_audits.py` checks 39 studies live).
- **Never hide clinical terminations:** Stopped and terminated trials remain permanently in the registry with verbatim sponsor `whyStopped` fields.
- **Cite permanent DOIs:**
  - Clinical drug provenance dataset: `https://doi.org/10.5281/zenodo.25650586` (CC BY 4.0)
  - Independent benchmark audits dataset: `https://doi.org/10.5281/zenodo.25651927` (CC BY 4.0)
