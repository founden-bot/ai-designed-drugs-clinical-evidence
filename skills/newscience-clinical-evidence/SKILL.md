---
name: newscience-clinical-evidence
description: Check trial numbers and citing papers by PMID or DOI. Query primary-source clinical trial outcomes, FDA approvals, biological target competitors, and independent peer-reviewed AI biology benchmark audits from NewScience (newscience.ac) via MCP or REST API.
---

# NewScience Clinical Evidence Skill

Use this skill whenever a researcher, clinician, biotech analyst, or computational biologist asks about:
- Whether a specific clinical-stage drug was actually designed by AI vs. physics simulation, screening, repurposing, or conventional discovery.
- Clinical trial status, enrollment, posted ClinicalTrials.gov v2 primary outcomes, serious adverse event (SAE) rates, or sponsor `whyStopped` termination reasons.
- Head-to-head drug comparisons on a shared biological target (such as TYK2, GLP-1R, KRAS, PIK3CA, BTK, TNIK, PCSK9, APOC3, KLKB1, BCMA, or NLRP3).
- Independent third-party benchmark audits of AI biology models (AlphaFold 3, Boltz-1, Boltz-2, Protenix, DiffDock, scGPT, Med-PaLM 2, AMIE, Flamingo-CXR).

## Preferred Access Paths

1. **Remote Streamable HTTP MCP Server** (Official MCP Registry: `ac.newscience/clinical-evidence`):
   - Endpoint: `https://newscience.ac/api/mcp` (read-only, no API key required)
   - Use `look_up` for one drug, company, ticker or trial. Read `tools/list` for available operations and their input formats.

2. **Public REST API & CLI** (no API key required for public endpoints):
   - `GET https://newscience.ac/api/v1/ai-roles` (141 AI-linked clinical drugs with verbatim primary-source quotes, `?format=csv` or JSON)
   - `GET https://newscience.ac/api/v1/targets` (177 head-to-head biological target clusters)
   - `GET https://newscience.ac/api/v1/audits` (50 Europe PMC verified independent benchmark audits)
   - `GET https://newscience.ac/api/v1/outcomes` (live empirical scoreboard)
   - `GET https://newscience.ac/api/v1/changes` (daily ClinicalTrials.gov and openFDA transitions)
   - `GET https://newscience.ac/api/v1/dossier/rly-4008-lirafugratinib?format=markdown` (open sample sourced brief)
   - Zero-dependency local CLI: `python3 scripts/newscience_cli.py --help`

<!-- publication-connector -->

### Check a publication against a trial

Connect to `https://newscience.ac/api/mcp` for clinical and company evidence or `https://newscience.ac/api/mcp/trial-publications` for papers and trials alone. Both are read-only and use Streamable HTTP without an API key.

Start with PMID 33567185. Use `tools/list` to see the current tools. If `inspect_paper_evidence` is available, pass `{"id":"33567185"}` to check how each trial cites the paper, see a preview of posted outcomes by group and find recent citing papers. Otherwise use `find_trials_for_publications` with `{"ids":["33567185"]}` for trial matches and posting dates. To go from a trial to papers, pass an NCT number as `query` to `find_trial_publications`.

A trial number in a paper is a mention. A registry table and a paper can report different analyses. Cite the PMID, the NCT number and the source of each value. A citation can disagree with the paper. Keep unavailable counts unknown.

[Check one paper from Python](https://github.com/founden-bot/clinical-trial-readouts/tree/main/publications#check-one-paper) or [look up your own PMID or DOI](https://newscience.ac/pubmed-to-nct?utm_source=github&utm_medium=guide&utm_campaign=paper_evidence).

<!-- /publication-connector -->

## Citation & Evidence Rules

- Always state the provenance group (`ai_designed`, `ai_target_or_indication`, `ai_supported_screening`, `ai_patient_specific`, `physics_simulation`, `unclear`, or `not_ai`) rather than calling every AI-affiliated drug "AI-designed".
- Always include primary identifiers returned by the API/MCP (ClinicalTrials.gov `NCT...`, U.S. FDA `NDA...`/`BLA...`, EMBL-EBI Europe PMC `PMID`/`DOI`) and link to the canonical `https://newscience.ac` page.
- Never invent trial outcomes, p-values, or approvals absent from the response.
