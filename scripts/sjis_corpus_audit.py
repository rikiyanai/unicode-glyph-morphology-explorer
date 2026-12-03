#!/usr/bin/env python3
"""Audit snapshot counting/classification without treating it as a glyph allowlist.

Default: inspect the packaged AA-003 summary and current counting predicates.
Optional --archive/--split: replay raw glyph counts from pinned TRAIN Git blobs;
verify the input-set hash and every retained top-glyph count. No files are written.
This does not classify occurrence meaning, fit glyphs, or run a renderer.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
from pathlib import Path

import sjis_corpus_combos as corpus

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/glyphs/corpus/aahub_aa003_train.sjis_combos.v1.json"
PROBES = "VL∠ゝ丿乂从ｿﾊハして川人弋寸心γ■乃夊㌧刋"


def audit_document(doc: dict) -> dict:
    top = {e["g"]: (rank, e["n"]) for rank, e in enumerate(doc["top_glyphs"], 1)}
    sets = {}
    for key in ("bigrams_outline", "trigrams_outline", "stacks_outline"):
        sets[key] = set("".join(e.get("g", e.get("upper", "") + e.get("lower", ""))
                                for e in doc[key]))
    sets["outline_union"] = set.union(*sets.values())
    sets["rendered_outline"] = set("".join("".join(v["lattice"]) for v in doc["viewable"]
                                             if v["category"] in ("bigram", "trigram", "stack")))
    return {
        "units": "AA-003 slug = archive topic directory; page = res*.txt record, not artist",
        "snapshot": {k: doc[k] for k in ("archive_commit", "split_sha256", "input_set_sha256",
                     "slugs", "pages", "lines", "glyph_total", "distinct_glyphs")},
        "retained_class_counts": dict(collections.Counter(e["class"] for e in doc["top_glyphs"])),
        "retained_top_glyphs": len(top),
        "last_retained_glyph": doc["top_glyphs"][-1],
        "retained_class_mismatches": [e["g"] for e in doc["top_glyphs"]
                                      if e["class"] != corpus.glyph_class(e["g"])],
        "outline_unique_glyph_counts": {k: len(v) for k, v in sets.items()},
        "glyph_probes": [{"g": ch, "codepoint": f"U+{ord(ch):04X}",
                          "class": corpus.glyph_class(ch), "passes_count_filter": corpus.is_stroke(ch),
                          "retained_rank_count": top.get(ch),
                          "present_in": [key for key, values in sets.items() if ch in values]}
                         for ch in PROBES],
        "warnings": list(corpus.CORPUS_WARNINGS),
        "limits": "No supplied renderer-bank intersection, occurrence-role ground truth, "
                  "artist identities or visual acceptance measured.",
    }


def replay_raw_counts(doc: dict, archive: Path, split_path: Path) -> dict:
    split_bytes = split_path.read_bytes()
    if hashlib.sha256(split_bytes).hexdigest() != doc["split_sha256"]:
        raise ValueError("split hash differs from snapshot")
    split = json.loads(split_bytes)
    if split["archive_commit"] != doc["archive_commit"]:
        raise ValueError("archive commit differs from snapshot")
    _, _, _, source = corpus.aa003_input(archive, split)
    glyphs = collections.Counter()
    texts = collections.Counter()
    slugs, inputs = [], []
    pages = lines = 0
    for slug, items in source:
        if slug in set(split["held_out_slugs"]) or slug not in doc["per_slug"]:
            raise ValueError("source slug outside pinned TRAIN membership")
        slugs.append(slug)
        for name, sha, text in items:
            inputs.append([name, sha])
            texts[hashlib.sha256(text.encode("utf-8")).hexdigest()] += 1
            pages += 1
            for line in text.rstrip("\n").split("\n"):
                lines += 1
                glyphs.update(line)
    input_sha = hashlib.sha256(json.dumps(inputs, ensure_ascii=False).encode()).hexdigest()
    measured = {"slugs": len(slugs), "pages": pages, "lines": lines,
                "glyph_total": sum(glyphs.values()), "distinct_glyphs": len(glyphs)}
    if set(slugs) != set(doc["per_slug"]) or any(measured[k] != doc[k] for k in measured):
        raise ValueError("raw counts or TRAIN membership differ from snapshot")
    if input_sha != doc["input_set_sha256"]:
        raise ValueError("input-set hash differs from snapshot")
    if glyphs.most_common(len(doc["top_glyphs"])) != [(e["g"], e["n"]) for e in doc["top_glyphs"]]:
        raise ValueError("retained glyph counts/ranking differ from snapshot")
    return {"verified": measured, "input_set_sha256": input_sha,
            "all_retained_glyph_counts_match": True,
            "exact_duplicate_text_groups": sum(n > 1 for n in texts.values()),
            "duplicate_occurrences_beyond_first": sum(n - 1 for n in texts.values()),
            "duplicate_definition": "identical complete decoded TXT bytes; no normalization",
            "probe_raw_counts": {ch: glyphs[ch] for ch in PROBES},
            "limits": "Raw glyph-count replay only; sequence/stack counts not replayed here. "
                      "No meaning labels, artist weighting or near-duplicate detection."}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", type=Path, default=DATA)
    ap.add_argument("--archive", type=Path)
    ap.add_argument("--split", type=Path)
    args = ap.parse_args()
    if bool(args.archive) != bool(args.split):
        ap.error("--archive and --split are required together")
    data = args.data.read_bytes()
    doc = json.loads(data)
    if doc.get("corpus", "AA-003") != "AA-003":
        ap.error("this audit's membership/replay route is AA-003 only")
    result = audit_document(doc)
    result["snapshot_sha256"] = hashlib.sha256(data).hexdigest()
    if args.archive:
        result["raw_replay"] = replay_raw_counts(doc, args.archive, args.split)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
