# TelCo-QA | Results and discussion

**AdithyaNeelam/TelCo-QA** · 13 December 2026 · Exploratory evaluation · [Source snapshot](https://github.com/AdithyaNeelam/TelCo-QA/tree/43e24bcbe59ddc76d8a8b23d9c5a4934dbf73d74)

The primary workbook has complete sentiment and topic fields, yet more than half of the rows share a single topic. Three of the five naturalness components average above 99.7. Reviewed spelling consistency is low within the small set of families the review covers. These observations answer different questions. Reporting only an average would hide each of them.

## 6. Results and analysis

### 6.1 Experimental setup

We evaluated the first sheet of each workbook with the repository CLI, using existing annotations. The primary run used reviewed M02 V1, a uniform seven-topic diagnostic reference and the default exploratory weights. A separate run evaluated M03 and sentiment availability on the second workbook. All applicable non-model calculations used the full sheets. The engine requested the first 32 rows in original order for IndicLID. The worker failed before inference. No model predictions were imputed.

The evaluation ran on Windows 11 with Python 3.13.15. Manifest elapsed times were 7.59 and 3.73 seconds, respectively, including the failed model check in the first run. These are single observations. Run identifiers, SHA-256 fingerprints and component versions appear in consolidated_results.csv, components.csv and the two JSON manifests. The protocol records exploratory settings. This is not a frozen research release.

### 6.2 Dataset description

The primary sheet contains 7,223 texts and 6,421 distinct exact strings. The source column attributes 7,031 rows to mounikaiiith/Telugu_Sentiment, 140 to Twitter comments and 52 to an English–Telugu GitHub resource. This concentration restricts generalization. The second sheet has 19,868 rows, 19,724 distinct strings and zero exact text overlap with the first. It includes whitespace-aligned language codes. Source independence, near-duplicate overlap, annotation provenance and redistribution rights remain unverified. We therefore refer to the sheets by filename and omit raw sentences from these results.

| Workbook | M01 | M02 V1 | M03 | M04 | M05 | MQS | Weight covered |
|---|---|---|---|---|---|---|---|
| TelCo-QA-Dataset.xlsx | Blocked | 19.60 | 90.79 | 100.00 | 60.29 uniform | Partial, 61.28–71.28 | 90% |
| TelCo-QA-Dataset(2).xlsx | Omitted | Omitted | 82.35 | 100.00 | Omitted | Partial, 34.71–94.71 | 40% |

The intervals are mathematical completion bounds. Both stored MQS values are null. The M04 fields differ between workbooks.

![Primary components, contributions, scripts and missingness](figures/overview.png)

### 6.3 Language and script usage

All 475,179 alphabetic characters in the primary text fell into Latin (433,351) or Telugu (41,828). Of the records, 6,056 used Latin alone, 1,028 Telugu alone and 139 both. The V5 Unicode routine flagged no invalid characters or replacement characters. The two full-sheet checks therefore yielded S = U = 100. Language fit L, segment coverage, confidence distribution, abstention and S1 remain unavailable. For identified letters K and target letters T, L = 100T/K. Counting unknown letters as either entirely outside or inside the target set gives sensitivity bounds only after segment counts exist. A missing worker cannot be represented as all segments abstaining.

A supplementary test used all 290,906 secondary tokens tagged te or en. All 19,868 whitespace sequences matched their tag counts. We excluded 70,971 univ and 14,709 ne tags. Labels were accepted as workbook references without independent adjudication. A script rule assigned Latin to English and Telugu script to Telugu. It assigned 160,282 of 160,286 Telugu-tagged tokens to English. A second rule called the M03 lexicon on lowercase whitespace tokens and abstained outside two recognized classes. The results explain why a script audit alone cannot recover languages written in Roman script.

| Rule | Coverage | Overall match including abstentions as misses | Telugu F1 | English F1 |
|---|---|---|---|---|
| Script | 99.95% | 44.59% | 0.00005 | 0.617 |
| Lexicon | 32.90% | 32.24% | 0.406 | 0.573 |

The lexicon attained 97.23% Telugu precision but 25.64% recall. Neither baseline ran IndicLID. Published IndicLID results concern labeled language prediction [R01]. The Telugu–English word-level studies [R02, R03] use other train/test partitions. Their reported accuracy cannot validate S1.

### 6.4 Transliteration consistency

The V1 tokenizer yielded 84,514 occurrences, including 72,652 Roman occurrences across 968 Roman types by the ASCII token rule. The candidate vocabulary export contains 2,200 entries across scripts. The replay matched the reviewed workbook and review fingerprints. There were 546 candidate decisions (51 yes, 494 no, one unsure) and 318 separately excluded pairs. Unknown reviewer identity and dates limit the authority of this reference.

The 23 eligible families contain 9,191 occurrences, 12.65% relative to Roman occurrences or 10.88% relative to all tokens. V1 weights each family's complement of normalized Shannon entropy by occurrence count. The resulting 19.60 indicates substantial variation within selected families. Selection for variation makes extrapolation to the remaining vocabulary particularly risky. IndicXlit and sentence back-transliteration [R04–R06] generate spellings against reference strings. Here we count how usage is divided among accepted spellings. Automatic agreement requires its own retrieval and support evidence. No automatic family score or end-to-end retrieval recall was measured.

| Decision rule | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| Edit similarity at least 0.80 | 33 | 32 | 18 | .508 | .647 | .569 |
| Phonetic match | 30 | 1 | 21 | .968 | .588 | .732 |
| Both | 25 | 0 | 26 | 1.000 | .490 | .658 |

All three rules used the stored features of the same 545 binary decisions. The phonetic rule joined anni and ani despite a negative decision and missed cheyyali and cheyyalee. Requiring both signals removed its one false positive at the cost of five more missed positives. On 44 pairs with a less frequent member below ten occurrences, edit F1 was .667 and phonetic F1 .600. The 72 pairs with an English Zipf signal of at least 3.5 contained no positives. Recall there is undefined. These are conditional diagnostics on a feature-selected pool with shared tokens. An independent retrieval test would also sample outside that pool.

![Family frequencies, entropy scores and pair rules](figures/spelling.png)

### 6.5 Code-mix naturalness

The primary mean was 90.79 (SD 6.23, median 91.11, 5th–95th percentiles 80–100). High, medium and low tiers contained 6,898, 325 and zero records. Record 7,195 scored 63.61 and record 3 scored 100. The lexicon recognized 42,996 Telugu and 22,647 English tokens, with 18,372 unknown and 499 ambiguous. This diagnostic uses a different classifier from M01.

The five component means in order were 77.02 for identification coverage, 77.17 for switching stability, 99.995 for script compatibility, 99.985 for repetition and 99.77 for structure. Three near-ceiling components contribute nearly 60 points. A short English control, “good movie today”, earned 100. Reordering the same four tokens from “good movie nenu chala” to “nenu movie chala good” changed the score from 100 to 80. The latter creates alternating triples.

For comparison with code-mixing research [R07–R09], we computed a two-language intensity proxy, 100 times the minority recognized token share. It excludes unrecognized tokens and omits corpus-level switching adjustments. Its mean was 29.72 across 7,222 defined records. Spearman correlation with naturalness was −.363. The 1,268 records with zero measured intensity averaged 98.01, versus 89.25 with both languages recognized. A zero value may reflect lexicon gaps. The secondary sheet averaged 82.35 with 99 low-tier rows. The 8.44-point difference is descriptive and may reflect lexicon coverage or source composition. No independent naturalness ratings were available.

![Component spread, score distribution, correlations and ablation](figures/naturalness.png)

### 6.6 Annotation availability

All 14,446 selected primary cells and all 19,868 secondary sentiment cells were present. Both sheets were 100% complete, 0% partial and 0% empty for the selected columns. Null, blank, NA and an empty list were missing. Zero, False, a dash and the literal word unknown counted as present. The placeholder policy matters when importing another dataset.

Removing the first 3,611 sentiment entries left about 75% of cells present and 50% of records complete. Removing every sentiment label left 50% of cells but zero complete records. Cell completeness equals equal-column availability for rectangular data before rounding. Record completeness answers whether a row can support all tasks together. Constant availability yields no estimable correlation with naturalness. Confident Learning [R10] addresses label errors and would require out-of-sample probabilities and adjudication. Completeness frameworks [R11, R12] motivate keeping the questions separate.

### 6.7 Domain representativeness

Existing topic labels covered all 7,223 records. General accounted for 3,900 (53.99%), followed by Movies & Entertainment (778), Education & Students (761), Cricket & Sports (698), Technology & AI (467), Politics & Current Affairs (457) and Multiple topics (162). Entropy was 1.473 nats, normalized diversity 75.68, HHI .3323, concentration 33.23 and descriptive uniform alignment 60.29. The last measure equals the primary objective here because both references allocate one seventh to each of these categories.

A hypothetical reference assigning half its mass to sports and dividing the rest equally yielded 49.70. A 25% sports minimum yielded 38.65 because the observed share was 9.66%. These are protocol stress tests without a deployment mandate. Moving 10% of the distribution toward sports increased uniform fit to 61.28. Moving 50% lowered it to 46.74 while the minimum was already satisfied. Cyclically changing the first 722 labels raised uniform fit to 63.72. Better distributional alignment can accompany worse labels. This echoes the importance of an explicit target population [R13, R14]. Entropy [R15] alone supplies no such target. No Yama labels were used.

![Topic shares, redistribution and completion intervals](figures/domains.png)

### 6.8 Master Quality Score

The default component weights are 10%, 15%, 30%, 10% and 35%. The known contributions are 2.940, 27.237, 10.000 and 21.102 points for M02 through M05. Their sum, 61.279, is the lower bound. The unresolved 10% adds at most ten points. Equal weighting widens the range to 54.14–74.14. Halving the M02 weight gives 64.66–75.47 and increasing it by half gives 58.37–67.67. Setting M01 weight to zero produces a different, provisional four-component rubric at 68.09. It does not complete the original evaluation. The secondary interval contains the primary interval, preventing a defensible ranking.

### 6.9 Comparison with existing approaches

The literature matrix separates published evidence from local results. The 15 studies provide methodological or contextual comparisons. None used an identical annotated sample and evaluation protocol. The local token and pair baselines share references within their respective tests. The distinction matters especially for the superficially similar percentages used for accuracy, coverage, entropy consistency and distribution overlap.

### 6.10 Ablation studies

Reaveraging the four retained M03 components increased the mean by 3.44 points without coverage and 3.41 without stability. Removing script compatibility, repetition or structure reduced it by 2.30, 2.30 and 2.25 points. These are effects on scale. There is no human criterion for deciding which variant is better.

For the first 100 rows, mean score was 91.24 before intervention. Appending malformed spacing and punctuation with a trailing letter reduced the mean by 18.11, repeated good by 5.30 and alternating nenu good by 9.45. Repetition increased some individual scores by up to 8.91 points. Added recognized tokens can offset a repetition penalty. These probes change several inputs at once.

### 6.11 Statistical analysis

A supplementary bootstrap sampled 6,421 exact-text groups with replacement 2,000 times, retaining multiplicities (seed 42). The 2.5th and 97.5th percentiles of the primary M03 mean were 90.62 and 90.95. Giving each distinct string one vote yielded 90.786. The interval describes resampling under exchangeable text clusters. Shared authors, templates and source concentration remain uncontrolled. It is not a population guarantee. Correlations with component scores partly reflect arithmetic coupling. Cross-metric inference from two incomplete workbook vectors would be misleading.

### 6.12 Discussion of findings

The strongest practical finding is a disagreement between diagnostics. Fields can be fully populated while the topic mixture is concentrated. Clean formatting can coexist with large spelling variation. Even the composition score can improve after labels are corrupted. A useful dashboard should expose denominators, missing evidence and the objective alongside each value.

### 6.13 Limitations and threats to validity

The evaluation lacks independent family labels, naturalness judgments, audited topic labels, expert rankings and a verified external test collection. The second workbook's token labels have unverified provenance. Shared candidate features and sparse positive pairs constrain the spelling comparison. Missing local workers prevent full model evaluation. No full-corpus neural run was authorized or executed. Historical outputs were not pooled with these runs.

### 6.14 Research contributions

The demonstrated contribution is an auditable combination of diagnostic measures with explicit evidence requirements. The experiments show how selective coverage, ceiling effects and objective choice change interpretation. They establish neither superiority over external systems nor optimality of the weights.

## 7. Conclusion and future work

The primary dataset supports four measured components and a bounded partial MQS. For a confirmatory study, first establish independent segment labels and model provenance, then annotate variant families beyond the retrieved pool. Obtain blinded naturalness ratings from multiple Telugu–English readers stratified by script and intensity. Report agreement before testing rank correlations. Declare a deployment-specific domain reference and obtain expert dataset rankings before selecting weights. Until then, report the component profile and completion bounds together.

References R01–R15 are linked in [the literature matrix](paper_comparison_matrix.csv). [Reproduction and evidence guide](README.md).

