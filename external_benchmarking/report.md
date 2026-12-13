# External benchmarks for Telugu–English dataset assessment

## 1. Research gap

A multilingual language identifier can score well on a benchmark of complete sentences yet fail on a single Romanized word. A spelling normalizer can merge variants but also collapse unrelated words. The following experiments measure these behaviors on the two TelCo-QA workbooks. Only systems evaluated against the same reference and unit appear in a shared performance comparison.

## 2. Selected systems

We used released fastText and langid.py models, the two fastText components of IndicLID, a Dakshina lexical baseline, formal transliteration, phonetic keys and edit-distance clustering. We implemented three published mixing measures, evaluated the Great Expectations non-null predicate and DuckDB SQL, and trained four text classifiers. Details and release identifiers appear in registry.csv. Published sources [R01,R04,R06,R07,lui,fast,guz,deequ,sk,wang] motivate these choices. No reported experiment replicates a paper's original test split.

## 3. Common experimental setup

The main sheet contains 7,223 records and 6,421 distinct texts. The second contains 19,868 records with whitespace-aligned language tags. SHA-256 checks bind both to the previously scored files. We kept the workbook order, including duplicates, and used the existing sentiment and topic columns. The prior manifest and reviewed pair snapshot were read without modifying either. The reference for domain overlap was the same equal allocation across the seven existing topics used in the earlier exploratory protocol.

Model prefix tests use the first 32 records without random selection. Other denominators are stated separately. Execution used a Windows CPU with one OpenMP and OpenBLAS thread requested. Timings exclude checkpoint loading. They are single observations of the relevant loops, which varied in scope.

## 4. Language identification

On all primary sentences fastText selected English, Telugu and another language 4,690, 1,167 and 1,366 times, respectively. The corresponding langid.py counts were 3,312, 1,167 and 2,744. Equal Telugu totals do not establish row agreement. Neither model abstained. Reference sentence labels are unavailable.

We also compared the same 451 English or Telugu tags from the secondary prefix. The workbook contains 248 English and 203 Telugu references in this subset. We counted other languages and abstentions as misses. Macro scores average only the two target classes. Coverage means a response other than Unknown, so an out-of-pair language counts toward coverage. These are matches to supplied tags of unverified provenance.

| Method | Accuracy | Macro F1 | Coverage |
|---|---|---|---|
| fastText LID | 48.56% | .380 | 100% |
| langid.py | 51.66% | .384 | 100% |
| Indic FT components | 31.04% | .470 | 100% |
| V5 token adapter | 30.16% | .462 | 92.24% |

Neither generic model predicted Telugu on these isolated tagged words. The high English count explains why langid.py led in accuracy while the Indic components led in macro-F1. V5 abstained on 35 tokens. Its macro precision was .959 and macro recall .310. The Indic baseline routes Latin units to FTR and others to FTN without the BERT fallback. The V5 adapter applies the existing segmentation and acceptance logic to one whitespace token at a time. It is a diagnostic change of unit, outside the production worker.

The primary prefix contained 61 segments and 892 alphabetic letters. On those same segments conditional target-letter shares were 82.06% for fastText, 50.45% for langid.py, 68.95% for the Indic components and 70.93% for V5. V5 left 25 letters unidentified. These shares do not measure accuracy. We did not replace the production M01 score or complete MQS.

## 5. Spelling families

The original V1 tokenizer yielded 968 Roman types and 72,652 occurrences. This includes English. We compared recovered links against 545 binary reviews after excluding one uncertain pair. The pool contains 51 positive decisions. Uncovered pairs counted as no link. Precision is undefined for an empty set of proposed links.

| Method | Families | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| Dakshina lookup | 10 | 4 | 0 | 47 | .145 |
| ITRANS | 0 | 0 | 0 | 51 | .000 |
| Metaphone | 103 | 18 | 15 | 33 | .429 |
| Soundex | 186 | 43 | 40 | 8 | .642 |
| Edit components | 77 | 41 | 47 | 10 | .590 |

Lookup used only the Telugu training lexicon, ordering native forms by descending attestation count with lexical tie breaking. We saved up to five candidates and grouped on the first. Only 359 types and 82 reviewed pairs had full lookup support. The four positive predictions were all accepted, yet 47 positives were missed. ITRANS expects a formal convention. Its conversion produced no eligible shared keys on this lowercase vocabulary. English-oriented Soundex captured baagundi and baagundhi, but also joined anni and ani against review. Edit clustering used connected components at normalized similarity 0.80, allowing indirect links.

For families with at least two spellings and five occurrences, applying the same occurrence-weighted normalized entropy complement gave 27.10 for lookup, 42.76 for Metaphone, 46.51 for Soundex and 37.74 for edit components. Their respective occurrence bases were 3,632, 29,846, 44,767 and 18,922. Reviewed V1 yielded 19.60 on 9,191 occurrences in 23 families. Different families make score ranking invalid. Since V1 uses the decisions themselves, assigning it a test F1 against them would be circular. Independent transliteration strings and cluster labels are absent. No IndicXlit neural prediction, top-k accuracy or automatic M02 agreement is claimed.

## 6. Code-mixing and naturalness

For each row we retained English and Telugu tags, using the project's lexicon on the primary workbook and supplied codes on the second. With proportions p and 1-p, base CMI is 100 times the minority proportion. The two-language M-index is (1-H)/H, where H is the sum of squared proportions. The I-index divides changes between consecutive retained tags by the number of adjacent positions [guz]. Removing unknowns may create adjacencies. Zero retained tags leave CMI and M undefined. I requires at least two.

| Tag source | CMI | M | I |
|---|---|---|---|
| Primary lexicon | 29.72 | .669 | .432 |
| Secondary tags | 23.18 | .530 | .315 |

The primary analysis covered 7,222 rows for CMI and M and 7,213 for I. Spearman correlations with the previously recorded M03 scores were -.363, -.363 and -.709 respectively. The first two are monotone transforms in the binary setting. M03 includes switching stability, creating shared evidence. None measures agreement with humans. A blinded sample of 120 distinct texts awaits independent ratings.

## 7. Annotation availability

All systems found complete sentiment and topic columns on 14,446 original cells. We injected nested masks at nominal rates of 1%, 10%, 25% and 50% with seed 42. The injected values cycle through null, empty string, whitespace, NA, n/a, NULL as text and not annotated. No original fields were changed.

At 10%, 1,445 cells were hidden. The native GX pandas predicate and SQL IS NULL each detected 207 and missed 1,238 with zero false positives. Recall was 14.33%, F1 .251 and estimated completeness 98.57%. The original TelCo predicate detected every injected value, estimating 90.00% after rounding. Converting all declared placeholders to null before each test gave perfect detection for all three at every nonzero rate. Numeric zero and Boolean false remained present. The difference arose from the missing-value policy. Many selected placeholders are expressly supported by TelCo, so this experiment cannot establish general superiority. No label correctness was tested [R10,R11].

## 8. Domain classification and representativeness

We trained on the original text only, using stratified five-fold splits grouped by exact string with seed 42. All feature extraction was fitted inside the training partition. Each record received one held-out prediction. These results measure agreement with existing labels, whose independent correctness is unknown.

| Method | Accuracy | Macro F1 | Fit |
|---|---|---|---|
| Word multinomial NB | 98.88% | .986 | 60.08 |
| Character complement NB | 98.17% | .979 | 60.73 |
| Character logistic regression | 98.99% | .989 | 59.29 |
| Supervised fastText | 98.88% | .988 | 59.28 |

The reference overlap is 100 times one minus total variation. Existing topics scored 60.29. For these labels entropy was 1.473 nats, normalized entropy 75.68, HHI .3323 and Jensen-Shannon divergence .1534 bits relative to equal allocation. Predicted overlap differed by at most 1.02 points despite classification errors. The highest classifier agreement did not yield the closest aggregate fit.

In an additional source holdout, character logistic regression attained 53.93% on the 7,031-row Hugging Face source, 51.92% on the 52-row GitHub source and 62.86% on 140 Twitter rows. Pooling held-out predictions gave 54.09%. The largest holdout left 192 training rows and a majority General prediction alone would match 3,792 of 7,031 labels. The classifier failed to beat that simple reference on this split. Source shift and training size are confounded. Yama was not executed and the existing-label path has no classifier accuracy to compare.

## 9. Comparative discussion

The most direct result is the equivalence of the annotation checks once placeholder policies agree. The strongest model warning is the change in topic agreement across partitions. The strongest language warning is that a model can recognize none of the Telugu tags yet lead on raw matches. These findings justify keeping precision, recall, coverage and reference provenance together.

## 10. Threats to validity

The small ordered LID sample is not representative. The review pool was selected with spelling features and shares tokens. Reader identity, reliability and review independence are unknown. The two tag sources are different. Grouping identical strings does not remove templates. The distribution objective is a stress test. CPU timings include different preprocessing and training work. These descriptive tests support no significance or population-level performance claims.

## 11. Conclusion

The benchmark demonstrates that missingness conventions, abstention and source composition can change conclusions even on fixed records. Generalization remains uncertain. The next defensible comparison requires independent language, spelling-family, naturalness and topic annotations, followed by evaluation on a source excluded from every development decision.
