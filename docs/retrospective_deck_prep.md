# Retrospective deck - preparation (final notes)

Format: 20 min talk + 5 min Q&A. Audience: data & AI engineers.
Method: Pyramid Principle (Minto) - answer first, 3 lessons as key line, evidence below, details in backup slides.
Convention: anything between <> is a thought, an open question or a verification still to do.

Main data source: `docs/pipeline_comparison/` (README.md, pipeline_comparison.json, compare_pipelines.py, v1_detector.py), run on 2026-12-14.
Three configurations on the same corpus: **A** Gemma 4 E4B alone (V1 detector, commit `0e6c3e2`), **B** regex + GLiNER, **C** regex + GLiNER + Gemma (current pipeline).

---

## Governing thought

> **An LLM brings judgement, not autonomy.**
> It brings the nuance classic NER can't (judging in context, following a rule you write in the prompt, no retraining), but it pays for it in determinism: inconsistent detections, fragile formatted output, wrong text positions, and slowness. So it can't work alone: deterministic tools find and place, the LLM judges. And users need more than anonymization: to keep working on their document and to stay in control.

- Short version for the answer slide: "An LLM brings judgement, not autonomy."
- Full version for the synthesis slide.
- Test: ask "why?" → Lesson 1 answers "why judgement, and at what cost", Lesson 2 answers "why not alone (technically): how to pay that cost", Lesson 3 answers "why not alone (for users)".
- Order: by the logic of the answer - the "yes, but" first (Lesson 1: nuance vs determinism), then the two "not alone" reasons (Lesson 2 technical remedy, Lesson 3 users).
- <weakest link: the reversible-mode half of Lesson 3 supports "users need more than anonymization" but not "not autonomy". Fine for the full sentence; on the answer slide, say it out loud: "not alone - neither technically nor for the user">
- Pyramid check (done 2026-12-14): answer first ✓, SCQA ✓, one question ✓, 3 inductive lessons ✓, MECE (LLM strengths / LLM limits / user needs) ✓, every slide title is a message ✓, roadmap claims = claim-slide titles ✓, takeaways map 1:1 to lessons ✓, detail in backup ✓. Re-check after each edit: read only the slide titles aloud.

## Timing (20 min)

| Time | Section | Slides |
|---|---|---|
| 0:00–2:30 | Intro (SCQA) + answer | 2 |
| 2:30–3:30 | Roadmap (key line) | 1 |
| 3:30–9:00 | Lesson 1 - what an LLM brings, and its price | 4 |
| 9:00–12:30 | Lesson 2 - give it only the judgement | 3 |
| 12:30–17:00 | Lesson 3 - what users expect | 3 |
| 17:00–19:00 | Synthesis | 1 |
| 19:00–20:00 | Close + open questions | 1 |
| 20:00–25:00 | Q&A on backup slides | backup |

---

## Intro (SCQA) - ~2:30, 2 slides

- **Situation:** As an administrative agent, I see the potential of AI tools (ChatGPT, Claude) for my work, and we are asked to publish more and more documents (e.g. care-home evaluations). Both need the same thing: personal data (names, phones, emails, addresses) must be removed first, and the documents must not leave the organisation to do it.
  - <timeline: one framing line - "this was the need when ChatGPT appeared; this is what is possible locally today with Gemma 4 E4B">
  - <optional hook for Lesson 1: the two needs may not mask the same things (AI use: mask everyone; publication: residents and families, maybe not the director's name) - check with your real context>
- **Complication (R2 vs R1):**
  - R2 (what we wanted): frontier-LLM-quality anonymization, running fully on a laptop.
  - R1 (what we got with the local LLM alone): Gemma 4 E4B used as the detector scored **F1 0.06** as the app used it (of ~22 correct detections, only 1 came with the right text position). Even with positions repaired: **F1 0.73, ~4 in 10 personal data items missed, ~10 minutes for 7 pages.**
- **Question:** Is a local LLM useful for anonymizing documents?
- **Answer (one slide):** "Yes: an LLM brings judgement, not autonomy." (starts with "Yes" so it answers the question directly)
  - <no teaser number here: the R1 numbers already appear in the complication, and "0.73 → 0.88" is saved for Lesson 2 and the close - three uses would wear it out>

**Roadmap slide - ~1 min, 1 slide:** title = the answer. Below, the 3 lesson claims as full sentences. Not titled "Agenda".
1. An LLM brings the nuance classic NER can't, but loses the consistency anonymization needs.
2. Deterministic tools find and place, the LLM answers 1 or 0: give it the smallest job that needs judgement.
3. Users want to keep working on their document and stay in control of it, and that control step can become your evaluation.

---

## Lesson 1 - what an LLM brings compared with classic NER, and its price - ~5:30, 4 slides

Narrative: two sides of the same coin. **Nuance:** anonymization needs judgement (a job title isn't a person, an administration's address isn't a resident's) that NER can only learn through annotated data and retraining, while an LLM learns it from a rule + a few examples in the prompt (few-shot). **Price:** that flexibility comes with less determinism, and an anonymization process needs determinism: the same detections every run, a parseable output, exact text positions to mask.

Background - classic NER vs LLM:

| | Classic NER (GLiNER, spaCy, BERT) | LLM (Gemma) |
|---|---|---|
| Question it answers | "Does this look like a name?" | "Is this personal data about an individual?" |
| What it uses | Shape of the words: capitals, titles, nearby words | The whole text block + general world knowledge |
| Rule for what counts | Learnt from annotated examples; changing it = annotating + retraining. GLiNER picks categories at inference, but a category is one word ("person") - no exceptions | Written in the prompt + a few solved examples (few-shot: ours has 2, `config.py:78-87`); changing it = editing text |
| Consistency | Same answer every run | Varies between runs, even at temperature 0 + fixed seed |
| Output | Typed spans, nothing to parse | Generated text (JSON): can be invalid |
| Positions | Exact by construction: the tokenizer maps each token back to its character offsets | Wrong: it reads tokens, not characters, and must count what it can't see |
| Speed | Seconds | Minutes (→ Lesson 2) |

1. **Claim slide:** "Classic NER recognises what a name looks like. An LLM judges whether it's personal data, in context and following a rule you write."
   - Context line: GLiNER finds almost everything, but also flags job titles as people.
2. **Evidence slide:** "On top of GLiNER, Gemma removed most false person detections, exactly the ones its rule excludes, without losing a real one."
   - Exhibit - person detection, config B vs C (mean of 3 runs):
     - False positives: 6 → 2–3 (removed: "Senior HCV Caseworker", "Hearing Officer" ×2, sometimes "Head of Household") - the prompt's rule lists "job titles, professional roles" as not personal data (`src/incognito/core/config.py:62`): this is the "following a rule you write" half of the claim, shown in the data
     - Precision 0.70 → 0.84, F1 0.80 → 0.88, recall unchanged at 0.93
     - Whole pipeline: precision 0.74 → 0.80, F1 0.84 → 0.88, recall unchanged at 0.97
   - Supporting fact: even alone, when Gemma flags something it is usually right (precision 0.89, 0.97 on persons) - its judgement is good, its consistency isn't (→ slide 4 of this lesson).
   - Footnote: "2 synthetic English documents, 35 items: one item moves person precision by ~6 pts - indicative."
   - <remaining Gemma error: "Executive Director" sometimes kept>
3. **Next time:** "Write the rule once - what counts, about whom, in which context - and use it both as the prompt and as the labelling guide."
   - Why: the rule in the prompt and the test labels disagree today:
     - The prompt says institutional addresses aren't personal data (`src/incognito/core/config.py:62`, example "Saint Joseph Medical Center … → 0").
     - The labels mark the housing authority office address as personal data (twice) and the hospital workplace address too, but not the Social Security office address - which config C then counts as a false positive.
     - One personal address (`5318 Bryant Avenue South`, page 4) is missing from the labels, so a correct detection is counted as an error.
   - <addresses are not sent to Gemma (commit `9ea1819`): 6 address false positives remain, 4 of them are the bare words "address", "Address", "Mailing address", "Previous addresses" - trivial for an LLM to reject. Re-test sending addresses to Gemma with the current extractor: possibly a quick win, and a strong live example>
   - <fix the golden dataset (add the page-4 Bryant Avenue mention, decide on institutional addresses) and re-run before quoting final numbers>
4. **Price slide:** "The price: not consistent, not well formatted, not precise on positions." (Gemma alone, V1 detector)
   - **Not consistent:** same text, temperature 0, seed 42: 20, 21 or 24 correct detections depending on the run (recall 0.57–0.69). Probably parallel requests batched on the GPU. The app itself sets no temperature or seed (`src/incognito/ollama/manager.py`). NER: one run is enough.
   - **Not well formatted:** invalid JSON on 11–14 of 200 blocks per run (~6.5%) - those blocks lose their detections.
   - **Not precise on positions (checked):** of ~22 correct detections per run, only 1 had the right character offsets (strict F1 0.06). Why: an LLM sees tokens, not characters, so it must count characters it can't see; a token-classification NER maps each token back to its character offsets through the tokenizer, so its spans are exact by construction (boundaries can still be off, e.g. including "Mr.", but always on text it saw). Masking needs those positions. Even the "repair" depends on the LLM copying the text verbatim (`compare_pipelines.py:90`).
   - Takeaway on screen: its judgement is still good (precision 0.89). Transition to Lesson 2: keep the judgement, don't depend on its consistency.

---

## Lesson 2 - give the LLM only the judgement - ~3:30, 3 slides

Each Lesson 1 weakness gets its remedy: positions → regex + GLiNER; format → Gemma answers 1 or 0; consistency → if Gemma varies, only precision varies, recall stays GLiNER's; slowness → 19 calls instead of 200.

How the final design uses Gemma (`src/incognito/pipeline/detector.py`, `src/incognito/pipeline/detect_ner.py`):
- regex (phones, emails) → GLiNER (persons, addresses) → deduplication → Gemma reviews GLiNER's **person** candidates only.
- Gemma gets the full text block + a numbered list of candidates and answers 1 or 0 for each. Batches of 10, 5 calls in parallel.
- It never adds anything: it only removes false positives. If Gemma fails or skips a candidate, the candidate stays redacted.

1. **Claim slide:** "Give the LLM the smallest job that needs judgement." (the three weaknesses moved to Lesson 1's price slide)
   - Context line: our first version (V1) asked Gemma to find all personal data and return it as JSON with text positions.
2. **Evidence slide:** "Same model, smaller job: F1 0.73 → 0.88, 10 minutes → 1 minute."
   - Exhibit - the comparison table (`docs/pipeline_comparison/README.md`):

     | Configuration | Precision | Recall | F1 | Time, 2 docs (7 pages) | Gemma calls |
     |---|---|---|---|---|---|
     | A. Gemma alone, as the app used it | 1.00 | 0.03 | 0.06 | ~10 min | 200 |
     | A. Gemma alone, positions repaired | 0.89 | 0.62 | 0.73 | ~10 min | 200 |
     | B. Regex + GLiNER | 0.74 | 0.97 | 0.84 | 20 s | 0 |
     | C. Regex + GLiNER + Gemma (current) | 0.80 | 0.97 | 0.88 | ~1 min | 19 |

   - Slowness, the last weakness of the LLM alone: ~10 min for 7 pages vs 20 s for regex + GLiNER (~29×) and ~1 min with Gemma as reviewer.
   - Also: alone, it misses ~38% of personal data (recall 0.62) - GLiNER does the finding (recall 0.97).
   - <the app itself sets no temperature or seed (`src/incognito/ollama/manager.py`): production is likely more variable than these runs - say it, or fix it before the talk>
   - <the V1 prompt asks about "French text" on an English corpus and asks for character positions: say it upfront, it's the honest version of the comparison - the "repaired" row removes the positions problem>
3. **Next time:**
   - "Measure the LLM alone first, so its place in the pipeline comes from data, not intuition."
   - "Never ask an LLM for character positions: let a deterministic tool find spans, ask the LLM for a verdict."
   - "Constrain the output (1/0, or Ollama's structured output) and fix temperature and seed."
   - "When the LLM fails, keep the redaction."
   - <pick 2 max for the slide, the rest goes to the speaker notes>

<optional "not alone" bonus, to keep for Q&A: a one-line extraction fix (joining PDF lines with a newline, `src/incognito/pipeline/extractor.py`, committed in `bf32760`) raised recall from 0.83 (README) to 0.97 - more than any model change. Verify with a run with and without the fix before using it>

---

## Lesson 3 - users expect more than anonymization - ~4:30, 3 slides

1. **Claim slide:** "Users don't just want an anonymized document: they want to keep working with it and stay in control of it, and that control step can become your evaluation."
   - Context line: we first built for Word, because users needed to keep working on their documents.
2. **Evidence slide:** "We met the first need, and only half of the second: the original comes back, but a reviewer can't add a missed name."
   - <dense slide (two halves, ~7 points): keep 2 points per half on screen, the rest in speaker notes - or split into 2 slides and take ~30 s from the "next time" slide>
   - **Keep working with it:**
     - Word first: editing shapes broke the layout, and users rejected the output before even looking at the anonymization. <screenshot of the broken Word output - regenerate from git history if needed> <what users actually said>
     - PDF + reversible mode instead: the redacted `.pdfkey` file carries the original encrypted (AES-256-GCM, key from a passphrase with Argon2id). Without the passphrase it's a normal redacted PDF; with it, the original comes back (`src/incognito/pipeline/keyfile.py`, `src/incognito/pipeline/recovery.py`).
     - Real erasure, not black boxes: `pdftotext redacted.pdf -` returns nothing (automated leakage tests).
     - <verify the need: "get the original back" or also "re-identify an edited version"? Recovery restores the original, not an edited version - engineers may ask>
   - **Stay in control:**
     - Review screen before redaction: highlighted preview, list of detections, dismiss button, redaction only after review, disclaimer "AI detection may miss some entities".
     - But users can only **dismiss** false positives - they **can't add** something the pipeline missed (API: list, dismiss, redact - `src/incognito/api/routes.py:150-176`). Misses are the dangerous error.
     - Concrete case: config C misses `Thomas R. Calderón` (the spouse, in a table cell - GLiNER tags "spouse" instead of the name). A reviewer would see it and couldn't fix it.
     - <screenshot or 20-second demo of the review screen>
3. **Next time:** "Design the review step as an evaluation feature."
   - Let users add a missed item, not only dismiss.
   - Count corrections locally - numbers only, no content (dismissed / added, per type, per document).
   - That gives an evaluation on real French documents that never leave the machine - the test set the privacy constraint stopped us from building.
   - It isn't free: it costs the user's review time - "comes with the review step" is the honest wording.
   - <not built yet: present it as the next step, not as a feature>

---

## Conclusion - ~3 min, 2 slides

**Synthesis slide (~2 min):** the full governing thought, then 3 takeaways for their own projects:
1. Put the LLM where judgement is needed, and write the rule once for both the prompt and the labels.
2. Never give an LLM the whole job: let deterministic tools find, let the LLM judge, constrain its output, measure it alone first.
3. Build the human review as an evaluation feature: every correction is a label you don't have to create.

**Close slide (~1 min):** memorable number, then open the questions.
- "Same LLM, smaller job: from 10 minutes to 1, from F1 0.73 to 0.88, from 200 calls to 19."
- **Perspectives (2 lines on the slide, ~20 s):**
  - "Next: a dedicated personal-data model as the finder (OpenAI Privacy Filter), Gemma kept as the reviewer." → answers Lesson 2.
  - "GLiNER fine-tuned on French, with review-screen corrections as training and test data." → extends Lesson 3.
  - <keep GLiNER2 and the decoy-label idea for the backup; move decoy labels to Lesson 2's "next time" if the test confirms them>
- Speaker notes for the perspectives:
  - **OpenAI Privacy Filter** (April 2026): open-weight (Apache 2.0) model that labels personal data directly, no text generation. 1.5B parameters, 50M active. 8 categories incl. person, address, email, phone. Reported F1 0.96 on PII-Masking-300k. It fixes Lesson 2's weaknesses: exact positions in the text, no JSON to break, much faster than a chat model. OpenAI itself says organisations may need in-domain evaluation or fine-tuning to fit their own masking policies - the Lesson 1 conclusion, confirmed by the vendor.
    - <check French support on the Hugging Face model card before saying it on stage>
    - <optional: run it through `compare_pipelines.py` as a config D (Privacy Filter alone) and E (Privacy Filter + Gemma) - one table row would make the perspective concrete>
  - **GLiNER fine-tuned on French:** how the newer personal-data GLiNER versions were built - GLiNER2-PII trained on 4,910 synthetic texts in 7 languages incl. French; `urchade/gliner_multi_pii-v1` = `gliner_multi-v2.1` fine-tuned on synthetic data. Our GLiNER is used as is: 2 custom labels (`person`, `address`) and per-label thresholds (`src/incognito/core/config.py:54`), no fine-tuning.

---

## Backup slides for Q&A

- **Corpus and method:** 2 synthetic English/US PDFs (7 pages), 35 items (15 persons, 10 addresses, 5 phones, 5 emails). Match = same page + block + type, ≥ 1 character overlap. "Accuracy" = TP / (TP + FP + FN). Gemma runs × 3, temperature 0, seed 42. One item ≈ 6 pts of person precision.
- **Per-type results** (A repaired / B / C - P / R / F1):
  - Person: 1.00/0.47/0.64 - 0.70/0.93/0.80 - 0.84/0.93/0.88
  - Address: 0.68/0.43/0.53 - 0.63/1.00/0.77 - 0.63/1.00/0.77
  - Phone: 1.00/0.73/0.84 - 1.00/1.00/1.00 - 1.00/1.00/1.00
  - Email: 1.00/0.93/0.96 - 1.00/1.00/1.00 - 1.00/1.00/1.00
- **Pipeline diagram** + the Gemma prompt.
- **Why an English GLiNER model on French documents?** Current model `knowledgator/gliner-pii-large-v1.0` (backbone `microsoft/deberta-v3-large`, English), chosen over the multilingual `urchade/gliner_multi-v2.1` on the English corpus. Literature: a French-specific backbone gives a small gain at best (CamemBERT 89.1 vs mBERT 87.4 F1 on French NER); training data in the target language and task specialisation matter more (2026 multilingual NER study). Honest answer: not yet validated in French.
  - Sources: https://huggingface.co/knowledgator/gliner-pii-large-v1.0, https://huggingface.co/urchade/gliner_multi-v2.1, https://arxiv.org/abs/1911.03894, https://arxiv.org/abs/2601.06347
- **Why not French test documents?** The first evaluation used 5 real French care-home documents (commit `5975699`); they contain real personal data and can't be shared, so the shareable evaluation moved to synthetic US documents for the hackathon (commit `81b374e`) → Lesson 3's "next time" is the answer.
- **Reversible mode** details (.pdfkey: AES-256-GCM + Argon2id, embedded as a PDF attachment).
- **"What else would you try?"**
  - **Decoy labels in GLiNER:** today GLiNER only knows `person` and `address`, so "Hearing Officer" has nowhere to go but `person`. Adding `job title` and `organisation` as labels and discarding them afterwards could remove those false positives before Gemma sees them. The code already drops labels with no threshold, so it's a small change. <test it - if it works, it's a one-line story and could move to Lesson 2>
  - **GLiNER2 family:** GLiNER2 (Fastino, EMNLP 2025) does entity extraction, text classification and structured extraction in one model, runs on CPU, multilingual checkpoints; GLiNER2.5 since. GLiNER2-PII: 42 personal-data categories, but self-reported English-only scores and low precision by its own card (flags too much). Mention as "the ecosystem is moving fast", not as a recommendation.
  - **Synthetic French data:** multilingual synthetic PII dataset with French (E3-JSI `synthetic-multi-pii-ner-v1`); NERPA as a worked example of GLiNER fine-tuning on synthetic snippets (English).
  - Sources:
    - https://openai.com/index/introducing-openai-privacy-filter/
    - https://venturebeat.com/data/openai-launches-privacy-filter-an-open-source-on-device-data-sanitization-model-that-removes-personal-information-from-enterprise-datasets
    - https://arxiv.org/abs/2507.18546 (GLiNER2)
    - https://github.com/fastino-ai/GLiNER2
    - https://huggingface.co/fastino/gliner2.5-base-v1
    - https://arxiv.org/abs/2605.09973 (GLiNER2-PII)
    - https://build.nvidia.com/fastino/gliner2-pii/modelcard
    - https://huggingface.co/datasets/E3-JSI/synthetic-multi-pii-ner-v1
    - https://huggingface.co/OvermindLab/nerpa

---

## To-do before the talk

- <commit the extractor change (`src/incognito/pipeline/extractor.py`) and `tests/test_golden_alignment.py`: all comparison numbers depend on it>
- <re-run `compare_pipelines.py`: the saved `pipeline_comparison.json` has an older format than the script writes (no error list, commit or date) - the "remaining errors" in the README aren't in the JSON>
- <fix the golden dataset (page-4 Bryant Avenue mention; decide institutional addresses) and re-run>
- <test sending addresses to Gemma with the current extractor (4 of 6 address false positives are bare words)>
- <set temperature/seed in `src/incognito/ollama/manager.py`, or say production isn't fixed>
- <update the main README results: they predate the extractor fix (P 0.91 / R 0.83 / F1 0.87 and the "4 of 5" table)>
- <screenshot of the broken Word output; screenshot/demo of the review screen>
- <clarify the user need behind Word (get the original back vs re-identify an edited version)>
- <decide whether to use the two-policies hook (AI use vs publication) in the intro>
- <check OpenAI Privacy Filter's French support on its model card>
- <optional: test GLiNER decoy labels (`job title`, `organisation`) and OpenAI Privacy Filter as extra configs in `compare_pipelines.py`>
