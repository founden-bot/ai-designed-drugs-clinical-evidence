# Reproducible Primary-Source Clinical Evidence Audit Protocol for AI-Designed Drug Candidates

**Version:** 1.3.2 (2026-12-26)
**Maintainer:** NewScience (https://newscience.ac)
**Permanent Archive DOIs:**
- Clinical Drug AI Attribution (141 Drugs): `10.5281/zenodo.25650586`
- Independent Bio-ML Benchmark Audits (50 Audits): `10.5281/zenodo.25651928`
- Terminated Clinical Trials Postmortem Registry (108 Trials): `10.5281/zenodo.25656986`
- Posted Human Outcomes & Modality SAE Benchmarks (414 Trials, 326 FDA Approvals): `10.5281/zenodo.25657711`
- Q1 2027 Combined Evidence Bundle (Figshare): `10.6084/m9.figshare.35495599`
- ELIXIR bio.tools Registry: `https://bio.tools/newscience`
- Software Heritage SWHIDs: `swh:1:snp:5dac13056ec46f289ab3e9f49a89215227d27eef`, `swh:1:snp:90a8961df136e871d27e7b84a4cf703006048c32`
**License:** CC BY 4.0 (data & protocol), MIT (verification scripts & Python client)

## Purpose and Scope

Biotech R&D teams, computational biologists, translational medicine groups, and life-sciences diligence analysts routinely face ambiguous claims that a therapeutic candidate is "AI-discovered" or "AI-designed." In practice, that label merges seven distinct activities: de novo molecular design, target or indication selection, high-throughput hit screening, patient-specific neoantigen selection, physics-based structure simulation, undisclosed platform claims, and conventional in-licensed programs.

This protocol defines a reproducible, primary-source workflow for separating those claims, verifying trial statuses, active-arm Serious Adverse Event (SAE) distributions, and verbatim `whyStopped` termination disclosures directly against ClinicalTrials.gov v2, cross-checking peer-reviewed validation papers and third-party benchmark audits in EMBL-EBI Europe PMC, and confirming U.S. FDA regulatory approvals in openFDA Drugs@FDA.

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

### Step 2: Cross-Verify Clinical Trial Status, Posted Outcomes, Modality SAE Rates, and Terminations

1. Query ClinicalTrials.gov v2 for each candidate's primary NCT identifier and compare `overallStatus`, `phases`, `enrollmentInfo`, `whyStopped`, and `hasResults` (interactive browser verifier at `https://newscience.ac/verify`):
   ```bash
   python3 verify.py --trials
   ```
2. Reproduce the full 7-group by clinical-stage scoreboard and stopped-trial audit table:
   ```bash
   python3 scripts/reproduce_scoreboard.py
   ```
3. Distinguish between Phase 1/2/3 enrollment counts and posted human clinical outcome tables (`resultsSection`). As of 2026-12-26:
   - **AI Molecular Design Attribution:** 38 of 141 AI-linked drugs have primary-source evidence of AI molecular design (0 FDA-approved, 3 Phase 3, 10 Phase 2, 20 Phase 1, 5 terminated, and 1 with posted ClinicalTrials.gov human results: rentosertib / NCT05938920).
   - **Modality-Matched SAE Baselines (414 Posted Trials):** Median active-arm SAE rates span Small Molecules (24.1%, n=181), Antibodies & ADCs (18.4%, n=117), RNA & Oligos (18.4%, n=44), Gene/CRISPR/Cell (45.5%, n=25), Clinical AI SaMD (3.5%, n=10), and Peptides/Vaccines (16.3%, n=35). These are raw medians, not adjusted for disease or line of therapy (`GET https://newscience.ac/api/v1/outcomes`).
   - **Terminated Trials Audit:** 108 permanently archived terminated programs (67 with verbatim sponsor `whyStopped` disclosures; `GET https://newscience.ac/api/v1/terminated`, `https://newscience.ac/terminated`).

### Step 3: Audit Underlying Computational Methods Against Independent Third-Party Benchmarks

1. Never evaluate a structure prediction, docking, single-cell, or clinical LLM method solely on author-reported test sets.
2. Load `benchmarks/independent_benchmark_audits.csv` (or `GET https://newscience.ac/api/v1/audits`) covering 50 independent third-party peer-reviewed evaluations across AlphaFold 3, Boltz-1/2, Protenix, DiffDock, scGPT, Med-PaLM 2, AMIE, and clinical imaging systems, alongside 40 model-vs-model comparisons (`https://newscience.ac/compare`).
3. Re-verify all 50 PMIDs and DOIs live against EMBL-EBI Europe PMC:
   ```bash
   python3 benchmarks/verify_audits.py
   ```

### Step 4: Inspect Target-Level Head-to-Head Evidence and Free Sample Dossier

Use the zero-dependency Python client (`newscience-bio`) to pull live head-to-head target clusters (177 target hubs) and inspect the full sourced diligence dossier schema on the free public sample (`rly-4008-lirafugratinib`):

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

### Step 6: Repeat the Audit and Record What Changed

1. Run Steps 2 and 3 again on a fixed interval. Trial status, enrollment and posted results on ClinicalTrials.gov change without notice.
2. Compare each run with the one before it by NCT identifier, and record every change of `overallStatus`, `phases`, `whyStopped` and `hasResults` with the date it was read.
3. When a source page changes or disappears, keep the quoted sentence and the date it was matched, and mark the row as no longer verifiable. Do not swap in a different sentence without recording it.

## Methodological Limitations

1. Initial AI-role attribution was LLM-assisted and every verbatim quote was matched character-for-character against its source document by script; no second person has labelled the drugs independently yet.
2. Sponsor claims in SEC filings and press releases remain sponsor claims; each row preserves the verbatim sentence and source URL for direct inspection.
3. Modality-level SAE benchmarks are confounded by indication and line of therapy; cross-modality comparisons must stratify by disease area.
