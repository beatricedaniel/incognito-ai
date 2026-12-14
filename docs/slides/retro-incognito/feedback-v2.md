# Feedback v2: Incognito retrospective deck

Author's review of the v1 render (`render/slide_XX.png`, 26 slides), 14/12/2026.
Written to be applied by a Claude session that has the `octo-slides` skill (`~/.claude/skills/octo-slides`, imported by `build.py`).
Slide numbers below = render numbers (`render/slide_XX.png`, same as the `[n.m]` markers in `retours.md`).

## How to apply

1. Read this file, then `spec.md`, `plan.md`, `build.py`, `docs/retrospective_deck_prep.md` and `docs/pipeline_comparison/README.md`.
2. Update `plan.md` (structure, slide types) to match the new outline below, then edit `build.py`.
3. Rebuild: `uv run --with python-pptx --with pillow python docs/slides/retro-incognito/build.py`, re-render `render/`, regenerate `retours.md`.
4. Look at every rendered slide before reporting.
5. Deck stays in French (franglais OK for the trade terms). Text in « » below is a proposal for the on-slide French wording. Rework it freely if a better phrasing fits the layout.

---

## 1. Rules for the whole deck

| # | Rule | What it means concretely |
|---|---|---|
| G1 | **No subtitles (baselines)** on any slide. | Remove the `subtitle` argument of every `slide(...)` call. If a subtitle carried a needed fact, move it to the speaker notes. |
| G2 | **No source / footnote lines at the bottom of slides.** | Remove the small grey lines: slide 3 (logo credit), 9 (« 2 documents synthétiques… »), 10 (« Trois adresses… », keep the idea in notes), 14 (« Moyenne de 3 runs… »), 15 (« Exemples illustratifs… »). Sources stay in the speaker notes. |
| G3 | **No methodology details on slides**: temperature, seed, « moyenne de 3 runs », min–max, etc. | Speaker notes only. Also remove them from the annex method block (slide 24). |
| G4 | **Diagrams only for processes or architecture.** | Keep: the pipeline (slide 13). Remove the other diagrams: the « join » on slide 3, the fork on slide 10, the cycle on slide 19 (the slide itself is replaced) and the pictogram frieze on slide 21. |
| G5 | **Other slides = a strong message + a relevant image if one exists.** Screenshots and memes are welcome. **If there is no relevant image, put none**: no logo or OCTO pictogram just to fill space. | Remove decorative pictograms: slide 12 (target), 15 (stopwatch), 17 (doc-word, usbilite), 21 (frieze). Meme ideas are listed per slide, all optional. |
| G6 | **Numbers must come from the committed comparison** (`docs/pipeline_comparison/README.md` + `pipeline_comparison.json`). | See section 3: several v1 numbers come from an earlier run and are wrong. |
| G7 | Fill every « Image à insérer » placeholder. | See section 4 (assets). |

---

## 2. Slide by slide

### Slide 1: Cover
No change.

### Slide 2: Chapter « Introduction »
No change (chapter titles: see slide 6 for the new lesson names).

### Slide 3: Two needs (ChatGPT / publication)
- Keep **only the 2 core ideas**, each with its image, side by side:
  1. **Utiliser ChatGPT sur ses documents de travail** (keep the ChatGPT logo, `images/chatgpt2.jpg`).
  2. **Publier les rapports d'évaluation des EHPAD**, illustrated by **a screenshot of Léa Salamé presenting the France 2 20h news (JT)**. See section 4, asset A1.
- Remove the join diagram and the turquoise « Retirer d'abord les données personnelles… » box (G4). The shared constraint is said aloud, or kept as a single short line if the slide feels incomplete.
- Remove the logo-credit line (G2) and the visible « [source à compléter] ».
- ⚠ Fact still unverified: « le ministre de la Santé a annoncé que tous les rapports d'évaluation des EHPAD seront rendus publics ». What could be verified: on 27/03/2025 Charlotte Parmentier-Lecocq (ministre chargée de l'Autonomie et du Handicap) made public the results of the EHPAD control plan, and ARS Île-de-France publishes all its inspection reports. No 20h segment with this announcement was found. Until the author confirms, use neutral wording: « Publier les rapports d'évaluation des EHPAD », with no minister quote on the slide.

### Slide 4: « Seul, un LLM local rate… »
- Remove the subtitle « Gemma 4 E4B utilisé comme détecteur… » (G1).
- Keep **only 2 metrics**: the hero « données ratées » number and the time. Remove the « F1 0,06 » KPI. Remove the « Ce qu'on voulait » block too, unless the slide looks empty without it (the author asked for only 2 metrics).
- ⚠ Correct the values (section 3): the committed run gives recall 0,62, so **~4 sur 10 données ratées**, not « 1 sur 2 », and **~10 min pour 7 pages**, not « 12–20 min ». Update the title to match, e.g. « Seul, un LLM local rate 4 données personnelles sur 10 ». If the author prefers the punchier « 1 sur 2 », it requires re-running and quoting that run. Do not mix the two runs.

### Slide 5: Question / answer
- **Keep only the question**: « Un LLM local est-il utile pour anonymiser ? ». Remove the answer sentence (it comes on slide 6).
- **Use the same frame as the other content slides** (the standard `slide(...)` layout, white background with the title in the usual place), not `d.focus(...)`. The dark frame made this slide look different for no reason. Put the question large and centred in the standard frame (e.g. `d.statement`).

### Slide 6: The 3 lessons (roadmap)
- New title: **« Oui, mais pas tout seul »**.
- No subtitle (G1).
- The 3 lessons become:
  1. **La nuance**: what the LLM brings (judging in context, rule in a prompt) and what it costs (not deterministic).
  2. **LLM as a judge**: give it only the verdict, inside an engineered pipeline.
  3. **Human still in the loop**: the user reviews, and keeps the original.
- Keep the « Oui » / « Pas seul » brackets only if they still make sense: « Oui » over lesson 1, « Pas tout seul » over 2 and 3. Otherwise drop them.
- Rename the chapter slides and the breadcrumb (`SECTION`) accordingly: « Leçon 1 · La nuance », « Leçon 2 · LLM as a judge », « Leçon 3 · Human in the loop ».

### Lesson 1: « La nuance » (slides 7–10, restructured)
The lesson now has **two sides**:

**Side 1: anonymization needs nuance, which deterministic NER models can't bring.**
- Slide 8 (NER vs LLM on the « Hearing Officer » extract): keep the side-by-side, but add the core explanation the author wants: **how a NER model learns its rule vs how an LLM gets it from a prompt.**
  - NER (GLiNER, spaCy, BERT): the notion of « personne » is fixed **by training** on annotated data. To change what counts (e.g. « a job title is not personal data »), you must annotate examples and **re-train / fine-tune**. Our GLiNER is used as is, with 2 labels (`person`, `address`) and per-label thresholds (`src/incognito/core/config.py`).
  - LLM: the rule is **written in the prompt**, in plain language, with **a few examples (few-shot)**. Changing the rule = editing text, no training. Real case: `GEMMA_CONFIRM_SYSTEM` in `src/incognito/core/config.py` lists what is NOT personal data (job titles, organisations, institutional addresses…) and gives 2 worked examples (« Mr. Peter Lawson… → 1 », « Saint Joseph Medical Center… → 0 »).
  - A good visual: a short excerpt of the real prompt (rule + one few-shot example) next to « GLiNER : 2 labels + seuils, règle figée à l'entraînement ». A real artefact, not a diagram.
- Slide 9 (bars, person detection without / with Gemma): keep as the proof, without subtitle or footnote. Values are correct: FP 6 → 2,7, precision 0,70 → 0,84, recall 0,93 = 0,93. Consider dropping the false-positive pair or giving it its own scale: a count next to ratios on one axis is misleading.
- Slide 10 (« Écrire la règle une fois… »): keep the message and the table (the real conflicts between prompt and labels), **remove the fork diagram** (G4) and the footnote (G2). If the slide is too thin, it can be merged into the speaker notes of slide 8/9. Author's call.

**Side 2: less determinism means inconsistent recognition and output formats, while anonymization needs both to be exact.**
New content (move here what was in Lesson 2, slide 12 « Trop fragile, trop lent, trop variable » and slide 15 « un verdict, jamais une position »):
- **Inconsistent recognition**: same input, temperature 0, fixed seed, yet results change between runs. Gemma alone: F1 0,70 to 0,77 across 3 runs; pipeline C: 2 to 3 person false positives depending on the run.
- **Unreliable output format**: invalid JSON on ~6,5 % of calls (11 to 14 out of 200 per run).
- **Positions in the text: checked and confirmed.** The app needs the exact character span to mask a PII. Gemma alone found ~22 personal data items per run, but **only 1 came with correct character offsets** (strict F1 0,06 vs 0,73 once the positions are re-computed by code). Cause: LLMs read tokens, not characters, so character offsets are a known weak spot; a NER model or a regex returns exact spans, the same every time. This belongs here because a PII detected at the wrong position is not masked.
- Suggested slide: 3 big numbers (« 1 sur 22 » positions justes, « 6,5 % » JSON invalides, « 0,70–0,77 » de F1 d'un run à l'autre), no pictogram. Meme option: « It works on my machine » / « Same prompt, different answer ».
- Keep « lent » (~10 min vs 20 s) for Lesson 2, where it justifies the smaller job.

### Lesson 2: « LLM as a judge » (slides 11–15)
- Chapter title, e.g. « Leçon 2 : LLM as a judge, pas détecteur ».
- Slide 13 (pipeline diagram, the only diagram kept):
  - **Fix the proof labels**: the « Regex exact sur téléphones et emails » box must be linked to the **Regex** box, not to GLiNER. Today the dashed line comes from the column centre, which lands under GLiNER. Split it into one proof for Regex (« exact, phones and emails ») and one for GLiNER (« finds 34 of the 35 items ») if space allows.
  - « 24 s, recall 0,97 » is the figure for Regex + GLiNER together, and the time is **20 s** (section 3).
  - Keep « Gemma : 1 ou 0, noms seulement », « 19 appels au lieu de 200 », « Gemma en échec : on garde le caviardage » and the banner « Gemma n'ajoute rien : il retire des faux positifs ».
- Slide 14 (A/B/C table): title « Même modèle, plus petit travail ». Update values (section 3), remove the footnote (G2, G3), fix the empty turquoise row under the table (also on slides 10 and 24).
- Slide 15 (verdict vs position): its « position » argument moves to Lesson 1, side 2. Keep only the before/after prompts as the « smaller job » example, or merge into slide 13. Remove the « mesurer le LLM seul d'abord » banner's pictogram (G5) and the « Exemples illustratifs » line (G2).
- Slide 12 (three weaknesses): moves to Lesson 1, side 2 (see above). Only « lent » stays in Lesson 2, as a line on slide 14.

### Lesson 3: « Human still in the loop » (slides 16–19)
- Chapter title: **« Leçon 3 : human still in the loop »** instead of « les utilisateurs veulent garder la main ». Update the breadcrumb too.
- Slide 17 (« Ce que les utilisateurs attendent vraiment »): remove the pictograms (G5). It repeats the chapter slide. Merge it into slide 18 or drop it; the author's preference is fewer, stronger slides.
- Slide 18 (« L'original revient, mais un nom oublié ne se corrige pas »): refocus it on **review**: the user can dismiss a false positive but cannot add a missed item (« Thomas R. Calderón », missed in a table cell). Fill the review-screen placeholder (section 4, A2). The Word / reversible half moves to the new slide below.
- **Slide 19 (« Faire de la revue humaine une évaluation… ») is replaced** by a slide on the **reversible, encrypted mode**:
  - Message, e.g. « Un mot de passe, et l'original revient ».
  - What it does: the redacted PDF is a `.pdfkey` that carries the original, encrypted (AES-256-GCM, key derived from a passphrase with Argon2id, embedded as a PDF attachment). Without the passphrase it is a normal redacted PDF (text really removed, `pdftotext` returns nothing). With it, the user gets the original back (`POST /api/recover`). One file, two levels of access. Code: `src/incognito/pipeline/keyfile.py`, `src/incognito/pipeline/recovery.py`.
  - Why: users need to keep working on their document. Word was tried first, and the broken layout made users reject the output.
  - Visual: original PDF next to redacted PDF (`images/ssa_original_p1.png` + `images/ssa_redacted_p1.png`, both already in the repo), plus a screenshot of the recovery (passphrase) screen if one can be taken (section 4, A3). This is a mechanism, so a small 3-step strip is acceptable (redacted + passphrase → original), or simply the two screenshots with an arrow.
  - The review-as-evaluation idea moves to the opening of the conclusion (below).

### Conclusion (slides 20–22)
- Slide 21 (manifesto) is rewritten. Remove the pictogram frieze (G4, G5). New message, the author's point:
  - **The LLM adds the last, small filter, and that filter is crucial in anonymization, where one miss costs a lot.**
  - **It is useless without well-designed engineering: PDF extraction, regex, and NLP models that find the candidates.**
  - Proposed title: « Le LLM est le dernier filtre, pas le pipeline ». Body: 2–3 short lines: (1) the nuance only an LLM brings, the last filter; (2) worthless without the engineering upstream (extraction, regex, NER: recall 0,97 comes from them); (3) the human stays in the loop and keeps the original.
  - Grounding fact for the speaker notes: a one-line PDF extraction fix (joining lines with `\n`) did more for recall than any model change.
- Slide 22 (« À retenir » + « Et ensuite ») becomes the **opening**, two ideas:
  1. **A specialised local model to find PII: OpenAI Privacy Filter** (open-weight, Apache 2.0, labels the text directly with exact spans, so no JSON or positions to break), with Gemma kept as the judge. French support still to check on the model card.
  2. **Turn human review into systematic evaluation**: let the user add a miss, not only dismiss; count corrections locally (numbers only, no content); the pipeline then gets an evaluation on real French documents, and can improve itself, **with everything staying local**. Honest caveat for the notes: it costs the user's review time, and it is not built yet.
  - The KPI band (15 → 1 min, 0,69 → 0,88, 200 → 19) may stay as the closing memorable numbers, with corrected values (section 3): **~10 min → ~1 min, F1 0,73 → 0,88, 200 → 19 appels**.
  - Drop « GLiNER fine-tuné en français » from this slide (it stays in annex slide 26).

### Slide 23: Closing
No change.

### Annexes (slides 24–26)
- Slide 24: remove the subtitle, and remove « Gemma : 3 runs, température 0, seed 42 » from the method block (G3). Update the A column with the committed values (section 3). Fix the empty turquoise row.
- Slides 25, 26: remove subtitles. Blocks currently sit in the top half of the slide: centre them vertically or give them more room.

---

## 3. Number corrections (G6)

The v1 deck quotes an **earlier run** of the same day. The committed source (`docs/pipeline_comparison/README.md`, `pipeline_comparison.json`, generated 2026-12-14) says:

| Item | v1 deck | Committed source → use this |
|---|---|---|
| A repaired: precision / recall / F1 | 0,91 / 0,56 / 0,69 | **0,89 / 0,62 / 0,73** |
| A: share of PII missed | « 1 sur 2 » | **~4 sur 10** (recall 0,62) |
| A: time for 7 pages | 12–20 min, « 15 min » | **~10 min** (9,3–10,4) |
| A: invalid JSON | 8 % (15–16 / 200) | **~6,5 %** (11–14 / 200) |
| A: correct positions | « 1 sur ~20 » | **1 sur ~22** (strict TP 1, repaired TP 20–24) |
| A: run-to-run F1 | 0,68–0,70 | **0,70–0,77** |
| B: time | 24 s | **20 s** |
| B vs A speed | ~38× | **~29×** |
| Close KPI | 15 → 1 min, 0,69 → 0,88 | **~10 → ~1 min, 0,73 → 0,88** |
| Annex, A repaired per type | Person 1,00/0,47/0,64; Address 0,68/0,43/0,53; Phone 1,00/0,73/0,84; Email 1,00/0,93/0,96 | **Person 0,97/0,60/0,74; Address 0,71/0,50/0,59; Phone 0,93/0,67/0,75; Email 1,00/0,87/0,93** |

Unchanged and correct: B 0,74 / 0,97 / 0,84; C 0,80 / 0,97 / 0,88, ~1 min, 19 calls; persons B → C: FP 6 → 2,7, precision 0,70 → 0,84, recall 0,93; strict A F1 0,06.

Also update `docs/retrospective_deck_prep.md` and the speaker notes, which carry the old numbers. The slide 14 speaker note « correction de l'extracteur pas encore commitée » is outdated: the fix is committed (`bf32760`).

---

## 4. Assets

| # | Needed for | Status | What to do |
|---|---|---|---|
| A1 | Slide 3: Léa Salamé presenting the France 2 20h | **Not in the repo; no free-licence photo found** (no Wikimedia Commons image; press photos from Abaca / Bestimage are copyrighted). She has presented the 20h Monday to Thursday since 1 September 2025. | Take a screenshot of a 20h broadcast on france.tv / franceinfo (ideally one that covers EHPAD reports) and save it as `images/salame_jt20h.jpg`. Internal talk: credit « © France Télévisions » in the speaker notes, not on the slide (G2). |
| A2 | Slide 18: Incognito review screen | **Not in the repo.** The repo has no app screenshots, only the diagrams `assets/pipeline.png` and `assets/architecture.png`. The two Desktop screenshots from 05/12 are blank. | Run the app (`uv run incognito`, Ollama running with `gemma4:e4b`; see README), upload `tests/evaluation/corpus/` documents, and capture the review screen (highlighted preview, detection list, dismiss button, « AI detection may miss some entities » disclaimer). Save as `images/review_screen.png`. |
| A3 | New reversible-mode slide | Partly available: `images/ssa_original_p1.png` and `images/ssa_redacted_p1.png` are in the repo. | Optionally capture the recovery screen (passphrase input, `recovery.js`). Save as `images/recover_screen.png`. |
| A4 | Old slide 18 « Word d'origine, mise en page cassée » | **Not in the repo**, and no Word code found in git history. | The Word story becomes one spoken line on the reversible slide. Drop the placeholder unless the author provides the screenshot. |
| A5 | Pipeline slide (optional) | `assets/pipeline.png` (hand-drawn style) exists. | Keep the native OCTO diagram on slide 13; `assets/pipeline.png` can go in the annex for Q&A. |
| A6 | Memes (optional) | — | Possible spots: Lesson 1 side 2 (non-determinism, « same prompt, different answer »), slide 4 (expectation vs reality: ChatGPT quality vs 10 min for 7 pages). Only if one fits; never as filler. |

---

## 5. New outline (for `plan.md`)

1. Cover
2. Chapter: Introduction
3. Two needs: ChatGPT + publication (logo + Salamé 20h screenshot)
4. Alone, a local LLM misses ~4 PII in 10, in ~10 min (2 metrics)
5. Question only: « Un LLM local est-il utile pour anonymiser ? » (standard frame)
6. « Oui, mais pas tout seul »: 1 La nuance · 2 LLM as a judge · 3 Human still in the loop
7. Chapter: Leçon 1 · La nuance
8. NER learns its rule by training; the LLM gets it from a prompt with few-shot examples (Hearing Officer + real prompt excerpt)
9. Proof: Gemma removes job titles without losing a real name (bars)
10. Write the rule once for prompt and labels (table, no fork; optional)
11. The cost of nuance: not deterministic: 1 position in 22, 6,5 % invalid JSON, F1 0,70–0,77 between runs
12. Chapter: Leçon 2 · LLM as a judge
13. Pipeline: tools find, Gemma says 1 or 0, human reviews (corrected proof links)
14. Same model, smaller job: A/B/C table (corrected values)
15. (Optional) Before/after prompt: a verdict, not a detection
16. Chapter: Leçon 3 · Human still in the loop
17. Review: dismiss yes, add a miss no (review screen screenshot)
18. Reversible mode: a passphrase brings the original back (screenshots)
19. Chapter: Conclusion
20. The LLM is the last filter, crucial when one miss costs a lot, and useless without the engineering upstream
21. Opening: OpenAI Privacy Filter as finder + review as local, systematic evaluation (with closing KPIs)
22. Closing
23–25. Annexes (method and per type; English model / no French tests; tracks)

---

## 6. Open points for the author

- Slide 3: confirm the EHPAD announcement (who, when, on which 20h) or keep the neutral wording.
- Slide 4: OK to switch « 1 sur 2 » to « ~4 sur 10 » (committed run)? Or re-run and quote a single run everywhere.
- Slide 10 (rule once): keep as its own slide or move to the notes?
- Slide 15 (before/after prompt): keep or merge into the pipeline slide?
