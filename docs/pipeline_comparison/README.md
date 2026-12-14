# Pipeline comparison — Gemma only vs regex + GLiNER vs regex + GLiNER + Gemma

Generated 2026-12-14 (git `af3cd7d` + uncommitted extractor fix), on this MacBook
(Gemma 4 E4B via Ollama 0.40, 100% GPU).
Corpus: the 2 synthetic documents in `tests/evaluation/corpus/` (7 pages, 35 annotated entities:
15 person, 10 address, 5 phone, 5 email). Extractor with lines joined by `\n` (golden dataset 35/35 aligned).
Scorer: same matching as `score_detections()` in `tests/test_pipeline_f1.py`
(same page + block + entity type, ≥ 1 character overlap).
Gemma calls: temperature 0, seed 42. Gemma configs run 3 times; regex + GLiNER is deterministic (1 run).
"Accuracy" = TP / (TP + FP + FN): NER has no true negatives, so classic accuracy is undefined.

**All numbers below come from `pipeline_comparison.json` in this folder** (`configs.<A|B|C>.summary`
for means, min/max, median and standard deviation; `*_errors` for the error lists; `per_run` for each run).
Reproduce from repo root: `uv run python docs/pipeline_comparison/compare_pipelines.py`
(needs `gemma4:e4b` in Ollama; ~15 min).

## Results (micro-averaged, mean of runs, min–max in brackets)

| Configuration | Precision | Recall | F1 | Accuracy | Time, 2 docs | Gemma calls |
|---|---|---|---|---|---|---|
| A. Gemma only — strict (as the app used it) | 1.00 | 0.03 | **0.06** | 0.03 | ~10 min (9.3–10.4) | 200 |
| A. Gemma only — offsets repaired | 0.89 | 0.62 | **0.73** (0.70–0.77) | 0.57 | ~10 min (9.3–10.4) | 200 |
| B. Regex + GLiNER | 0.74 | 0.97 | **0.84** | 0.72 | 20 s | 0 |
| C. Regex + GLiNER + Gemma (current) | 0.80 | 0.97 | **0.88** (0.87–0.88) | 0.78 | ~1 min (53–84 s) | 19 |

Gemma only also returned invalid JSON on 11–14 of 200 blocks per run (~6.5%).

### Per entity type (P / R / F1, mean)

| Entity | A, repaired | B | C |
|---|---|---|---|
| Person | 0.97 / 0.60 / 0.74 | 0.70 / 0.93 / 0.80 | 0.84 / 0.93 / 0.88 |
| Address | 0.71 / 0.50 / 0.59 | 0.63 / 1.00 / 0.77 | 0.63 / 1.00 / 0.77 |
| Phone | 0.93 / 0.67 / 0.75 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| Email | 1.00 / 0.87 / 0.93 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |

## What it shows

1. **Gemma alone can't be used as is.** Its character offsets are almost never right: 1 entity out of 35
   survives the app's offset check (F1 0.06). Even with offsets repaired, it misses ~40% of the PII
   (recall 0.62; 9 entities missed in all 3 runs, including 5 person names), returns invalid JSON on ~6.5%
   of blocks, and takes ~10 min for 7 pages. When it does flag something, it is usually right (precision 0.89).
2. **GLiNER does the finding.** Regex + GLiNER finds 34/35 entities in 20 s, ~29× faster than Gemma alone,
   with recall 0.97 vs 0.62.
3. **Gemma is worth it as a filter.** On top of GLiNER, it removes 3–4 of the 6 person false positives
   (job titles "Senior HCV Caseworker", "Hearing Officer" ×2, and "Head of Household" in 1 run of 3),
   for +6 pts precision, +3.6 pts F1, zero recall loss, at ~35 s extra (median; 33–64 s), with 19 calls instead of 200.
4. Answer to the retrospective question: an LLM helps anonymization, but only in the role it's good at
   (judging context on a few candidates), not as the detector.

## Remaining errors, config C (from `configs.C.summary.plain_errors`)

| Kind | Entity | Text | Runs |
|---|---|---|---|
| FN | person | Thomas R. Calderón (table cell; GLiNER tags "spouse" instead) | 3/3 |
| FP | address | 5318 Bryant Avenue South (page 4) — **real PII missing from the golden dataset** | 3/3 |
| FP | address | "Address", "Previous addresses", "Mailing address", "address" (labels) | 3/3 |
| FP | address | 600 Williamson Avenue · Cleveland (SSA office, institutional) | 3/3 |
| FP | person | "Executive Director", "spouse" | 3/3 |
| FP | person | "Head of Household" | 2/3 |

Addresses are not sent to Gemma, so the 6 address false positives are untouched; 5 of them are
labels or an institutional address that the confirmation prompt is written to reject.

Gemma only (A, repaired) also produced odd false positives: a date of birth tagged as a person
("04 / 22 / 1983") and a masked SSN tagged as a phone ("XXX-XX-4729"), each in 1 run of 3.

## Caveats

- 35 entities in 2 documents: one entity moves person precision by ~6 pts.
- Temperature 0 + seed did not make Gemma fully deterministic (C person FP varied 2–3, A repaired F1
  0.70–0.77), probably due to parallel requests being batched on the GPU.
- The Gemma-only prompt (V1) asks about "French text" while the corpus is English, and asks for
  character offsets, which LLMs are known to be bad at. The "repaired" row removes the offset problem.
- An earlier run the same day (before error lists were recorded) gave the same picture with slightly
  different Gemma-only numbers (repaired F1 0.69, ~15 min); the regex + GLiNER and current pipeline
  numbers were the same.
- Compared with the README (P 0.91 / R 0.83 / F1 0.87): the extractor fix raises recall to 0.97 but
  surfaces more false positives, so precision falls to 0.80; F1 is about the same (0.88).
