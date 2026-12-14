# incognito - 100% local anonymization powered by Gemma E4B

Local Personally Identifiable Information (PII) anonymizer for PDF documents.

*The Gemma 4 Good Hackathon — Hackathon Writeup · May 18, 2026*

Source: <https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/incognito-anonymize-pdf-with-local-ai-model>

---

## Incognito — 100% Local PII Anonymizer for PDF Documents

**Track:** Safety & Trust

## The problem

AI adoption in regulated organizations is blocked by a simple problem: documents contain PII, and there's no practical way to strip it before sharing or feeding into AI systems. Manual redaction takes 30-60 minutes per document and misses things. Cloud-based anonymization defeats the purpose — the data still leaves the building.

## The solution

- **True redaction.** PII is removed from the PDF data layer via PyMuPDF `apply_redactions()`, not drawn over with rectangles. `pdftotext` on the output returns zero PII. Metadata, XMP, and document history are stripped.
- **100% local.** GLiNER runs in-process, Gemma 4 E4B runs on-device via Ollama. No GPU required. Zero network calls at runtime except `localhost:11434`.
- **Human-in-the-loop.** Every detection is shown before redaction. Dismiss false positives, approve the rest. Non-negotiable in regulated environments.
- **Reversible mode.** Optionally produce a `.pdfkey` file — a valid redacted PDF that embeds encrypted recovery data (AES-256-GCM + Argon2id). Without the passphrase, it behaves as a standard redacted PDF. With the passphrase, the original is restored. One file, two levels of access.

## How it works

### Architecture

Incognito runs entirely on the user's machine. There is no cloud, no external API, no data leaving localhost — ever. The stack is deliberately minimal: a FastAPI server on localhost, a vanilla HTML/JS frontend, PyMuPDF for PDF manipulation, and Ollama managing the language model. There is no database, no user accounts, no persistent storage. A PDF goes in, a redacted PDF comes out, temporary files are cleaned up, and nothing stays on disk. This simplicity is not a limitation — it is the security model. With zero network egress, no stored data, and no credentials, there is nothing to breach, nothing to intercept, nothing to leak. For the user, it means the tool works offline, starts in seconds, and handles sensitive documents without requiring trust in any third party.

![Architecture](../assets/architecture.png)

### Pipeline

The detection pipeline is built in three layers, each chosen for what it is best at. The first layer is deterministic: regex patterns catch structured PII like phone numbers and email addresses with perfect precision and near-zero latency — no model needed for entities that follow predictable formats. The second layer is semantic: GLiNER, a lightweight NER model, extracts person names and addresses through learned token patterns, providing high recall at low computational cost. The third layer is dense: Gemma 4 E4B, a 4-billion-parameter language model running locally via Ollama, reads each GLiNER candidate in its surrounding context and confirms or rejects it. This is where contextual understanding kicks in — distinguishing a patient name from a hospital name, a personal address from an institutional one. On our evaluation corpus, this layered approach reaches 90.6% precision. The key insight is cost: regex and GLiNER narrow the search space in milliseconds, and Gemma spends its inference budget only on the ambiguous cases where semantic judgment actually matters. The full pipeline processes a multi-page PDF in seconds (minutes for multi-pages file) on a standard laptop.

![Pipeline architecture](../assets/pipeline.png)

### Gemma 4 E4B configuration

| Parameter | Value |
|---|---|
| Max candidates per prompt | 10 |
| Parallel workers | 5 (ThreadPoolExecutor) |
| Default on parse failure | Confirmed (over-redact rather than leak) |
| System prompt | Binary PII validator for admin/medical text |
| Prompt format | Full block text + numbered candidates, expects `ID: 0/1` lines |

## Results

### Global results

Current results on the evaluation corpus:

| Entity | Precision | Recall | F1 |
|---|---|---|---|
| Person | 1.00 | 0.87 | 0.93 |
| Address | 0.67 | 0.60 | 0.63 |
| Phone | 1.00 | 1.00 | 1.00 |
| Email | 1.00 | 1.00 | 1.00 |
| **Micro** | **0.91** | **0.83** | **0.87** |

### How Gemma 4 E4B improves the pipeline

Our PII detection pipeline uses a two-model architecture where each model plays a distinct role. GLiNER, a lightweight span-extraction NER model, acts as the recall engine: it scans every text block and proposes candidate entities. It is fast, runs locally, and catches most person names — but it has no understanding of context. It operates purely on surface patterns, which means it regularly flags organization names, facility names, or legal references as persons. On our evaluation corpus, GLiNER alone produces 5 false positives on person detection, dragging precision down to 72%.

Gemma 4 E4B steps in as a second-pass confirmation layer. For each person candidate GLiNER proposes, Gemma receives the surrounding text and the candidate, then makes a binary decision: is this a real personal name, or a false alarm? This is where a language model fundamentally differs from a NER model. GLiNER classifies spans based on learned token patterns — it knows what a name looks like.

The results confirm this division of labor. Adding Gemma confirmation eliminated 4 out of 5 false positives without losing a single true detection — precision jumped from 72% to 93%, recall stayed flat at 87%, and F1 climbed from 79% to 90%. Gemma doesn't find anything new; it filters what GLiNER found. This is exactly the right use of a language model in a privacy pipeline: not as a general-purpose NER tool (too slow, too unpredictable), but as a targeted verification step where contextual understanding makes the difference between redacting a person's name and unnecessarily redacting an institution's.

The E4B variant matters here. At 4 billion parameters, it runs on a single laptop GPU with sub-second latency per candidate — small enough for the offline, zero-network constraint of Incognito, yet capable enough to reliably parse French administrative language and make the semantic distinctions that a pattern-matching model cannot.

## Installation guide

### Prerequisites

- macOS on Apple Silicon (M1 or later)
- Ollama installed and running
- ~3 GB of free disk space (Ollama + Gemma 4 E4B model)

### Step by step

1. **Install Ollama**

   Download and install from [ollama.com](https://ollama.com). Launch it once — it runs as a background service on `127.0.0.1:11434`.

2. **Pull the Gemma 4 E4B model**

   ```bash
   ollama pull gemma4:e4b
   ```

   This downloads the 4B-parameter model (~2.5 GB). It only needs to happen once.

3. **Install Incognito**

   Open the `.dmg` file and drag Incognito into your Applications folder.

   On first launch, macOS may warn that the app is from an unidentified developer. Go to **System Settings > Privacy & Security** and click **Open Anyway**.

4. **Launch**

   Open Incognito from your Applications folder. The app starts a local web server and opens your browser at <http://127.0.0.1:8642>.

   If Ollama is not running or the model is missing, Incognito will display a status message telling you what to fix.

5. **Use**

   Drop a PDF into the upload zone. Incognito extracts text, detects PII, and presents detections for review. Dismiss any false positives, then click **Redact** to produce a cleaned PDF.

Everything runs locally. No data ever leaves your machine.

---

## Author

Béatrice Yun ([beatriceyun](https://www.kaggle.com/beatriceyun))

**Competition prize tracks:** Impact Track, Main Track

## Project links

- **GitHub repository:** <https://github.com/beatricedaniel/incognito-ai>
- **Live Demo — Incognito-0.1.0-arm64.dmg (Google Drive):** <https://drive.google.com/file/d/1XUjJgaBgp8PmQ0bpJtlJVfBQLQamjXTW/view?usp=sharing>
  — Download URL for the `.dmg` file of the application. Follow the installation guide to run the app on your laptop.
- **Backup Live Demo:** <https://github.com/beatricedaniel/incognito-ai/releases/download/v0.1.0/Incognito-0.1.0-arm64.dmg>
  — In case the Google Drive doesn't work.

## License

This Writeup has been released under the [Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) license.

## Citation

Béatrice Yun. *incognito - 100% local anonymization powered by Gemma E4B.* <https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/incognito-anonymize-pdf-with-local-ai-model>. 2026. Kaggle
