"""Compare three detection configurations on the synthetic golden corpus.

  A  Gemma only (V1 detector from commit 0e6c3e2), scored strict and repaired
  B  Regex + GLiNER (no Gemma)
  C  Regex + GLiNER + Gemma confirmation (current pipeline)

Run from repo root:  uv run python docs/pipeline_comparison/compare_pipelines.py
Gemma calls use temperature 0 and seed 42; nothing under src/ is modified.
Writes pipeline_comparison.json next to this script, with per-run results,
per-run errors (false positives and misses) and summary statistics.
"""

from __future__ import annotations

import json
import statistics
import subprocess
import sys
import time
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

import httpx

HERE = Path(__file__).parent
sys.path.insert(0, str(Path.cwd() / "tests"))
sys.path.insert(0, str(HERE))

import v1_detector  # noqa: E402
from test_pipeline_f1 import (  # noqa: E402
    CORPUS_PAIRS,
    EntityCounts,
    F1Result,
    GroundTruth,
    _aggregate_counts,
    _compute_counts,
    _load_ground_truth,
    _match_address_fragments,
    _match_non_address,
)

from incognito.core.config import OLLAMA_BASE_URL, OLLAMA_MODEL  # noqa: E402
from incognito.core.exceptions import DetectionError, OllamaError  # noqa: E402
from incognito.gliner.loader import load_model  # noqa: E402
from incognito.models import RawDetection, TextBlock  # noqa: E402
from incognito.pipeline.detect_ner import deduplicate, detect_gliner  # noqa: E402
from incognito.pipeline.detect_regex import detect_regex  # noqa: E402
from incognito.pipeline.detector import detect  # noqa: E402
from incognito.pipeline.extractor import extract_blocks  # noqa: E402

RUNS = 3
OPTIONS = {"temperature": 0, "seed": 42}
ENTITY_KEYS = ("micro", "person", "address", "phone", "email")
METRIC_KEYS = ("tp", "fp", "fn", "precision", "recall", "f1", "accuracy")
STATS = {"calls": 0, "errors": 0}


def generate(prompt: str, system: str = "") -> str:
    """Same as incognito.ollama.manager.generate, plus deterministic options."""
    STATS["calls"] += 1
    payload: dict[str, object] = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": OPTIONS,
    }
    if system:
        payload["system"] = system
    try:
        resp = httpx.post(f"{OLLAMA_BASE_URL}/api/generate", json=payload, timeout=120.0)
        resp.raise_for_status()
        return str(resp.json().get("response", ""))
    except (httpx.HTTPError, ValueError) as exc:
        STATS["errors"] += 1
        raise OllamaError("Ollama inference request failed") from exc


# --- scoring helpers -------------------------------------------------------


def strict_filter(dets: list[RawDetection], by_key: dict) -> list[RawDetection]:
    return [
        d for d in dets
        if 0 <= d.start < d.end <= len(by_key[(d.page, d.block_index)])
        and by_key[(d.page, d.block_index)][d.start : d.end] == d.text
    ]


def repair(dets: list[RawDetection], by_key: dict) -> list[RawDetection]:
    out = []
    for d in dets:
        text = by_key[(d.page, d.block_index)]
        hits = [i for i in range(len(text)) if d.text and text.startswith(d.text, i)]
        if hits:
            i = min(hits, key=lambda h: abs(h - d.start))
            out.append(d.model_copy(update={"start": i, "end": i + len(d.text)}))
    return out


def score_with_errors(
    gt: list[GroundTruth], dets: list[RawDetection], doc: str
) -> tuple[F1Result, list[dict[str, object]]]:
    """Same matching as score_detections(), but also returns the unmatched items."""
    matched_gt: set[int] = set()
    matched_det: set[int] = set()
    _match_non_address(gt, dets, matched_gt, matched_det)
    _match_address_fragments(gt, dets, matched_gt, matched_det)
    result = _compute_counts(gt, dets, matched_gt, matched_det)
    errors: list[dict[str, object]] = [
        {"kind": "FP", "doc": doc, "entity_type": str(d.entity_type), "text": d.text,
         "page": d.page, "block_index": d.block_index}
        for i, d in enumerate(dets) if i not in matched_det
    ] + [
        {"kind": "FN", "doc": doc, "entity_type": g.entity_type, "text": g.text,
         "page": g.page, "block_index": g.block_index}
        for i, g in enumerate(gt) if i not in matched_gt
    ]
    return result, errors


def metrics(c: EntityCounts) -> dict[str, float | int]:
    denom = c.tp + c.fp + c.fn
    return {
        "tp": c.tp, "fp": c.fp, "fn": c.fn,
        "precision": round(c.precision, 4), "recall": round(c.recall, 4),
        "f1": round(c.f1, 4), "accuracy": round(c.tp / denom, 4) if denom else 0.0,
    }


def summarize(results: list[F1Result]) -> dict[str, dict[str, float | int]]:
    agg = _aggregate_counts(results)
    return {"micro": metrics(agg.micro), **{k: metrics(v) for k, v in agg.per_entity.items()}}


def describe(values: list[float]) -> dict[str, float]:
    out = {
        "mean": round(statistics.mean(values), 4),
        "min": round(min(values), 4),
        "max": round(max(values), 4),
        "median": round(statistics.median(values), 4),
    }
    out["stdev"] = round(statistics.stdev(values), 4) if len(values) > 1 else 0.0
    return out


# --- configurations ---------------------------------------------------------


def run_a(blocks: list[TextBlock]) -> tuple[list[RawDetection], int]:
    raw, parse_failures = [], 0
    for b in blocks:
        try:
            raw.extend(v1_detector._detect_block(b, generate))
        except DetectionError:
            parse_failures += 1
    return raw, parse_failures


def run_b(blocks: list[TextBlock]) -> list[RawDetection]:
    regex = detect_regex(blocks)
    return deduplicate(regex, detect_gliner(blocks))


def run_c(blocks: list[TextBlock]) -> list[RawDetection]:
    return detect(blocks, generate)


CONFIGS = {
    "A": {"label": "Gemma only (V1, commit 0e6c3e2)", "runs": RUNS, "modes": ["strict", "repaired"]},
    "B": {"label": "Regex + GLiNER", "runs": 1, "modes": ["plain"]},
    "C": {"label": "Regex + GLiNER + Gemma confirmation (current)", "runs": RUNS, "modes": ["plain"]},
}


def build_summary(runs: list[dict], modes: list[str]) -> dict[str, object]:
    summary: dict[str, object] = {
        "runs": len(runs),
        "total_seconds": describe([r["total_seconds"] for r in runs]),
        "gemma_calls": describe([r["gemma_calls"] for r in runs]),
        "json_parse_failures": describe([r["json_parse_failures"] for r in runs]),
    }
    for mode in modes:
        summary[mode] = {
            ent: {m: describe([r[mode][ent][m] for r in runs]) for m in METRIC_KEYS}
            for ent in ENTITY_KEYS
        }
        freq: Counter[tuple] = Counter()
        for r in runs:
            for e in r["errors"].get(mode, []):
                freq[(e["kind"], e["doc"], e["entity_type"], e["text"], e["page"], e["block_index"])] += 1
        summary[f"{mode}_errors"] = [
            {"kind": k, "doc": d, "entity_type": t, "text": x, "page": p, "block_index": b,
             "runs_seen": f"{n}/{len(runs)}"}
            for (k, d, t, x, p, b), n in sorted(freq.items(), key=lambda kv: (kv[0][0], -kv[1], kv[0][1:]))
        ]
    return summary


def main() -> None:
    docs = []
    for pdf, gt_path in CORPUS_PAIRS:
        blocks = extract_blocks(pdf)
        docs.append((pdf.name, blocks, {(b.page, b.block_index): b.text for b in blocks},
                     _load_ground_truth(gt_path)))

    load_model()
    generate("Reply with OK.")  # warm-up: loads Gemma into memory

    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True,
                            text=True, check=False).stdout.strip()
    dirty = bool(subprocess.run(["git", "status", "--porcelain", "src"], capture_output=True,
                                text=True, check=False).stdout.strip())
    gt_counts = Counter(g.entity_type for *_, gt in docs for g in gt)
    report: dict[str, object] = {
        "generated_at": datetime.now(tz=UTC).isoformat(timespec="seconds"),
        "git_commit": commit + (" (+ uncommitted changes in src/)" if dirty else ""),
        "model": OLLAMA_MODEL,
        "gemma_options": OPTIONS,
        "corpus": {
            "documents": [name for name, *_ in docs],
            "entities": {"total": sum(gt_counts.values()), **dict(gt_counts)},
        },
        "definitions": {
            "match": "same page + block + entity type, at least 1 character overlap "
                     "(score_detections in tests/test_pipeline_f1.py)",
            "accuracy": "TP / (TP + FP + FN); NER has no true negatives",
            "strict": "Gemma's own character offsets, kept only if they point at the exact text",
            "repaired": "Gemma's text re-located in the block, offsets ignored",
            "runs_seen": "number of runs in which this error appeared",
        },
        "configs": {},
    }

    for key, cfg in CONFIGS.items():
        per_run = []
        for r in range(cfg["runs"]):
            STATS.update(calls=0, errors=0)
            res: dict[str, list[F1Result]] = {m: [] for m in cfg["modes"]}
            errs: dict[str, list[dict[str, object]]] = {m: [] for m in cfg["modes"]}
            seconds: dict[str, float] = {}
            parse_failures, n_dets = 0, 0
            for name, blocks, by_key, gt in docs:
                t0 = time.perf_counter()
                if key == "A":
                    dets, pf = run_a(blocks)
                    parse_failures += pf
                elif key == "B":
                    dets = run_b(blocks)
                else:
                    dets = run_c(blocks)
                seconds[name] = round(time.perf_counter() - t0, 2)
                n_dets += len(dets)
                scored = (
                    {"strict": strict_filter(dets, by_key), "repaired": repair(dets, by_key)}
                    if key == "A" else {"plain": dets}
                )
                for mode, mode_dets in scored.items():
                    result, errors = score_with_errors(gt, mode_dets, name)
                    res[mode].append(result)
                    if mode != "strict":  # strict misses almost everything; not informative
                        errs[mode].extend(errors)
            run_out: dict[str, object] = {
                "run": r + 1,
                "seconds_per_doc": seconds,
                "total_seconds": round(sum(seconds.values()), 2),
                "raw_detections": n_dets,
                "gemma_calls": STATS["calls"],
                "gemma_errors": STATS["errors"],
                "json_parse_failures": parse_failures,
                **{mode: summarize(results) for mode, results in res.items()},
                "errors": errs,
            }
            per_run.append(run_out)
            main_mode = cfg["modes"][-1]
            print(f"{key} run {r + 1}: {run_out['total_seconds']}s  "
                  f"{main_mode} F1={run_out[main_mode]['micro']['f1']}  "
                  f"gemma calls={STATS['calls']} errors={STATS['errors']} "
                  f"parse failures={parse_failures}", flush=True)
        report["configs"][key] = {  # type: ignore[index]
            "label": cfg["label"],
            "summary": build_summary(per_run, cfg["modes"]),
            "per_run": per_run,
        }

    out = HERE / "pipeline_comparison.json"
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(f"saved {out}", flush=True)


if __name__ == "__main__":
    main()
