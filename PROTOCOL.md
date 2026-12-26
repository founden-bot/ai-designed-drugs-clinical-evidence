# Reproducible Primary-Source Clinical Evidence Audit Protocol for AI-Designed Drug Candidates

**Version:** 1.2.0 (2026-12-26)  
**Maintainer:** NewScience (https://newscience.ac)  
**Primary Archive DOIs:** `10.5281/zenodo.25650586` (Clinical Drugs), `10.5281/zenodo.25651928` (50 Independent Benchmark Audits)  
**License:** CC BY 4.0 (data & protocol), MIT (verification scripts & Python client)

## Purpose and Scope

Biotech R&D teams, computational biologists, translational medicine groups, and life-sciences diligence analysts routinely face ambiguous claims that a therapeutic candidate is "AI-discovered" or "AI-designed." In practice, that label merges seven distinct activities: de novo molecular design, target/indication selection, high-throughput hit screening, patient-specific neoantigen selection, physics-based structure simulation, undisclosed platform claims, and conventional in-licensed programs.

This protocol defines a reproducible, primary-source workflow for separating those claims, verifying trial statuses and posted human outcomes directly against ClinicalTrials.gov v2, cross-checking peer-reviewed validation papers and third-party benchmark audits in EMBL-EBI Europe PMC, and confirming U.S. FDA regulatory approvals in openFDA Drugs@FDA.

## Prerequisites

- Python 3.9+ (standard library only; zero third-party packages required)
- Internet access to:
  - ClinicalTrials.gov REST API v2 (`https://clinicaltrials.gov/api/v2/studies/{NCT_ID}`)
  - EMBL-EBI Europe PMC REST API (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`)
  - U.S. FDA openFDA Drugs@FDA API (`https://api.fda.gov/drug/drugsfda.json`)
  - NewScience Evidence API & MCP endpoint (`https://newscience.ac/api/v1/openapi.json`, `https://newscience.ac/api/mcp`)

## Step-by-Step Procedure

### Step 1: Separate Primary-Source AI Attribution Before Counting Clinical Progress

1. Download the structured table (`data/ai_role_of_drugs.csv` or live `GET https://newscience.ac/api/v1/ai-roles?format=csv`).
2. Assign every candidate strictly from one verbatim primary-source sentence (SEC 10-K/S-1/424B4 filing, peer-reviewed paper, or official sponsor release) into one of seven mutually exclusive classes:
   - `ai_designed`: source explicitly states AI designed or optimized the molecule.
   - `ai_target_or_indication`: AI selected the biological target or repurposed an existing compound.
   - `ai_supported_screening`: ML ranked or read hits from a physical or virtual library screen.
   - `ai_patient_specific`: AI selects patient-specific vaccine neoantigens.
   - `physics_simulation`: source credits physics-based MD/FEP/docking rather than ML.
   - `unclear`: source describes company technology generally without specifying how the molecule originated.
   - `not_ai`: source describes a conventional or in-licensed origin without AI.
3. Re-verify every stored quote against its live source URL:
   ```bash
   python3 verify.py --quotes --role ai_designed
   ```

### Step 2: Cross-Verify Clinical Trial Status, Enrollment, and Posted Human Outcomes

1. Query ClinicalTrials.gov v2 for each candidate's primary NCT identifier and compare `overallStatus`, `phases`, `enrollmentInfo`, `whyStopped`, and `hasResults`:
   ```bash
   python3 verify.py --trials
   ```
2. Reproduce the full 7-group by clinical-stage scoreboard and stopped-trial audit table:
   ```bash
   python3 scripts/reproduce_scoreboard.py
   ```
3. Distinguish between Phase 1/2/3 enrollment counts and posted human clinical outcome tables (`resultsSection`). As of 2026-12-26, 37 of 141 AI-linked drugs have primary-source evidence of AI molecular design (0 FDA-approved, 3 Phase 3, 9 Phase 2, 20 Phase 1, 5 stopped, and 1 with posted ClinicalTrials.gov human results: rentosertib / NCT05938920).

### Step 3: Audit Underlying Computational Methods Against Independent Third-Party Benchmarks

1. Never evaluate a structure prediction, docking, single-cell, or clinical LLM method solely on author-reported test sets.
2. Load `benchmarks/independent_benchmark_audits.csv` (or `GET https://newscience.ac/api/v1/audits`) covering 50 independent third-party peer-reviewed evaluations across AlphaFold 3, Boltz-1/2, Protenix, DiffDock, scGPT, Med-PaLM 2, AMIE, and clinical imaging systems.
3. Re-verify all 50 PMIDs and DOIs live against EMBL-EBI Europe PMC:
   ```bash
   python3 benchmarks/verify_audits.py
   ```

### Step 4: Inspect Target-Level Head-to-Head Evidence and Free Sample Dossier

Use the zero-dependency Python client (`newscience-bio`) to pull live head-to-head target clusters and inspect the full sourced diligence dossier schema on the free public sample (`rly-4008-lirafugratinib`):

```bash
pip install "git+https://github.com/founden-bot/ai-designed-drugs-clinical-evidence.git"
newscience scoreboard
newscience target tyk2
newscience audits --query "AlphaFold 3"
newscience dossier rly-4008-lirafugratinib --markdown
```

### Step 5: Connect Live Evidence Tools to Computational Biology Agents (MCP)

Drop `.mcp.json` into any MCP-compatible coding or research environment (Claude Code, Claude Desktop, Cursor, Codex, or custom Python agents) to expose 11 read-only evidence tools served over Streamable HTTP at `https://newscience.ac/api/mcp` (Official MCP Registry: `ac.newscience/clinical-evidence`, Glama: `https://glama.ai/mcp/connectors/ac.newscience/clinical-evidence`):

```bash
newscience mcp-config
```

### Step 6: Continuous Portfolio Monitoring for R&D and Diligence Teams

For automated daily or weekly email alerts when watched trials change stage, post ClinicalTrials.gov results, receive FDA approval, or terminate, plus full 720-program structured dossiers, bulk CSV/JSON exports across all 8 registry tables, personal API keys (`NEWSCIENCE_API_KEY`), and signed Institutional webhooks, teams can self-serve Researcher Pro ($49/mo or $490/yr) or Institutional Feed ($299/mo or $2,990/yr) at https://newscience.ac/pricing.
