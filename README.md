# Which drugs in human trials did AI design?

[![Zenodo DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25661243-blue)](https://doi.org/10.5281/zenodo.25661243) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![bio.tools](https://img.shields.io/badge/bio.tools-newscience-green)](https://bio.tools/newscience) [![Audits DOI](https://img.shields.io/badge/Audits%20DOI-10.5281%2Fzenodo.25651928-blue)](https://doi.org/10.5281/zenodo.25651928) [![MCP Registry](https://img.shields.io/badge/MCP-ac.newscience%2Fclinical--evidence-black)](https://newscience.ac/mcp) [![Glama MCP](https://img.shields.io/badge/Glama-MCP%20Connector-0F5132)](https://glama.ai/mcp/connectors/ac.newscience/clinical-evidence)

[![Open Clinical Evidence Notebook in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/ai-designed-drugs-clinical-evidence/blob/main/notebooks/clinical_evidence_analysis.ipynb) [![Open Benchmark Audits Notebook in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/ai-designed-drugs-clinical-evidence/blob/main/notebooks/benchmark_audits_analysis.ipynb) [![Open Terminated Trials Notebook in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/ai-designed-drugs-clinical-evidence/blob/main/notebooks/terminated_trials_and_sae_analysis.ipynb)

[![Figshare Q1 2027 DOI](https://img.shields.io/badge/Figshare%20DOI-10.6084%2Fm9.figshare.35495599-blue)](https://doi.org/10.6084/m9.figshare.35495599) [![Software Heritage](https://img.shields.io/badge/SWHID-archived-green)](https://archive.softwareheritage.org/swh:1:snp:5dac13056ec46f289ab3e9f49a89215227d27eef) [![Dev.to Python + MCP Tutorial](https://img.shields.io/badge/Dev.to-Python%20%2B%20MCP%20Tutorial-black)](https://dev.to/newscience_ac/auditing-141-ai-linked-drugs-and-50-bio-ml-benchmarks-programmatically-with-python-4hl0)



> **2 Jan 2027 Pre-JPM Update (`PROSP-CAT-27` + 100/100 A+ MCP):** We sealed **120 strictly future 2027 biotech catalysts** under SHA-256 (Zenodo DOI [`10.5281/zenodo.25888904`](https://doi.org/10.5281/zenodo.25888904)) and added Tier-1 clinical-execution vs Tier-2 disclosure-only risk tiering across **50 audited JPM 2027 products** (8 Tier-1, 17 Tier-2, 25 clean; live web-search AI caught only 9 of 45 = 20.0% of Tier-1 flags on the 120-catalyst prospective cohort). [Take the 1-minute blind evidence audit (no account)](https://newscience.ac/validation?utm_source=github&utm_medium=readme&utm_campaign=aidrugs_prosp_cat27) · [JPM 2027 Team Briefing Book & free Vertex sample](https://newscience.ac/jpm-healthcare-conference-2027/briefing-book?utm_source=github&utm_medium=readme&utm_campaign=aidrugs_prosp_cat27) · Core MCP (`100/100 A+`, CORS-ready): `https://newscience.ac/api/mcp`.
> **2 Jan 2027 Update (`PH23-CAT-27` Phase 2/3 Readout Replication + Empirical PDUFA vs Readout Split):** Across `N = 380` zero-lookahead 2023-2026 Phase 2/3 industry trials (`182` DEV / `198` sponsor-disjoint blind TEST across `91` unseen companies), our frozen execution model lifted blind TEST AUROC by `+0.0581` (`0.6040` vs `0.5459`, bootstrap `p = 0.049`, `100%` positive LOCO/LOTO) and strict prior efficacy/safety drug termination hit `81.8%` blind TEST failure PPV (`77.8%` pooled, `p = 0.027`), while sponsor FDAAA overdue gaps were refuted on readouts (`51.6%` pooled PPV, `p = 0.239`). Live JPM 2027 **Catalyst risk tiers** now apply each catalyst type's verified rule (`39` live Tier-1: `38` FDA PDUFAs + `1` readout; `6` of `50` audited JPM products), while sealed T0 `PROSP-CAT-27` (`N = 120`, SHA-256 `38043d7b...`) remains untouched. Open the [free Vertex Excel/PDF sample or $149 Team Briefing Book](https://newscience.ac/jpm-healthcare-conference-2027/briefing-book?utm_source=github&utm_medium=readme&utm_campaign=jpm2027_ph23) or take the [1-minute blind audit](https://newscience.ac/validation?utm_source=github&utm_medium=readme&utm_campaign=jpm2027_ph23).

**Which AI drug results are expected in Q1 2027?** [Run the notebook](notebooks/q1_2027_readouts.ipynb) or [open its dated evidence table](data/q1_2027_milestones_2026-12-28.csv). Check iBio’s interim data forecast alongside the separate study dates for ISM8969, AU-007 and AU-409. The notebook reads ClinicalTrials.gov by study ID, flags date changes and distinguishes a European committee opinion from a marketing decision. [Check and follow the three trials together](https://newscience.ac/clinical-trial-tracker?utm_source=github&utm_medium=referral&utm_campaign=q1_2027_evidence#NCT07581431,NCT05267626,NCT05791448).

**One drug, company, ticker or trial?** Open `https://newscience.ac/verify/<name>`, for example [rentosertib](https://newscience.ac/verify/rentosertib?utm_source=github&utm_medium=readme&utm_campaign=lookup) or [SRPT](https://newscience.ac/verify/SRPT?utm_source=github&utm_medium=readme&utm_campaign=lookup). It shows the stage, trial results, FDA dates and refusals on record, what AI did, and the source of each. As JSON: `https://newscience.ac/api/v1/verify-trial?q=rentosertib`. No key or account.

How many of the 141 drugs in this review count as AI-designed? The answer depends on what the source describes.

- **JPM Week 2027 planning session (Sun, Jan 10, 1:00-1:20 pm PT):** [Register free on Luma](https://luma.com/mf0yqqii) or open the [self-guided workshop materials](https://github.com/founden-bot/jpm-healthcare-conference-2027/tree/main/workshop) (worksheet PDF, coverage CSV, 4-prompt ICS timer) to split overlapping talks and verify Q1 readout/FDA timing wording.
- **34** have a design or optimisation label and a quote about the drug itself.
- **38** include four more whose quotes describe the company's AI design platform.
- **74** include another 36 where AI helped choose a target or disease, interpret a lab screen or select patient-specific targets. This last number measures a wider set of AI contributions.

[Compare the three definitions](https://newscience.ac/ai-designed-drugs/compare?definition=design&utm_source=github&utm_medium=referral&utm_campaign=ai-drug-definitions&utm_content=readme) or [inspect the four platform cases](https://newscience.ac/ai-designed-drugs/compare?definition=design&view=change&utm_source=github&utm_medium=referral&utm_campaign=ai-drug-definitions&utm_content=platform). Use the filters to check the source quotes and download a CSV. You can follow up to five drugs individually for free. Researcher Pro saves a selected group to your watchlist in one step.

[Run the analysis](notebooks/clinical_evidence_analysis.ipynb) against the [26 December 2026 snapshot](https://doi.org/10.5281/zenodo.25661243). The snapshot contains 136 drugs with a ClinicalTrials.gov identifier and five with stage information from company sources. The labels describe source claims. They cannot establish how much AI contributed or predict approval.

## What AI did, by group

| `ai_role` | Group | Meaning | Drugs |
|---|---|---|---|
| `ai_designed` | AI designed the molecule | The source says AI designed or optimised the molecule, or that it came from the company's AI design platform. | 38 |
| `ai_target_or_indication` | AI chose the target or disease | AI picked the biological target, or matched an existing drug to a disease. The molecule came from elsewhere. | 16 |
| `ai_supported_screening` | AI read the screen | The drug came out of a laboratory screen that machine learning ranked or read. | 15 |
| `ai_patient_specific` | AI picks each patient's targets | AI selects the tumour markers for each patient's own vaccine. | 5 |
| `physics_simulation` | Physics simulation | The source credits physics-based simulation. Machine learning may have helped, but the source does not say it designed the molecule. | 14 |
| `unclear` | Source does not say | The source does not say how this drug was found, or only describes the company in general. | 18 |
| `not_ai` | No AI in the source | The source describes how the drug was found and names no AI, or says it was licensed in. Structure-guided chemistry counts here. | 35 |

## A second reading

On 26 December 2026 two other AI models (Claude Sonnet 5.6 and Claude Haiku 5.5) labelled all 141 drugs from the quoted
sentence alone, without seeing our labels. Both come from the same maker as the model that made our labels, so they may
share its blind spots. No person has labelled the list independently yet.

| Question | Reader 1 agreed with us | Reader 2 agreed with us | The readers agreed with each other |
|---|---|---|---|
| Did AI design the molecule, yes or no? | 129 of 141 | 126 of 141 | 136 of 141 |
| Which of the seven groups? | 96 of 141 (kappa 0.61) | 88 of 141 (kappa 0.54) | 106 of 141 (kappa 0.68) |

We then read the disputed sources again, changed four labels (REC-7735, AU-409, BEN-2001 and VTX958) and replaced ten quotes
with ones that say it outright. On the yes or no question 16 drugs were in dispute, and two causes explain 12 of them. Six
sources say only that AI "discovered" or predicted the drug: that counts as designed only when the AI designs molecules, and not when
it searched a library or found a use for an existing drug. Six quotes named the company's platform without the word AI: two now have a
clearer quote, and GB-4362, GB-7624, ISM4808 and ISM6331 still read that way.
`data/second_reading.csv` holds every label of both readers with their reasons.

## The 38 drugs in the design group

The drug name links to the source that says so. The status links to the trial.

| Drug | Organization | Target | Disease | Phase | Trial status |
|---|---|---|---|---|---|
| [GB-0895](https://www.prnewswire.com/apac/news-releases/generatebiomedicines-to-initiate-global-phase-3-studies-of-gb-0895-a-long-acting-anti-tslp-antibody-for-severe-asthma-engineered-with-ai-302628300.html) | Generate:Biomedicines | TSLP | Severe Uncontrolled Asthma | 3 | [Recruiting](https://clinicaltrials.gov/study/NCT07276724) |
| [INS018_055 (Rentosertib)](https://europepmc.org/article/MED/38459338) | Insilico Medicine | TNIK | Idiopathic Pulmonary Fibrosis | 3 | [Recruiting](https://clinicaltrials.gov/study/NCT07687459) |
| [MDR-001](https://www.santelog.com/actualites-sante-nasdaq/mindrank-initiates-phase-iii-mobile-trial-mdr-001-oral-glp-1ra-small) | MindRank AI | GLP-1R | Overweight & Obesity | 3 | [Not yet recruiting](https://clinicaltrials.gov/study/NCT07274137) |
| [ABS-201](https://lite.aol.com/tech/story/0022/20260324/9677611.htm) | Absci | PRLR | Androgenetic Alopecia | 1/2 | [Recruiting](https://clinicaltrials.gov/study/NCT07317544) |
| [AU-007 (Imneskibart)](https://www.biospace.com/aulos-il-2-binding-antibody-surmounts-limits-of-existing-therapeutics-mimetics) | Aulos Bioscience | IL-2 | Unresectable Locally Advanced or Metastatic Solid Tumors | 1/2 | [Running, enrollment closed](https://clinicaltrials.gov/study/NCT05267626) |
| [BHB810](https://drug-dev.com/companys-first-ai-ai-generated-design-goes-into-human-studies/) | BigHat Biosciences | CDH17 | Advanced Gastric and Gastroesophageal Junction Adenocarcinoma | 1/2 | [Recruiting](https://clinicaltrials.gov/study/NCT07529808) |
| [IAM1363](https://www.genengnews.com/topics/artificial-intelligence/iambic-rhythm-ai-drug-developer-enters-the-clinic-targeting-her2-cancers/) | Iambic Therapeutics | HER2 | HER2-Mutated and HER2-Positive Solid Tumors | 1/2 | [Recruiting](https://clinicaltrials.gov/study/NCT06253871) |
| [IAM217](https://biospace.com/press-releases/iambic-provides-business-updates-and-third-quarter-2026-financial-results) | Iambic Therapeutics | KIF18A | Triple-Negative Breast Cancer and Advanced Solid Cancers | 1/2 | [Not yet recruiting](https://clinicaltrials.gov/study/NCT07972458) |
| [ISM3412](https://www.eurekalert.org/news-releases/1042535) | Insilico Medicine | MAT2A | Locally Advanced / Metastatic MTAP-Deleted Solid Tumors | 1/2 | [Recruiting](https://clinicaltrials.gov/study/NCT06414460) |
| [ISM5411](https://www.eurekalert.org/news-releases/1067877) | Insilico Medicine | PHD | Ulcerative Colitis | 2 | [Recruiting](https://clinicaltrials.gov/study/NCT07265570) |
| [ISM6331](https://www.eurekalert.org/news-releases/1071279) | Insilico Medicine | TEAD1-4 | Malignant Mesothelioma and NF2-Deficient Solid Tumors | 1/2 | [Recruiting](https://clinicaltrials.gov/study/NCT06566079) |
| [REC-617 (GTAEXS-617)](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) | Recursion Pharmaceuticals | CDK7 | Head and Neck Squamous Cell Carcinoma and Pancreatic Cancer | 1/2 | [Running, enrollment closed](https://clinicaltrials.gov/study/NCT05985655) |
| [REC-7735](https://finviz.com/news/377333/recursion-reports-second-quarter-financial-results-genentech-options-first-neuroscience-target-into-early-discovery-program) | Recursion Pharmaceuticals | PI3Kalpha H1047R | PIK3CA-H1047R Solid Tumors | 1/2 | [Recruiting](https://clinicaltrials.gov/study/NCT07819136) |
| [ABS-101](https://finviz.com/news/56444/absci-announces-first-participants-dosed-in-phase-1-clinical-trial-of-abs-101-a-potential-best-in-class-anti-tl1a-antibody-for-the-treatment-of-inflammatory-bowel-disease) | Absci | TL1A | Inflammatory bowel disease | 1 | No U.S. record |
| [AC676](https://www.biospace.com/accutar-biotechnology-announces-first-patient-dosed-with-ac0676-in-phase-1-study-in-patients-with-relapsed-refractory-b-cell-malignancies) | Accutar Biotechnology | BTK | Relapsed or Refractory B-Cell Malignancies | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT05780034) |
| [BD200](https://www.biopharminternational.com/view/fda-clears-ind-for-biolojic-s-bd200-the-first-ai-designed-multibody-adc-to-enter-clinical-trials) | Biolojic Design | Trop2 and Nectin-4 | Advanced or Metastatic Solid Tumors | 1 | [Not yet recruiting](https://clinicaltrials.gov/study/NCT07797907) |
| [CHM-029](https://www.biospace.com/press-releases/charm-therapeutics-advances-chm-029-a-next-generation-menin-inhibitor-designed-to-overcome-resistance-mutations-as-its-first-clinical-candidate-for-acute-myeloid-leukaemia-aml) | Charm Therapeutics | Menin-KMT2A Protein-Protein Interaction | Relapsed/Refractory NPM1-Mutant, KMT2A or NUP98-Rearranged AML | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT07751991) |
| [DSP-0038](https://www.sttinfo.fi/tiedote/69909246/exscientia-announces-second-molecule-created-using-ai-from-sumitomo-dainippon-pharma-collaboration-to-enter-phase-1-clinical-trial?publisherId=58763726) | Sumitomo Pharma | 5-HT2A antagonist and 5-HT1A agonist | Psychosis in Alzheimer's disease | 1 | No U.S. record |
| [DSP-2342](https://www.biospace.com/exscientia-announces-sixth-molecule-created-through-generative-ai-platform-to-enter-clinical-stage) | Sumitomo Pharma | 5-HT2A and 5-HT7 | Psychiatric disease | 2 | [Not yet recruiting](https://clinicaltrials.gov/study/NCT07850102) |
| [GB-0669](https://generatebiomedicines.com/news/from-computer-to-clinic-how-ai-unlocked-the-potential-of-gb-0669) | Generate:Biomedicines | SARS-CoV-2 Spike S2 Stem Helix | COVID-19 Prophylaxis / Neutralization | 1 | [Completed](https://clinicaltrials.gov/study/NCT07050511) |
| [GB-4362](https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm) | Generate:Biomedicines | Free MMAE | Advanced / Metastatic Urothelial Cancer | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT07484022) |
| [GB-5267](https://finviz.com/news/397557/roswell-park-generate-biomedicines-launch-exclusive-clinical-trial-of-armored-car-t-therapy-for-ovarian-cancer) | Generate:Biomedicines | MUC16 + IL-18 armor | Platinum-Resistant Ovarian, Peritoneal, and Fallopian Tube Cancer | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT07489287) |
| [GB-7624](https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm) | Generate:Biomedicines | IL-13 | Atopic Dermatitis | 1 | [Completed](https://clinicaltrials.gov/study/NCT06920693) |
| [ISM3091 (XL309)](https://www.eurekalert.org/news-releases/1001406) | Insilico Medicine | USP1 | BRCA-Mutant / HRD Advanced Solid Tumors | 1 | [Running, enrollment closed](https://clinicaltrials.gov/study/NCT05932862) |
| [ISM4808](https://www.eurekalert.org/news-releases/1109468) | Insilico Medicine | PHD | Anemia of Chronic Kidney Disease | 1 | [Not yet recruiting](https://clinicaltrials.gov/study/NCT07415304) |
| [ISM5939](https://europepmc.org/article/MED/40410143) | Insilico Medicine | ENPP1 | Advanced and Metastatic Solid Tumors | 1 | [Not yet recruiting](https://clinicaltrials.gov/study/NCT06724042) |
| [ISM8207](https://www.eurekalert.org/news-releases/1044804) | Insilico Medicine | QPCTL | Advanced Solid Tumors and Relapsed/Refractory B-Cell Lymphoma | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT06445517) |
| [ISM8969](https://www.eurekalert.org/news-releases/1113683) | Insilico Medicine | NLRP3 Inflammasome | Obesity-Related Inflammation and CNS/Metabolic Disease | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT07581431) |
| [ISM9528 (Insilico Early Ph1)](https://en.prnasia.com/releases/global/targeting-the-100-billion-market-insilico-medicine-nominates-ai-driven-novel-pcc-ism9528-for-pain-management-541580.shtml) | Insilico Medicine | Not disclosed (non-opioid) | Pain | Early 1 | [Completed](https://clinicaltrials.gov/study/NCT07932041) |
| [PEP08](https://en.xtalpi.com/?p=1241) | PharmaEngine | PRMT5 | MTAP-deleted solid tumors | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT06973863) |
| [REC-4539 (EXS74539)](https://www.drugtargetreview.com/article/141677/scalable-precision-design-of-complex-target-product-profiles/) | Recursion Pharmaceuticals | LSD1 | Small Cell Lung Cancer & Solid Tumors | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT07517198) |
| [RTX-117](https://en.xtalpi.com/?p=1605) | ReviR Therapeutics | eIF2B | Charcot-Marie-Tooth disease; vanishing white matter disease | 1 | No U.S. record |
| [SIGX1094R](https://www.onclive.com/view/fda-grants-fast-track-status-to-sigx1094-for-diffuse-gastric-cancer) | XtalPi / Signet Therapeutics | FAK | Diffuse Gastric Cancer & Advanced Solid Tumors | 1 | [Recruiting](https://clinicaltrials.gov/study/NCT06739291) |
| [AC176](https://www.biospace.com/accutar-biotechnology-announces-fda-clearance-of-ind-application-for-phase-1-trial-of-ac0176-in-prostate-cancer) | Accutar Biotechnology | Androgen Receptor | Metastatic Castration-Resistant Prostate Cancer | 1 | [Stopped](https://clinicaltrials.gov/study/NCT05241613) |
| [AC682](https://www.biospace.com/accutar-biotechnology-announces-first-patient-dosed-with-ac0682-in-phase-1-study-in-patients-with-er-positive-her2-negative-locally-advanced-or-metastatic-breast-cancer) | Accutar Biotechnology | Estrogen Receptor Alpha | ER+/HER2- Breast Cancer | 1 | [Stopped](https://clinicaltrials.gov/study/NCT05489679) |
| [BMS-986464 (EXS4318)](https://www.europeanpharmaceuticalreview.com/news/179265/bms-in-licensed-pkc-theta-inhibitor-enters-clinical-trials/) | Recursion Pharmaceuticals | PKC-theta | Autoimmune / Inflammatory Diseases | 1 | [Stopped](https://clinicaltrials.gov/study/NCT06144697) |
| [DSP-1181](https://www.sumitomo-pharma.com/news/20200130.html) | Sumitomo Pharma | 5-HT1A agonist | Obsessive-compulsive disorder | 1 | Stopped, no U.S. record |
| [EXS21546](https://www.sec.gov/Archives/edgar/data/1865408/000186540822000005/exai-20211231.htm) | Recursion Pharmaceuticals | A2A Adenosine Receptor | Advanced Solid Tumors | 1/2 | [Stopped](https://clinicaltrials.gov/study/NCT05920408) |

## Files

- `data/ai_role_of_drugs.csv` and `data/ai_role_of_drugs.json`: the same 141 records.
- `data/second_reading.csv`: what each of the two readers answered for each drug, and why.
- `verify.py`: checks every quote against its source page, and every trial against ClinicalTrials.gov. No packages needed.

```bash
python3 verify.py --trials
python3 verify.py --quotes --role ai_designed
```

A version that is read again from ClinicalTrials.gov every day is at
[newscience.ac/ai-designed-drugs](https://newscience.ac/ai-designed-drugs), and as
[JSON](https://newscience.ac/api/v1/ai-roles) or [CSV](https://newscience.ac/api/v1/ai-roles?format=csv). No key needed.

## Columns

| Column | What it holds |
|---|---|
| `id`, `drug`, `generic_name`, `organization` | The drug and the company or institute behind it |
| `modality`, `target`, `indication` | Kind of drug, what it acts on, and the disease |
| `ai_role`, `ai_role_label` | What AI did, one of the seven groups above |
| `quote` | The sentence the group is based on, copied word for word. "…" marks a cut |
| `quote_is_about` | `drug` when the sentence is about this drug, `platform` when it is about the company's technology |
| `source_url` | The page the quote comes from |
| `development_stage` | Furthest stage in people, or `terminated` |
| `nct_id`, `trial_title`, `trial_sponsor` | The drug's main trial on ClinicalTrials.gov |
| `trial_phase`, `trial_status`, `why_stopped` | As the registry states them |
| `enrollment`, `enrollment_type` | Number of participants, `ACTUAL` or `ESTIMATED` |
| `start_date`, `primary_completion_date`, `results_first_posted`, `registry_last_update` | Registry dates of the main trial |
| `trial_with_posted_results` | The trial of this drug whose results are posted, which can be another one than `nct_id` |
| `registry_read_on` | The day the registry fields were read |
| `record_url` | The drug's page with all its trials and papers |

## How each drug was judged

1. Every drug has one source: a paper, a filing with the U.S. securities regulator, an announcement by the
   company or its partner, or a news report.
2. The group follows from what that source says. A drug counts as designed by AI only when the source says AI designed
   or optimised the molecule, or that it came from the company's AI design platform. If it does not say, the drug is in
   `unclear`.
3. Every quote was matched against its page by a script, then the group was checked by reading it.

## Limits

- **A company's claim is still a claim.** The dataset shows who says what. It does not test whether AI made a difference.
- One sentence decides the group. Where a longer paper describes several uses of AI, the strongest one for that drug is quoted.
- The list is not complete. A drug that is missing has not been reviewed.
- ABS-101, DSP-0038, DSP-1181, RTX-117 and CLY-124 have no ClinicalTrials.gov record. Their stage comes from the company.
- `development_stage` can be further than `trial_phase` when another trial of the same drug is further along.

Found a mistake or a missing drug? [Open an issue](https://github.com/founden-bot/ai-designed-drugs-clinical-evidence/issues) with the source.

## Cite

> NewScience (2026). *What AI did for each drug in human trials* (version 1.1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25661243

## Licence

The dataset and its groups are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): reuse them for anything, with
credit to NewScience. The quoted sentences belong to their sources. ClinicalTrials.gov data is public domain in the U.S.
`verify.py` is under the MIT licence.


## Reproduce and Verify Locally

All analysis and source checks run with Python 3.9+ standard library only (zero external packages):

```bash
# Reproduce the full 7-group x clinical-stage scoreboard and stopped-trial list
python3 scripts/reproduce_scoreboard.py

# Compare every trial's status and enrollment against live ClinicalTrials.gov v2
python3 verify.py --trials

# Re-check quoted primary-source sentences word for word against their source URLs
python3 verify.py --quotes --role ai_designed
```

An interactive walkthrough with pre-computed outputs is in [`notebooks/clinical_evidence_analysis.ipynb`](notebooks/clinical_evidence_analysis.ipynb).

## Live Registry API and MCP Server

NewScience reads ClinicalTrials.gov v2, Europe PMC, and U.S. FDA openFDA again every day across 720+ tracked programs and 500+ computational biology methods.

- **Web registry and dataset page:** https://newscience.ac/ai-designed-drugs
- **Daily trial changes (results posted, stopped trials, FDA approvals):** https://newscience.ac/changes (`GET https://newscience.ac/api/v1/changes`)
- **Free sample sourced drug brief (RLY-4008 / lirafugratinib):** `GET https://newscience.ac/api/v1/dossier/rly-4008-lirafugratinib?format=markdown` (or `?format=json`)
- **OpenAPI 3.1 specification:** https://newscience.ac/api/v1/openapi.json
- **bio.tools registry entry:** https://bio.tools/newscience
- **Zenodo citable archive:** https://doi.org/10.5281/zenodo.25661243 (concept DOI: `10.5281/zenodo.25650585`)

### Connect via MCP (Claude Code, Claude Desktop, Cursor, Codex)

The official MCP Registry lists `ac.newscience/clinical-evidence`. Use `look_up` for a single drug, company, ticker or trial. Use this configuration for the full connector.

```json
{
  "mcpServers": {
    "newscience": {
      "type": "http",
      "url": "https://newscience.ac/api/mcp"
    }
  }
}
```

For automated daily or weekly email alerts when watched trials post results or stop, full CSV/JSON downloads of all 8 registry tables, personal API keys, or signed institutional webhooks, see https://newscience.ac/pricing.

<!-- publication-connector -->

### Check a publication against a trial

Connect to `https://newscience.ac/api/mcp` for clinical and company evidence or `https://newscience.ac/api/mcp/trial-publications` for papers and trials alone. Both are read-only and use Streamable HTTP without an API key.

Start with PMID 33567185. Use `tools/list` to see the current tools. If `inspect_paper_evidence` is available, pass `{"id":"33567185"}` to check how each trial cites the paper, see a preview of posted outcomes by group and find recent citing papers. Otherwise use `find_trials_for_publications` with `{"ids":["33567185"]}` for trial matches and posting dates. To go from a trial to papers, pass an NCT number as `query` to `find_trial_publications`.

A trial number in a paper is a mention. A registry table and a paper can report different analyses. Cite the PMID, the NCT number and the source of each value. A citation can disagree with the paper. Keep unavailable counts unknown.

[Check one paper from Python](https://github.com/founden-bot/clinical-trial-readouts/tree/main/publications#check-one-paper) or [look up your own PMID or DOI](https://newscience.ac/pubmed-to-nct?utm_source=github&utm_medium=guide&utm_campaign=paper_evidence).

<!-- /publication-connector -->

## Companion dataset: independent tests of AI models for biology and medicine

40 peer-reviewed studies in which others than the makers tested AI models, with what came out, only as far as each paper's abstract says it. Archived at Zenodo, all versions: [`10.5281/zenodo.25651927`](https://doi.org/10.5281/zenodo.25651927).

Version 2.1.0 (December 28, 2026) adds one study. Version 2.0.0 (December 26, 2026) corrected version 1.0.0, whose summaries said more than the abstracts and named models some studies had not tested. Please use this one.

- `benchmarks/independent_benchmark_audits.csv` and `benchmarks/independent_benchmark_audits.json`
- `benchmarks/verify_audits.py` checks every PubMed ID and DOI against Europe PMC
- Kept current at https://newscience.ac/audits (`GET https://newscience.ac/api/v1/audits`)


## Agent Skill (`SKILL.md`), Reproducible Protocol & Installable Python SDK (`newscience-bio`)

Install the included Agent Skill (`skills/newscience-clinical-evidence/SKILL.md`) in Claude Code, Codex, Cursor, or Gemini CLI, drop `.mcp.json` into your project root for read-only MCP access, or follow the step-by-step reproducible clinical evidence audit SOP in [`PROTOCOL.md`](PROTOCOL.md).

Install the zero-dependency Python 3.9+ SDK and `newscience` CLI directly from this repository:

```bash
pip install "git+https://github.com/founden-bot/ai-designed-drugs-clinical-evidence.git"
newscience scoreboard
newscience ai-roles --role ai_designed
newscience target tyk2
newscience audits --query "AlphaFold 3"
newscience changes --limit 5
newscience dossier rly-4008-lirafugratinib --markdown
newscience mcp-config
```

Or import `NewScienceClient` directly in Python / Jupyter notebooks:

```python
from newscience_bio import NewScienceClient

client = NewScienceClient()  # or pass api_key="nsci_live_..." for Pro/Institutional endpoints
scoreboard = client.outcomes()
ai_designed = client.programs(ai_role="ai_designed", limit=50)
audits = client.audits(query="AlphaFold 3")
sample_dossier = client.dossier("rly-4008-lirafugratinib")
```

## Framework Starter Templates (`examples/`)

Ready-to-run Python integration templates for biotech R&D and AI agent workflows:

- [`examples/langchain_newscience_tools.py`](examples/langchain_newscience_tools.py): Drop-in LangChain / LangGraph tools backed by live `https://newscience.ac/api/v1/*`
- [`examples/anthropic_claude_diligence.py`](examples/anthropic_claude_diligence.py): Anthropic Claude tool-use JSON schemas and local dispatcher
- [`examples/q1_2027_target_diligence.py`](examples/q1_2027_target_diligence.py): End-to-end target cluster + independent benchmark audit Markdown brief generator

Additional interactive web tools on NewScience:
- **Look up a drug, company, ticker or trial:** https://newscience.ac/verify (`GET https://newscience.ac/api/v1/verify-trial?q=NCT05938920`)
- **40 Head-to-Head Bio-ML Model Comparisons (AlphaFold 3 vs Boltz-2, RFdiffusion vs BindCraft, scGPT vs Geneformer, etc.):** https://newscience.ac/compare
- **Terminated & Stopped Clinical Trials Postmortem Database (108 trials, 67 verbatim `whyStopped`):** https://newscience.ac/terminated (`GET https://newscience.ac/api/v1/terminated`)
- **Therapeutic Area Clinical Pipelines (6 disease areas):** https://newscience.ac/areas
- **Serious health problems by kind of drug (413 trials):** https://newscience.ac/modalities
- **The same tests with 40 comparison tables:** https://github.com/founden-bot/ai-biology-benchmark-audits

You can also run the standalone CLI without installing anything:

```bash
python3 scripts/newscience_cli.py scoreboard
python3 scripts/newscience_cli.py target tyk2
python3 scripts/newscience_cli.py audits --query "AlphaFold 3"
python3 scripts/newscience_cli.py changes --limit 5
python3 scripts/newscience_cli.py dossier rly-4008-lirafugratinib --markdown
```


### 177 Head-to-Head Biological Target & Pathway Clinical Clusters (`targets/`, DOI: `10.5281/zenodo.25658864`)

Compare AI-originated, computational programmable, and FDA-approved drugs side-by-side on the exact same molecular target (177 target clusters, 732 target-program mappings across TYK2, FGFR2, PIK3CA, KRAS, GLP-1R/GIPR, NLRP3, PRMT5-MTA, HER2, EGFR, BTK, and PD-1/PD-L1). Re-verify live against ClinicalTrials.gov v2: `python3 targets/verify_targets.py --cluster tyk2`. Interactive Target Atlas: https://newscience.ac/targets | Permanent Zenodo archive: https://doi.org/10.5281/zenodo.25658864.

### How often people in 413 drug trials had a serious health problem (`outcomes/`, DOI: `10.5281/zenodo.25689417`)

For each drug: how many people got it in a trial with posted results, and how many of them had a serious health problem during that trial (a "serious adverse event"). Live list: https://newscience.ac/outcomes

| Kind of drug | Trials | Middle | Cancer (trials) | Other diseases (trials) |
|---|---:|---:|---:|---:|
| Gene editing, gene and cell therapy | 24 | 46.9% | 47.1% (9) | 45.5% (15) |
| Pills and other small molecules | 194 | 24.7% | 39.8% (80) | 10.8% (114) |
| Antibody drugs | 119 | 18.4% | 47.1% (46) | 11.0% (73) |
| RNA drugs and vaccines | 38 | 18.0% | 31.9% (4) | 15.9% (34) |
| Peptides, proteins and other | 29 | 16.3% | 36.9% (9) | 9.8% (20) |
| Medical AI tools and tests | 9 | 3.8% | 3.3% (3) | 6.7% (6) |

**Corrected on 27 December 2026.** The earlier files listed the highest percentage of any group in a trial, and for dozens of drugs that was the group on placebo or on the comparison drug. These list the largest group that got the drug, in the part of the trial that made the comparison. Five figures in `data/terminated_clinical_trials_2026` changed for the same reason. Check any row against ClinicalTrials.gov: `python3 outcomes/verify.py --sample 10`.

## Companion Open Datasets and Live Alerts (NewScience)

- **Announced Clinical Trial Readouts (306 results, 169 drugs):** [newscience.ac/outcomes](https://newscience.ac/outcomes?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/clinical-trial-readouts) | [Zenodo DOI 10.5281/zenodo.25668741](https://doi.org/10.5281/zenodo.25668741)
- **AI-Designed Drugs Primary-Source Attribution (38 of 141 AI-designed):** [newscience.ac/ai-designed-drugs](https://newscience.ac/ai-designed-drugs?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/ai-designed-drugs-clinical-evidence)
- **FDA PDUFA Decision Calendar (when the FDA decides on each drug, with the company's own sentence):** [newscience.ac/pdufa-calendar](https://newscience.ac/pdufa-calendar?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/pdufa-calendar)
- **FDA Complete Response Letters (339 applications, 454 letters):** [newscience.ac/complete-response-letters](https://newscience.ac/complete-response-letters?utm_source=github&utm_medium=repo) | [GitHub](https://github.com/founden-bot/fda-complete-response-letters)
- **After the Paper (what happened after landmark drug and AI-bio papers):** [newscience.ac/after-the-paper](https://newscience.ac/after-the-paper?utm_source=github&utm_medium=repo)
- **Free weekly email alerts (up to 5 drugs or FDA dates):** click **Follow by email** on any page. For same-day alerts, full 8-dataset CSV/JSON downloads, sourced dossiers on all 731 drugs, and API keys/webhooks, see [Researcher Pro ($49/mo) and Institutional Feed ($299/mo)](https://newscience.ac/pricing?utm_source=github&utm_medium=repo).
- **MCP Server (read-only, no API key required):** `https://newscience.ac/api/mcp`

## Apache Parquet Direct Load & Q1 2027 Biotech Catalyst Bundle

Load the Apache Parquet snapshot directly in Python (`pandas` / `pyarrow` / `duckdb`):

```python
import pandas as pd
df = pd.read_parquet("https://raw.githubusercontent.com/founden-bot/ai-designed-drugs-clinical-evidence/main/data/ai_designed_drugs.parquet")
print(len(df), df.columns.tolist())
```

- [Six clinical datasets, CSV and Parquet](https://doi.org/10.5281/zenodo.25679262) (version 1.1.1, with corrected FDA dates)
- [JPM meeting planner for Excel and the browser](https://github.com/founden-bot/jpm-healthcare-conference-2027#plan-coverage-by-company) to divide talks among colleagues and prepare questions from upcoming filings and trial results
- **J.P. Morgan Healthcare Conference 2027 Schedule (98 presenting companies, Jan 11 to 14, 2027):** https://newscience.ac/jpm-healthcare-conference-2027?utm_source=github&utm_medium=readme&utm_campaign=ai-designed-drugs-clinical-evidence
- **Biotech Catalyst Calendar 2027 (conference talks, expected trial results and FDA dates by company):** https://newscience.ac/biotech-catalyst-calendar?utm_source=github&utm_medium=readme&utm_campaign=ai-designed-drugs-clinical-evidence
- **Weekly Primary-Source Biotech Briefing (Substack):** https://newscienceac.substack.com
- **Same-day change alerts, all 731 drug dossiers & API keys:** https://newscience.ac/pricing?utm_source=github&utm_medium=readme&utm_campaign=ai-designed-drugs-clinical-evidence

## Assemble a sourced clinical-evidence diligence brief

Combine up to six AI-developed drugs and biotech companies into one sourced diligence brief with ClinicalTrials.gov trial status, primary completion date shifts against earlier registry snapshots, sponsor on-time track records, JPM 2027 presentation slots, upcoming FDA decision dates, and verbatim source citations:

- Interactive builder: [newscience.ac/diligence-brief](https://newscience.ac/diligence-brief?utm_source=github&utm_medium=readme&utm_campaign=jpm-2027-diligence-brief)
- Public JSON preview API: `GET https://newscience.ac/api/v1/diligence-brief?programs=rly-4008-lirafugratinib,tak-279-zasocitinib&preview=1`
- Zero-dependency CLI in this repo: `python3 scripts/diligence_brief.py --programs rly-4008-lirafugratinib --format pdf --out sample-brief.pdf` (single-drug sample downloads free without a key; multi-entity PDF, Markdown, and JSON exports come with Researcher Pro, 21 days free without a card).

## JPM Healthcare Conference 2027 Peer Comparison & Trial Completion Shifts

Compare 3 to 15 competing biotech companies, stock tickers, or AI-designed clinical drugs side by side on live ClinicalTrials.gov primary completion date shifts, sponsor historical on-time rates, upcoming 2027 FDA PDUFA dates, and JPM 2027 presentation slots:

- **Interactive peer builder (Excel, CSV, PDF & live catalyst alerts):** [https://newscience.ac/diligence-brief](https://newscience.ac/diligence-brief)
- **12 curated JPM 2027 sector peer slates (Big Pharma, FDA Catalysts, AI Drug Discovery, Obesity/GLP-1, Gene Editing, Oncology/ADCs, Immunology, Rare Disease, Neurology/CNS, Radiopharma, Mid-Cap Biotech, RNA/siRNA):** [GitHub Releases](https://github.com/founden-bot/jpm-healthcare-conference-2027/releases)
- **Citable open dataset (CC BY 4.0, 358 NCT shifts & 82 biotech funds):** [Zenodo DOI 10.5281/zenodo.25732663](https://doi.org/10.5281/zenodo.25732663)
- **Institutional Biotech Event Data Feed & AWS Marketplace:** [https://newscience.ac/biotech-event-data](https://newscience.ac/biotech-event-data) | [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm)
