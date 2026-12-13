# Empirical external benchmarks

[Five-page report](report.pdf) · [Markdown](report.md) · [Methods and versions](registry.csv) · [Comparison](tables/comparison.csv) · [Published vs local](tables/published_vs_local.csv) · [Capabilities](tables/capabilities.csv) · [Execution evidence](logs/) · [Annotation guide](REVIEW.md)

The experiments use [AdithyaNeelam/TelCo-QA at ba38d3b](https://github.com/AdithyaNeelam/TelCo-QA/tree/ba38d3be06458e4cf138f917065ffb54cb36f5df). The alternative BanuTejaChalla snapshot bec4548 named in the pasted specification had matching source, config, raw data and review files, apart from two bytecode entries. Existing scores are from [the previous evaluation](../results/). The [formula audit](../results/implementation_audit.md) also covers the presentation reference. The benchmark does not change production scoring.

| Question | Measured finding | Evidence |
|---|---|---|
| M01 | Indic FT .470 vs V5 adapter .462 macro-F1 on 451 tags | [tokens](tables/M01_tokens.csv), [sentences](tables/M01_sentences.csv), [segments](tables/M01_letter_fit.csv) |
| M02 | Soundex recovered 43 positive pairs with 40 false links | [family recovery](tables/M02_results.csv) |
| M03 | Switching fraction and M03 Spearman correlation −.709, human validation pending | [indices](tables/M03_summary.csv) |
| M04 | All three systems agree after common placeholder treatment | [injections](tables/M04_detection.csv), [sentinels](tables/M04_controls.csv) |
| M05 | Character LR agreement fell from 98.99% to 54.09% on source holdouts | [grouped](tables/M05_all.csv), [sources](tables/M05_holdout.csv), [distribution](tables/M05_all_distribution.csv) |

![Shared reference comparisons](figures/decisions.png)

## Reproduction

Use a fresh copy of the checkout containing this directory. Run from the repository root on Python 3.13, in an otherwise empty parent directory. Sibling folders hold isolated assets. The SHA-256 values in logs/environment.json identify the inputs. No model weights, row predictions, workbook copies or annotation keys are included here. Raw outputs regenerate in ignored private/. No upload of raw data is needed.

```powershell
python -m venv ../bench-env
../bench-env/Scripts/Activate.ps1
python -m pip install -r external_benchmarking/requirements.txt
git clone https://github.com/saffsd/langid.py.git ../lang
git -C ../lang checkout --detach 4153583eaeeadd88212a69ab5fa61a41283ae59b
$env:PYTHONPATH = "$pwd;$pwd\..\lang"
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:GX_ANALYTICS_ENABLED = "false"
$env:GE_USAGE_STATS = "false"
python external_benchmarking/fetch.py
python scripts/fetch_dakshina_te.py --out ../dak
python main.py --input data/raw/TelCo-QA-Dataset.xlsx --text text --metrics M03 --output ../bench-m03
$run = (Get-ChildItem ../bench-m03 -Directory | Select-Object -First 1).FullName
python -B -u external_benchmarking/language.py
python -B -u external_benchmarking/spelling.py
python -B -u external_benchmarking/mix.py $run
python -B -u external_benchmarking/missing.py
python -B -u external_benchmarking/topics.py
python -B -u external_benchmarking/fast_topic.py
python -B -u external_benchmarking/holdout.py
python -B -u external_benchmarking/charts.py
python -B -m pytest -q -p no:cacheprovider external_benchmarking/test_bench.py
Push-Location external_benchmarking
python format_report.py
tectonic report.tex
Pop-Location
```

This session used isolated pip target folders on PYTHONPATH and the previously saved M03 run c2ecb25002704cd5b0c15d766837817a instead of regenerating it. Dependencies are pinned for this Windows run. The commands above recreate the same logical inputs. The report text and comparison commentary are authored for this fixed run. Review them if inputs change. Use report.tex with BibTeX and XeLaTeX on Overleaf. Six tests passed with private artifacts available. The local integrity test skips in a public-only checkout.

## Evidence conventions and limitations

- See [the candidate evidence matrix](../results/paper_comparison_matrix.csv) and references.bib for authors, publication details and prior results. The registry identifies what was actually run. Original checkpoints with routing or binding changes are classified as adapted. Full IndicLID BERT, IndicXlit with Fairseq, full-corpus production model inference and Yama were not run. The local fastText and scikit-learn topic classifiers are supervised baselines, not pretrained zero-shot models. CLD3 and Spark Deequ were not installed. No external MQS was constructed.
- For M01, sentence inference processes 7,223 rows. Indic components and V5 are limited to the 32-row prefixes. The two v1.0 binary hashes match src/models.py. Python 3.13 and the fastText community binding were used in an isolated adapter, outside the pinned production worker. V5 derives Telugu-script language directly and uses a 0.60 threshold for model evidence. Confidence fields are raw, not cross-model calibrated. Native langid.py probability normalization underflowed on 343 sentences. The final run normalizes log scores after subtracting their maximum. Initial output is retained privately for audit. M01 sentence and token CSVs store row and token positions, raw labels and confidence. No human-verified primary sentence labels exist.
- For M02, reported occurrence coverage divides by 72,652. Supported family occurrences additionally require a non-singleton group of at least five. All 545 binary decisions enter link scores, including uncovered pairs as no prediction of a link. The saved per-token and per-pair files allow alternative denominators. No variant decisions are reused on the second workbook.
- M03 shares tagging and index computation time across all three measures. Do not sum repeated timing columns. The stored N column is imported, not reconstructed. M04 stores predicted masks, injected truth and per-record completeness on the same rows. GX uses the library's actual unwrapped pandas predicate. SQL converts non-null values to strings while preserving nulls. A preliminary adapter lost nulls during conversion and was corrected before the final standardized checks.
- M05 predictors use word 1–2 gram counts with multinomial NB, character boundary 3–5 gram TF-IDF with complement NB or logistic regression, and fastText supervised word bigrams, 50 dimensions, 20 epochs and learning rate 0.5. The classifiers see text only. Probability or raw score columns use the original topic names. Test folds group identical strings. Extra source holdouts remove overlapping training strings. Seven-way reference probabilities are each 1/7. Source holdouts are post-hoc diagnostics.
- Times in the result tables are seconds on the same CPU. Language timing excludes loading. Spelling timing covers key generation and grouping. Missingness timing includes adapters. Classification includes fitting and prediction. These are not speed comparisons across tasks. Confusion CSVs omit unobserved output columns. Dashes or empty cells represent undefined measures. All raw data handling and downstream redistribution remain subject to the respective dataset terms.
