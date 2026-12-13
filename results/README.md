# TelCo-QA research results

[Detailed report (PDF)](results_discussion.pdf) · [Conference version (PDF)](conference.pdf) · [Readable chapter](full_results_analysis.md) · [Source audit](implementation_audit.md) · [Literature matrix](paper_comparison_matrix.csv)

**Reproduced 13 December 2026** against [AdithyaNeelam/TelCo-QA at 43e24bc](https://github.com/AdithyaNeelam/TelCo-QA/commit/43e24bcbe59ddc76d8a8b23d9c5a4934dbf73d74). All materials in this folder are separate from production. The tracked input workbooks and review binding were preserved.

| Measure | Primary, 7,223 | Secondary, 19,868 |
|---|---:|---:|
| M01 language/script | Blocked | Omitted |
| M02 reviewed entropy consistency | 19.60 | Omitted |
| M03 naturalness heuristic | 90.79 | 82.35 |
| M04 original field availability | 100.00 | 100.00 |
| M05 equal topic reference | 60.29 | Omitted |
| MQS | Partial, null | Partial, null |
| Possible completion | 61.28–71.28 | 34.71–94.71 |

The primary rubric covers 90% of the weight. Its lower bound is the sum of known contributions. The other ten points depend on missing language evidence. The intervals are neither confidence intervals nor final scores.

![Component results and evidence coverage](figures/overview.png)

## Evidence guide

- [Protocol](protocol.md), [run register and fingerprints](consolidated_results.csv), [versions](versions.txt), [primary manifest](primary.json), [secondary manifest](secondary.json), [component contributions](components.csv). Original manifest paths are relative to generated run directories. Raw row exports stay local.
- M01 and script diagnostics in [diagnostics.json](diagnostics.json), [aligned label counts](supplement.json), [token tests](token_baselines.csv) and [contingency counts](token_contingency.csv). Token timing measures counting and prediction, excluding loading.
- M02 [family summary](families.csv) and [pair decision tests](pair_benchmark.csv). Coverage for the binary pair rules is 545/545 after dropping one uncertain review. These are selected pairs. Timing was not isolated.
- M03 summaries, component ablations, Spearman and Pearson matrices are prefixed primary or secondary. [Source strata](sources.csv), [paired perturbations](noise.csv) and [changes](paired_deltas.csv) supplement them.
- M04 [primary counts](primarypresence.csv), [secondary counts](secondarypresence.csv) and [masking experiment](missingness.csv).
- M05 [topics](domains.csv) and [redistribution](domain_stress.csv). MQS [weight and objective sensitivity](sensitivity.csv). For an intentional zero M01 weight the endpoints both show the resulting provisional value.
- [Literature](paper_comparison_matrix.csv) groups three sources per metric. C denotes methodological comparison and D contextual evidence. Empty or unverified external details were not inferred. Published studies have no direct shared benchmark here. R01–R15 are stable source keys in Markdown and BibTeX. LaTeX numbers references by bibliography order.
- Each panel in figures/ has PNG, PDF and SVG versions. Upload this whole folder to Overleaf, select results_discussion.tex or conference.tex, and use XeLaTeX with BibTeX. comparison.tex is the shared table. typeset.py regenerates TeX from the two Markdown reports.

## Reproduce in PowerShell

Use a fresh checkout of the pinned source. Copy this results folder to its root or use the published revision when the production source is unchanged. Use fresh run paths so the script sees exactly one manifest per experiment. Regeneration writes analysis artifacts in that copy. The primary CLI writes a manifest even when it returns exit code 1 for blocked M01. Inspect the reported status before continuing. The run IDs, execution times and hardware fields vary.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r results/versions.txt
$env:PYTHONPATH = (Get-Location).Path
python main.py --input data/raw/TelCo-QA-Dataset.xlsx --text text --annotations sentiment topic --domain-mode existing --domain topic --uniform-reference --m02-version v1 --review data/reviews/metric_02/transliteration_candidates_reviewed.csv --output results/local/runA
python main.py --input "data/raw/TelCo-QA-Dataset(2).xlsx" --metrics M03 M04 --text text --annotations sentiment --output results/local/runB
python results/analysis.py results/local/runA results/local/runB
python results/supplement.py results/local/runA
python results/figures.py results/local/runA
python results/typeset.py
python -B -m pytest -p no:cacheprovider -q tests/test_master_score.py tests/test_naturalness.py tests/test_engine_scoring.py tests/test_domain.py tests/test_transliteration.py
python -B -m pytest -q -p no:cacheprovider results/test_results.py
Push-Location results
tectonic results_discussion.tex
tectonic conference.tex
Pop-Location
```

The five selected production test modules passed 42 tests. The analysis suite passed seven checks. The separate Phase 7 suite could not collect without Streamlit. The post-protocol supplement evaluates two simple label rules and an exact-string cluster bootstrap. It does not train a model. The only random resampling uses seed 42. Models, if installed, may change the primary availability state. Keep new model results separate.

## Pending model checks

Run only in a separately configured checkout with local model assets. Set the environment variables below to valid paths. The following are prefix checks. Full-corpus inference requires separate authorization, a new run directory and replacing the prefix option with --full.

```powershell
python main.py --input data/raw/TelCo-QA-Dataset.xlsx --text text --metrics M01 --model-limit 32 --indic-python "$env:INDIC_PYTHON" --ftn "$env:FTN" --ftr "$env:FTR" --output results/local/lid
python main.py --input data/raw/TelCo-QA-Dataset.xlsx --text text --metrics M02 --m02-version auto --model-limit 32 --output results/local/automatic
python main.py --input data/raw/TelCo-QA-Dataset.xlsx --text text --metrics M05 --domain-mode yama --model-limit 32 --uniform-reference --output results/local/yama
```

Independent ratings, source permissions for external redistribution and adjudicated labels remain open. The generated analyses exclude the raw workbook rows and model files. See [the audit](implementation_audit.md) for the evidence limits.
