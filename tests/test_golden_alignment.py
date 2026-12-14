"""Golden dataset must stay aligned with the extractor's text.

Every annotation in tests/evaluation/corpus/*_pii.json stores a page,
block_index and character offsets. If the extractor changes how it builds
block text, those offsets silently drift and the F1 eval becomes wrong.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Final

import pytest

from incognito.pipeline.extractor import extract_blocks

CORPUS_DIR: Final[Path] = Path(__file__).parent / "evaluation" / "corpus"
GOLDEN_FILES: Final[list[Path]] = sorted(CORPUS_DIR.glob("*_pii.json"))


def test_golden_corpus_is_present() -> None:
    assert GOLDEN_FILES, f"No *_pii.json annotations found in {CORPUS_DIR}"


@pytest.mark.parametrize("gt_path", GOLDEN_FILES, ids=lambda p: p.stem)
def test_golden_annotations_match_extracted_text(gt_path: Path) -> None:
    pdf_path = gt_path.with_name(gt_path.name.removesuffix("_pii.json") + ".pdf")
    blocks = {(b.page, b.block_index): b.text for b in extract_blocks(pdf_path)}
    annotations: list[dict[str, object]] = json.loads(gt_path.read_text())

    mismatches = []
    for ann in annotations:
        key = (int(str(ann["page"])), int(str(ann["block_index"])))
        start, end = int(str(ann["start"])), int(str(ann["end"]))
        actual = blocks.get(key, "")[start:end]
        if actual != ann["text"]:
            mismatches.append(f"p{key[0]} b{key[1]} [{start}:{end}] {ann['text']!r} != {actual!r}")

    assert not mismatches, f"{len(mismatches)} misaligned annotation(s):\n" + "\n".join(mismatches)
