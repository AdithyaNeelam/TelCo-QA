# Implementation and evidence audit

The source of record is [AdithyaNeelam/TelCo-QA at 43e24bc](https://github.com/AdithyaNeelam/TelCo-QA/tree/43e24bcbe59ddc76d8a8b23d9c5a4934dbf73d74). The presentation PDF names BanuTejaChalla/TelCo-QA. At bec4548 the comparison checkout differed under src, config, data/raw and data/reviews only in two compiled Python cache entries. The reported runs were executed again at the AdithyaNeelam commit. All paths below are relative to this snapshot. The PDF was used for formula checks. No discrepancy was found in the headline formulas checked. Model-level parity remains unverified.

| Metric and implementation | Population and calculation | Evidence and constraint | Validation |
|---|---|---|---|
| M01 V5, src/metrics/indiclid_v5.py lines 17, 57–89, 114–241 and src/master_score.py lines 132–163 | FTN/FTR per script segment. Below .60 or unsupported becomes unknown. Cube root of L × S × U, using 0–100 inputs. L is target share among known letters, S target script share among alphabetic characters, U valid share among all characters. | Prefix 32 requested, zero model outputs. Separate full-sheet script counts use original text. Replacement character tracked separately by unicode_stats. | Arithmetic covered in test_master_score.py. Model accuracy and threshold sensitivity pending Python 3.12 and weights. |
| M02 reviewed V1, src/reviews.py and src/metrics/metric_02_transliteration_score.py lines 81, 562–630 | Approved connected families with at least five occurrences. H = −Σp log2 p. C = 100(1−H/log2 k) for k > 1. Aggregate rounded family scores by occurrence. | Replay specific to Sheet1, raw digest and review binding. Wordfreq 3.1.1, seed 42, FastText off. One unsure decision excluded from pair tests. | test_transliteration.py, stored frequency and weighted-mean checks. Reviewer independence unknown. |
| M02 automatic, src/m02_v2.py lines 114–165 and src/m02_protocol.py | Conditional 100Σ n A / Σ n where A = Σ c(c−1) / [n(n−1)]. Token language, IndicXlit and hybrid relationships determine support. | No trained assets verified. No automatic inference, coverage, withheld links or agreement claimed. Experimental V2 family reviews are separate. | Exploratory only, frozen research requires reviewed V1. Phase 7 test collection blocked by Streamlit. |
| M03 V1, src/metrics/metric_03_naturalness.py lines 284–599 | Mean of nonblank per-row means. L recognized share, S complement of alternating triples among comparable triples, C complement of mixed-script units, R complement of adjacent repeats, F 100 minus 25 per formatting rule triggered. Each contributes 20%. | Language gaps break switching runs. No comparable triple gives full stability. Tokens in separate scripts may be compatible. | test_naturalness.py, lexical controls, first-100 paired changes. Human validity untested. |
| M04, src/metrics/metric_04_annotation_availability.py lines 122–176 and 196 onward | Arithmetic mean of selected column percentages 100 × present / all rows. Null, empty containers, blanks and listed placeholders missing. | Only original sentiment and topic on A, sentiment on B. Missingness simulation uses unrounded independent cell proportions. | Field counts, sentinel checks, controlled masking. Correctness untested. |
| M05 3.1B, src/models.py and src/master_score.py lines 164–205 | Existing labels or Yama. On covered rows, H = −Σp ln p, NDDS = 100H/ln k for k > 1 else zero, HHI = Σp², DCI = 100HHI. DDA compares observed support to uniform. Objective = 100Σmin(p,q) or 100min(1,p_target/threshold). | Existing topics only. Minimum and references specified as hypothetical stress objectives. No generated labels treated as originals. | test_domain.py and independent total variation checks. |
| MQS, src/engine.py, config/metric_weights.json and src/master_score.py lines 257 onward | Normalize applicable rubric weights, retain unresolved shares. Partial bounds are known contributions through known plus 100 × unresolved share. | No frozen profile. Default and equal, individual 0.5×, 1.5× and zero-weight sensitivity. Zero weights change the question. | test_engine_scoring.py and test_master_score.py. No external ranking. |

## Evidence decisions

Historical standalone output files lack a shared current manifest tying all five dimensions to this evaluation. They were excluded. The preserved V1 review has a documented replay check and is the only imported review input. The two manifest copies preserve original relative artifact references. Recreate their run directories with the CLI to inspect full record exports. No raw record export is republished.

## Research questions and decision rules

| Question | Observable check | Interpretation and remaining evidence |
|---|---|---|
| RQ1 | Compare script and lexicon precision, recall and abstention on matched tags. | High script coverage can coexist with poor Telugu recall. Test V5 on independently adjudicated segments before claiming effectiveness. |
| RQ2 | Compare F1 on shared binary pairs and report occurrence support. | A useful retrieval claim also requires independently sampled missed families and cluster labels. |
| RQ3 | Test whether controlled perturbations lower mean N. | A lower mean supports sensitivity only. Seek blinded reader ratings, agreement, Spearman and Pearson on a held-out set. |
| RQ4 | Compare counts with known mask sizes and check zero and False. | Correct counts establish field detection under the specified placeholders. |
| RQ5 | Compare reference overlap to 1−TV and test saturation at threshold. | Only a prespecified real application distribution can support a deployment claim. |
| RQ6 | Test whether completion intervals separate under common rubrics. | Overlap precludes an assured ordering. Expert ranking validity remains open. |
| RQ7 | Seek conflicting signals across dimensions. | Complete metadata and concentrated topics establish descriptive complementarity. Downstream utility requires independent outcomes. |

