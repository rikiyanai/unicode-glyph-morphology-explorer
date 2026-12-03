#!/usr/bin/env python3
"""Package and verify explicitly reviewed AAHub occurrences; never infer roles by character.

--write reads only declared TRAIN source blobs and writes review-sources/*.txt/png
and occurrence_review_sources.v1.json under assets/glyphs/roles/. It does not choose
labels. The labels in occurrence_reviews.v1.json are authored after multimodal review.
Default validation/viewer loading needs neither an archive nor an installed font.
"""
from __future__ import annotations

import argparse
import collections
import gzip
import hashlib
import html
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "assets/glyphs/roles"
LABELS = BASE / "occurrence_reviews.v1.json"
SOURCES = BASE / "occurrence_review_sources.v1.json"
USES = {"drawing", "lettering", "spacing", "uncertain"}
TRANSFER_LIMIT = (
    "Reference evidence only, not renderer admission. Keep the complete selected passage, "
    "native positions, neighboring source context and paper. No per-glyph frequency, "
    "ranking or permission to repeat a stroke; i/l/| cannot inherit a contour role "
    "from caption, hatching or unrelated stem occurrences."
)
UPRIGHT_COMPARISONS = (
    ("caption-basement", "LETTERING: i is in a readable caption"),
    ("city-vertical-hatching", "REGION: repeated i stays within a facade"),
    ("madonna-narrow-stems", "FOLDS: il participates beside pale channels"),
    ("round72-changing-construction", "ROUND: cap > slants > short uprights > return"),
    ("basement-right-turn", "ARCH: changing bundles, not one repeated tangent"),
    ("tree-branch-entry", "BRANCH: | participates in a hooked attachment"),
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_labels() -> dict:
    doc = json.loads(LABELS.read_text())
    if doc.get("schema") != "aahub_occurrence_reviews.v1":
        raise ValueError("unsupported occurrence review schema")
    sources = {s["id"] for s in doc["sources"]}
    if len(sources) != len(doc["sources"]):
        raise ValueError("duplicate source id")
    ids = set()
    bank = json.loads((BASE / "role_lookup.v1.json").read_text())
    roles = set(bank["taxonomy"]) | set(bank["role_extensions"]) | set(doc.get("role_extensions", {}))
    for review in doc["reviews"]:
        if review["id"] in ids or review["source"] not in sources:
            raise ValueError("duplicate review or missing source")
        ids.add(review["id"])
        if review["use"] not in USES or not review["selectors"] or not review["roles"]:
            raise ValueError("review requires explicit use, roles and source selections")
        if review["confidence"] not in {"high", "medium", "low"}:
            raise ValueError("invalid confidence")
        if not set(review["roles"]) <= roles or review["organization"] not in {
                "label", "path_led", "region_led", "coupled"}:
            raise ValueError("unknown role or organization")
        for key in ("reading", "paper", "organization"):
            if not review[key]:
                raise ValueError(f"missing {key}")
    return doc


def resolve(rows: list[str], selector: dict) -> tuple[int, int, int]:
    row = selector["row"]
    if not 1 <= row <= len(rows) or not selector["text"]:
        raise ValueError(f"invalid source selection {selector}")
    matches, start = [], 0
    while (at := rows[row - 1].find(selector["text"], start)) >= 0:
        matches.append(at)
        start = at + 1
    if "nth" not in selector and len(matches) != 1:
        raise ValueError(f"selection is not unique ({len(matches)} matches): {selector}")
    nth = selector.get("nth", 0)
    if nth < 0 or nth >= len(matches):
        raise ValueError(f"missing source selection {selector}")
    return row, matches[nth], matches[nth] + len(selector["text"])


def load() -> tuple[dict, dict]:
    doc = read_labels()
    manifest = json.loads(SOURCES.read_text())
    if manifest["labels_sha256"] != sha(LABELS.read_bytes()):
        raise ValueError("review sources/addresses stale; run occurrence_review.py --write")
    if manifest["producer_sha256"] != sha(Path(__file__).read_bytes()):
        raise ValueError("source packaging recipe changed; regenerate review sources")
    for source in manifest["sources"].values():
        for kind in ("text", "image"):
            if sha((BASE / source[kind + "_path"]).read_bytes()) != source[kind + "_sha256"]:
                raise ValueError("packaged review source changed")
    for region in manifest["regions"].values():
        if sha((BASE / region["image_path"]).read_bytes()) != region["image_sha256"]:
            raise ValueError("packaged region crop changed")
    comparison = manifest["upright_comparison"]
    if sha((BASE / comparison["image_path"]).read_bytes()) != comparison["image_sha256"]:
        raise ValueError("packaged upright comparison changed")
    return doc, manifest


def addressed_reviews(doc: dict, manifest: dict) -> list[dict]:
    result = []
    used = {}
    for review in doc["reviews"]:
        source = manifest["sources"][review["source"]]
        rows = (BASE / source["text_path"]).read_text().rstrip("\n").split("\n")
        spans = []
        for selector in review["selectors"]:
            row, start, end = resolve(rows, selector)
            for cp in range(start, end):
                key = (review["source"], row, cp)
                use = "spacing" if rows[row - 1][cp].isspace() else review["use"]
                if key in used and used[key] != use:
                    raise ValueError(f"conflicting occurrence use at {key}")
                used[key] = use
            spans.append({"row": row, "start_cp": start, "end_cp": end,
                          "text": rows[row - 1][start:end],
                          "pen_x": source["row_pens"][row - 1][start],
                          "pen_end_x": source["row_pens"][row - 1][end]})
        result.append(dict(review, spans=spans))
    return result


def lookup(doc: dict, manifest: dict, source_id: str, row: int, cp: int) -> dict:
    """Exact 1-based row/0-based codepoint lookup; no glyph-wide fallback."""
    source = manifest["sources"][source_id]
    rows = (BASE / source["text_path"]).read_text().rstrip("\n").split("\n")
    if not 1 <= row <= len(rows) or not 0 <= cp < len(rows[row - 1]):
        raise ValueError("source address outside text")
    matches = [r for r in addressed_reviews(doc, manifest) if r["source"] == source_id
               and any(s["row"] == row and s["start_cp"] <= cp < s["end_cp"] for s in r["spans"])]
    ch = rows[row - 1][cp]
    role_matches = [r for r in matches if not ch.isspace() or r["use"] == "spacing"]
    return {"glyph": ch, "use": "unreviewed" if not matches else "spacing" if ch.isspace() else matches[0]["use"],
            "reviews": [r["id"] for r in matches],
            "role_scope": "selected passage, not individual ink strokes",
            "passage_roles": sorted({role for r in role_matches for role in r["roles"]})}


def coverage(doc: dict, manifest: dict) -> dict:
    addresses = {}
    for review in addressed_reviews(doc, manifest):
        for span in review["spans"]:
            for cp, ch in enumerate(span["text"], span["start_cp"]):
                addresses[(review["source"], span["row"], cp)] = "spacing" if ch.isspace() else review["use"]
    total = sum(len(row) for source in manifest["sources"].values()
                for row in (BASE / source["text_path"]).read_text().rstrip("\n").split("\n"))
    return {"source_drawings": len(manifest["sources"]), "reviewed_passages": len(doc["reviews"]),
            "source_codepoint_addresses": total, "reviewed_codepoint_addresses": len(addresses),
            "unreviewed_codepoint_addresses": total - len(addresses),
            "reviewed_use_counts": dict(collections.Counter(addresses.values())),
            "unit": "unique source + one-based row + zero-based codepoint address; spaces included",
            "limits": "Selected-reference coverage only, not coverage of either complete corpus."}


def construction_evidence(doc: dict, manifest: dict, *, role: str,
                          organization: str, glyph: str | None = None) -> dict:
    """Export whole contextual witnesses, never a pooled character vocabulary/prior.

    Discovery by glyph remains available in the viewer. It cannot narrow this
    transfer route: a literal character match is not a construction requirement.
    Results are source ordered, with no frequency-derived score or weight.
    """
    if glyph is not None:
        raise ValueError("glyph filtering is discovery only, not construction evidence")
    records = addressed_reviews(doc, manifest)
    if role not in {r for record in records for r in record["roles"]}:
        raise ValueError("unknown reviewed passage role")
    if organization not in {"path_led", "region_led", "coupled"}:
        raise ValueError("construction evidence requires path_led, region_led or coupled")
    passages = []
    for record in records:
        if record["use"] != "drawing" or role not in record["roles"] or record["organization"] != organization:
            continue
        source = manifest["sources"][record["source"]]
        passages.append(dict(record, source_binding=source,
                             native_crop=manifest["regions"][record["id"]]))
    return {"schema": "aahub_contextual_evidence.v1", "requested_passage_role": role,
            "organization": organization, "transfer_limit": TRANSFER_LIMIT,
            "ordering": "source review order, not occurrence frequency or aesthetic rank",
            "passages": passages}


class ReviewCorpus:
    def __init__(self, doc: dict):
        self.cps = sorted({ord(ch) for r in doc["reviews"] for s in r["selectors"] for ch in s["text"]})
        self.idx_of = {cp: i for i, cp in enumerate(self.cps)}

    def i(self, cp: int) -> int | None:
        return self.idx_of.get(cp)


def viewer_families(c, doc: dict, manifest: dict, glyph: str | None = None) -> list[dict]:
    families = []
    for review in addressed_reviews(doc, manifest):
        if glyph and not any(glyph in span["text"] for span in review["spans"]):
            continue
        source = manifest["sources"][review["source"]]
        region = manifest["regions"][review["id"]]
        rows = (BASE / source["text_path"]).read_text().rstrip("\n").split("\n")
        a = max(1, min(s["row"] for s in review["spans"]) - 1)
        b = min(len(rows), max(s["row"] for s in review["spans"]) + 1)
        forms = [s["text"] for s in review["spans"]]
        record = {"id": review["id"], "title": source["title"] + " / " + review["id"],
                  "pattern_family": "occurrence-reviewed native construction", "focus_forms": forms,
                  "transfer_limit": TRANSFER_LIMIT,
                  "occurrence_review": review,
                  "native_reference": {"kind": "saitamaar-comparison", "width": region["width"], "height": region["height"]},
                  "provenance": {"source_id": review["source"], "source_url": source["url"],
                    "text_path": str((BASE / source["text_path"]).relative_to(ROOT)),
                    "image_path": str((BASE / region["image_path"]).relative_to(ROOT)),
                    "source_image_sha256": region["image_sha256"], "source_text_sha256_file": source["text_sha256"],
                    "native_image_status": source["image_kind"], "review_state": "multimodal occurrence reading, not operator acceptance",
                    "context_limit": "Only selected source addresses are classified; other occurrences remain unreviewed.",
                    "annotation_status": f"{source['corpus']} TRAIN at {source['archive_commit']}; archive index {source['aahub_index']}"},
                  "interpretation": {"observed_visual": review["reading"], "drawn_analogy": review["paper"],
                    "mathematical_family": "Depictive reading, not a detector predicate or a universal glyph meaning.",
                    "historical_implementation_limit": "No current renderer, scale-transition or motion acceptance."},
                  "passages": [{"id": "surrounding-source-rows", "line_start": a, "rows": rows[a - 1:b]}]}
        families.append({"mode": "reviewed", "members": [c.i(ord(ch)) for ch in dict.fromkeys("".join(forms))
                         if not ch.isspace() and c.i(ord(ch)) is not None],
                         "block": "reviewed " + review["use"], "size": max(map(len, forms)),
                         "role_hint": review["id"], "note": review["reading"], "context": record})
    return families


def write_sources(archive: Path, split_root: Path, font: Path) -> None:
    from aahub_native import Native, PITCH, PX
    from fontTools.ttLib import TTFont
    doc = read_labels()
    nat = Native(font)
    expected_font = json.loads((BASE / "role_lookup.v1.json").read_text())["font_sha256"]
    if nat.font_sha256 != expected_font:
        raise ValueError("font differs from native role-bank metrics")
    with TTFont(font) as face:
        cmap = set(face.getBestCmap())
    aa004 = json.loads((ROOT / "assets/glyphs/corpus/aahub_aa004_train.sjis_combos.v1.json").read_text())
    aa004_split_bytes = (split_root / "aahub_mlt_split.json").read_bytes()
    aa004_split = json.loads(aa004_split_bytes)
    if sha(aa004_split_bytes) != aa004["split_sha256"] or aa004_split["archive_commit"] != aa004["archive_commit"]:
        raise ValueError("AA-004 locator split differs from pinned corpus")
    locator_cache = {}
    bound = {}
    for source in doc["sources"]:
        name = "aahub_split.json" if source["corpus"] == "aa003" else "aahub_mlt_split.json"
        split_bytes = (split_root / name).read_bytes()
        split = json.loads(split_bytes)
        aggregate = json.loads((ROOT / f"assets/glyphs/corpus/aahub_{source['corpus']}_train.sjis_combos.v1.json").read_text())
        if sha(split_bytes) != aggregate["split_sha256"] or split["archive_commit"] != aggregate["archive_commit"]:
            raise ValueError("split differs from pinned corpus")
        if source["corpus"] == "aa003":
            topic = source["path"].split("/")[2]
            if topic not in aggregate["per_slug"] or topic in split["held_out_slugs"]:
                raise ValueError("source is not AA-003 TRAIN")
        elif source["page_key"] not in split["train_keys"] or source["page_key"] in split["held_out_keys"]:
            raise ValueError("source is not AA-004 TRAIN")
        blob = subprocess.run(["git", "-C", str(archive), "show", f"{split['archive_commit']}:{source['path']}"],
                              check=True, capture_output=True).stdout
        text = blob.decode("utf-8") if source["corpus"] == "aa003" else html.unescape(
            json.loads(gzip.decompress(blob))["aa"][source["aahub_index"]]["value"])
        missing = sorted({ord(ch) for ch in text if not ch.isspace() and ord(ch) not in cmap})
        if missing:
            raise ValueError(f"comparison font lacks source glyphs: {missing}")
        # resK filenames are not assumed to be equivalent to zero-based MLT ids.
        if source["corpus"] == "aa003":
            key = source["page_key"]
            if key not in aa004_split["train_keys"] or key in aa004_split["held_out_keys"]:
                raise ValueError("cross-corpus locator is not AA-004 TRAIN")
            if key not in locator_cache:
                path = f"collections/aahub-mlt/{key[:2]}/{key}.json.gz"
                raw = subprocess.run(["git", "-C", str(archive), "show", f"{aa004['archive_commit']}:{path}"],
                                     check=True, capture_output=True).stdout
                locator_cache[key] = json.loads(gzip.decompress(raw))["aa"]
            indexed = html.unescape(locator_cache[key][source["aahub_index"]]["value"])
            if indexed.rstrip("\n") != text.rstrip("\n"):
                raise ValueError("AA-003 text differs from claimed original MLT entry")
        rows = text.rstrip("\n").split("\n")
        target = BASE / "review-sources" / source["id"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.with_suffix(".txt").write_bytes(text.encode("utf-8"))
        nat.png(rows, target.with_suffix(".png"))
        pens = []
        for line in rows:
            x, out = 0.0, [0.0]
            for ch in line:
                x += nat.glyph(ch)[0]
                out.append(x)
            pens.append(out)
        bound[source["id"]] = dict(source,
            partition="train", archive_commit=split["archive_commit"], split_sha256=sha(split_bytes),
            blob_sha256=sha(blob), text_path=f"review-sources/{source['id']}.txt",
            image_path=f"review-sources/{source['id']}.png", text_sha256=sha(text.encode("utf-8")),
            image_sha256=sha(target.with_suffix(".png").read_bytes()), row_pens=pens,
            source_index_text_verified=True, missing_font_codepoints=missing,
            image_kind="new native Saitamaar comparison, not original screenshot", rows=len(rows))
    manifest = {"schema": "aahub_occurrence_review_sources.v1", "labels_sha256": sha(LABELS.read_bytes()),
                "producer_sha256": sha(Path(__file__).read_bytes()),
                "font_sha256": nat.font_sha256, "font_px": PX, "row_pitch_px": PITCH, "pad_px": 8,
                "sources": bound}
    # All selections must resolve before publishing the source binding manifest.
    from PIL import Image
    manifest["regions"] = {}
    for review in addressed_reviews(doc, manifest):
        source = bound[review["source"]]
        with Image.open(BASE / source["image_path"]) as image:
            x0 = max(0, int(min(s["pen_x"] for s in review["spans"])) - 16)
            x1 = min(image.width, int(max(s["pen_end_x"] for s in review["spans"])) + 32)
            y0 = max(0, (min(s["row"] for s in review["spans"]) - 2) * PITCH)
            y1 = min(image.height, (max(s["row"] for s in review["spans"]) + 1) * PITCH + 16)
            path = BASE / "review-sources" / (review["id"] + "-region.png")
            image.crop((x0, y0, x1, y1)).save(path, optimize=True)
        manifest["regions"][review["id"]] = {
            "image_path": str(path.relative_to(BASE)), "image_sha256": sha(path.read_bytes()),
            "source_pixel_rect": [x0, y0, x1, y1], "width": x1 - x0, "height": y1 - y0}
    manifest["upright_comparison"] = write_upright_comparison(doc, manifest, font)
    SOURCES.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")


def write_upright_comparison(doc: dict, manifest: dict, font: Path) -> dict:
    """Declared evidence sheet: unscaled source crops plus exact selected TXT.

    No stroke is deleted, substituted, stretched or presented as runtime output.
    Panel rectangles permit pixel-for-pixel verification against source crops.
    """
    from PIL import Image, ImageDraw, ImageFont
    face = ImageFont.truetype(str(font), 16)
    records = {r["id"]: r for r in addressed_reviews(doc, manifest)}
    width, panel_height = 1100, 200
    sheet = Image.new("RGB", (width, 72 + panel_height * len(UPRIGHT_COMPARISONS)), "white")
    draw = ImageDraw.Draw(sheet)
    draw.text((16, 10), "UPRIGHTS: native image + exact text + contextual role", font=face, fill="black")
    draw.text((16, 32), "Saitamaar 16px / 17px rows; crops 1:1. Reference readings, NOT runtime acceptance.", font=face, fill="black")
    panels = []
    for i, (review_id, title) in enumerate(UPRIGHT_COMPARISONS):
        record = records[review_id]
        region = manifest["regions"][review_id]
        top = 72 + i * panel_height
        draw.line((12, top, width - 12, top), fill="#cccccc")
        draw.text((16, top + 8), title, font=face, fill="black")
        with Image.open(BASE / region["image_path"]) as crop:
            if crop.width > 380 or crop.height > 156:
                raise ValueError("upright comparison panel must preserve native crop pixels")
            x, y = 16, top + 32
            sheet.paste(crop.convert("RGB"), (x, y))
            rect = [x, y, x + crop.width, y + crop.height]
        draw.text((408, top + 32), review_id + " / " + record["organization"], font=face, fill="black")
        for j, span in enumerate(record["spans"]):
            line = f"r{span['row']} cp[{span['start_cp']}:{span['end_cp']})  " + span["text"]
            if draw.textbbox((0, 0), line, font=face)[2] > width - 424:
                raise ValueError("exact comparison text would be clipped")
            draw.text((408, top + 56 + 17 * j), line, font=face, fill="black")
        panels.append({"review_id": review_id, "source_crop_rect": rect})
    path = BASE / "review-sources/upright-context-comparison.png"
    sheet.save(path, optimize=True)
    return {"image_path": str(path.relative_to(BASE)), "image_sha256": sha(path.read_bytes()),
            "panels": panels, "image_kind": "unscaled native reference crops with exact selected text; not renderer output"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--archive", type=Path, default=Path("/Users/r/Projects/ascii-art-archive"))
    ap.add_argument("--split-root", type=Path, default=Path("/Users/r/Projects/screenshot-of-ascii-art-to-txt-converter/data"))
    ap.add_argument("--font", type=Path, default=Path("/Users/r/Projects/trueff-shallot/assets/font/Saitamaar.ttf"))
    ap.add_argument("--glyph", help="show only explicitly reviewed occurrences containing this exact glyph")
    ap.add_argument("--evidence", action="store_true", help="export complete role/context-bound reference passages; not glyph priors")
    ap.add_argument("--role", help="required passage role for --evidence")
    ap.add_argument("--organization", choices=["path_led", "region_led", "coupled"], help="required organization for --evidence")
    ap.add_argument("--comparison", action="store_true", help="print the packaged upright native-image/text comparison path")
    args = ap.parse_args()
    if args.glyph and len(args.glyph) != 1:
        ap.error("--glyph requires one exact character")
    if args.evidence and (args.glyph or not args.role or not args.organization):
        ap.error("--evidence requires --role and --organization, and forbids --glyph (discovery only)")
    if not args.evidence and (args.role or args.organization):
        ap.error("--role and --organization require --evidence")
    if args.comparison and (args.evidence or args.glyph):
        ap.error("--comparison cannot be combined with a filtered export")
    if args.write:
        write_sources(args.archive, args.split_root, args.font)
    doc, manifest = load()
    if args.comparison:
        print(BASE / manifest["upright_comparison"]["image_path"])
        return 0
    if args.evidence:
        try:
            result = construction_evidence(doc, manifest, role=args.role, organization=args.organization)
        except ValueError as error:
            ap.error(str(error))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    reviews = addressed_reviews(doc, manifest)
    selected = [r for r in reviews if not args.glyph or any(args.glyph in s["text"] for s in r["spans"])]
    print(json.dumps({"scope": doc["scope"], **coverage(doc, manifest), "selected_passages": len(selected),
                      "uses": dict(collections.Counter(r["use"] for r in reviews)),
                      "reviews": selected if args.glyph else []}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
