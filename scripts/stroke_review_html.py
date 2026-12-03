#!/usr/bin/env python3
"""Build the requested local stroke-level reference review, not a classifier.

Writes only assets/glyphs/roles/stroke-review/{review.json,glyphs.json,sources/*,
media/*}. The HTML/JS owners are hand edited. Preserved PNGs are used for
annotations only after exact raster registration; otherwise label a new render.
"""
from __future__ import annotations

import argparse
import collections
import gzip
import hashlib
import html
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

import occurrence_review as occurrences
from aahub_native import Native

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "assets/glyphs/roles"
OUT = BASE / "stroke-review"
ARCHIVE = ROOT.parent / "ascii-art-archive"
SHALLOT = ROOT.parent / "trueff-shallot"
ADDITIONAL_READINGS = {
    "an-t116-rock-sticking-out": ("The upper /￣}\\ changes into the split lower return. The } and ノ describe a face division; surrounding ground tone stops outside the rock.", "Do not replace the face turn with parallel verticals or spread ground dots into the open rock interior."),
    "an-t16-bad-root": ("Negative example: the trunk's horizontal foot and the lower floating slants do not form a convincing root attachment. The repeated punctuation also crowds the trunk.", "Reject the disconnected root relationship; retaining legal | or a dense ;: field does not repair it."),
    "sk-church99-pew-right": ("Post, sloping seat edge and low rail cooperate across successive rows. Receding repetitions change position; their blank panels remain open.", "Do not mine the many i/! /| posts as independent contour votes or flatten recession to a repeated vertical wall."),
    "sk-church101-column-spring-junction": ("The wall diagonal arrives at the column, whose capital spreads before the narrower shaft continues. Wall tone and column tone have different bounded regions.", "Keep the arrival, capital and shaft distinct; nearest-stroke contact alone is not this architectural relationship."),
    "sk-cup176-rim-ellipse": ("Outer rim, inner returning ellipse, steam interruption and descending vessel sides share neighboring rows. The open liquid region lies inside the inner rim.", "Do not join steam to the rim, or turn its legitimate i/l side strokes into an all-purpose rounded flank rule."),
    "an-r28-rock-dots": ("Several neighboring rock faces alternate open paper and bounded punctuation. Braces/returns divide those faces and the common base turns into ground tone.", "Do not pool the dots into an unbounded brightness field or erase the face separations."),
    "fc-ear-flat-7r": ("Outer helix, nested inner arc and two lower pockets use different strokes and paper channels. Long uprights alone cannot describe these nested turns.", "Preserve the channels between the outer and inner arcs and the two separate lower pockets."),
    "fc-eye-pair-2r-asym": ("Two unequal eye constructions use different caps and lower returns. Dense kanji ink belongs to the near iris, while the farther eye has a small bounded pupil.", "Do not reject drawing kana/kanji, equalize the eye widths, or reinterpret every dark character as generic tone."),
    "fc-mouth-open-paper-4r": ("Four rows imply an open mouth through opposed corners and a lower return. The upper-left boundary is deliberately incomplete.", "Preserve the interior and the supported interruption; neither literal pixel closure nor filling missing cells is the objective."),
    "an-t97-cloud-blank-interior": ("Sky punctuation stops against the lobed cloud boundary; the cloud is predominantly open paper. This differs from a cloud whose own surface carries a dot band.", "Do not transfer the sky's dots into the cloud or turn an empty-interior example into a ban on form-following cloud tone."),
    "sk-church99-wall-brick-band": ("The staggered ＿i / punctuation units alternate phase between neighboring rows and stay inside a wall band. i is part of that periodic construction, not a free contour stem.", "Preserve wall boundaries and alternating phase. Counting each i as an independent stylistic preference destroys this grouping."),
    "sr-p10-deep-crowns": ("The receding vault bands reduce to short chevron-capped crowns and flanking ticks. Their narrowing widths and surrounding paper establish recession.", "Do not preserve every near-band glyph at distance or replace the series with one fixed cap stamp."),
}

# These are explicit visual relationships, not automatically inferred joins.
# Anchors address the original source row and exact glyph occurrence.
RELATIONS = {
    "round72-changing-construction": [
        (2, "／", 0, 3, "/", 0, "continuation", "The upper-left shoulder continues into the steeper flank."),
        (3, "/", 0, 4, "|", 0, "continuation", "The diagonal changes to a short upright side."),
        (4, "|", 0, 5, "|", 0, "continuation", "Two source upright rows are local to this side, not a height-filling recipe."),
        (5, "|", 0, 7, "＼", 0, "interrupted", "The missing intervening left-side mark is a supported perceptual continuation, not literal ink contact."),
        (7, "＼", 0, 8, "‐", 0, "continuation", "The lower diagonal leads into the low return."),
    ],
    "smoke-small-construction": [
        (1, "/", 0, 2, "（", 0, "continuation", "Upper-left cap/shoulder to the left flank."),
        (1, ")", 0, 2, "）", 0, "continuation", "Upper-right turn to the opposing flank."),
        (2, "（", 0, 3, "ゝ", 0, "continuation", "The left flank turns into the lower return."),
        (2, "）", 0, 3, "ノ", 0, "continuation", "The opposing flank returns below the protected interior."),
    ],
    "smoke-hooked-cap": [
        (4, "⌒", 0, 4, "て", 0, "continuation", "The high bar of て participates in the cap continuation."),
        (4, "て", 0, 4, "_", 0, "return", "The hook drops into the low tucked continuation. One connected glyph has distinct contributing spans."),
    ],
    "basement-right-turn": [
        (11, "寸", 0, 12, "寸", 0, "continuation", "The arch ribbon changes position and thickness while steepening."),
        (12, "ﾊ", 0, 13, "∨", 0, "continuation", "The changing outer construction articulates the turn; it is not the same tangent word repeated."),
    ],
    "tree-branch-entry": [
        (5, "メ", 0, 6, "|", 0, "attachment", "Trunk-side stem and crossing branch entry cooperate across rows."),
        (5, "ｿ", 0, 6, "ｿ", 0, "continuation", "The hooked branch continuation enters the crown, not an independent leaf stamp."),
    ],
    "tree-root-contact": [
        (10, "|", 0, 11, "从", 0, "attachment", "The trunk's descending stem opens into the root spread."),
    ],
    "city-heavy-frame": [
        (19, "┃", 0, 20, "┃", 0, "continuation", "A legitimate deliberate heavy rectangular support."),
        (19, "┃", 1, 20, "┃", 1, "continuation", "The opposing frame side continues while the panel remains open."),
    ],
}
ROUND72_RELATIONS = [
    (1,"-",0,1,"―",0,"continuation","The three high horizontal glyphs cooperate as the broad crown."),
    (1,"―",0,1,"-",1,"continuation","The crown continues in the shorter right cap member."),
    (1,"-",0,2,"／",0,"interrupted","The cap implies the left shoulder across deliberately open paper."),
    *RELATIONS["round72-changing-construction"],
    (8,"‐",0,8,"-",0,"continuation","Four low horizontal members make the broad lower return."),
    (8,"-",0,8,"-",1,"continuation","The lower horizontal word continues without changing its role to tone."),
    (8,"-",1,8,"‐",1,"continuation","The return tapers in its final low member."),
    (2,",",0,2,"⌒",0,"continuation","Small-lobe rising accent and crown occupy different ink heights."),
    (2,"⌒",0,2,"ヽ",0,"continuation","The small crown descends into its right shoulder."),
    (2,"ヽ",0,2,".",0,"continuation","The low dot participates at the small lobe's right transition."),
    (2,",",0,3,"ヽ",0,"continuation","The small lobe returns on the left, inside the large form's silhouette."),
    (3,"ヽ",0,3,".",0,"continuation","Small-lobe left return uses a low punctuation articulation."),
    (3,".",0,3,"_",0,"interrupted","The small-lobe lower return is suggested across a short paper interval."),
    (3,"_",0,3,",",0,"continuation","Low return and low accent cooperate before the shared glyph."),
    (3,",",0,3,"ハ",0,"return","The left stroke of ハ participates in the small-lobe return."),
    (3,"ハ",0,4,"l",0,"continuation","The other stroke of ハ leads into the large round's right flank."),
    (4,"l",0,5,"|",1,"continuation","The source changes l to | on its short right upright passage."),
    (5,"|",1,6,"/",0,"continuation","The right side turns away from vertical into the lower diagonal."),
    (6,"/",0,7,"／",0,"continuation","The shallow-to-steeper lower turn uses different native slash widths."),
    (7,"／",0,8,"´",0,"continuation","The rising return reaches the raised accent, rather than another vertical."),
    (8,"´",0,8,"‐",1,"interrupted","The accent and broad low return imply the lower-right turn across paper."),
]
ROUND72_ROLES = {
    1: [(8,"large crown, left member"),(9,"large crown, middle member"),(10,"large crown, right member")],
    2: [(4,"large left shoulder"),(10,"small-lobe rising accent"),(12,"small-lobe crown"),(13,"small-lobe right shoulder"),(14,"small-lobe low transition")],
    3: [(3,"large left steep flank"),(11,"small-lobe left return"),(12,"small-lobe low articulation"),(14,"small-lobe bottom return"),(15,"small-lobe return articulation"),(16,"SHARED: left ink returns the small lobe; right ink continues the large round")],
    4: [(4,"large left short upright flank"),(19,"large right short upright flank")],
    5: [(4,"large left short upright flank"),(19,"large right short upright flank")],
    6: [(14,"large lower-right diagonal turn")],
    7: [(4,"large lower-left turn"),(12,"large lower-right turn")],
    8: [(8,"large bottom return, left member"),(9,"large bottom return"),(10,"large bottom return"),(11,"large bottom return, right member"),(14,"large lower-right raised return accent")],
}
GROUP_READINGS = {
    "caption-basement": "Linguistic caption, not contour material. No stroke-to-shape join is being asserted.",
    "basement-left-turn": "Parallel strokes and bundled ends turn together as an arch ribbon; preserve its thickness and inner opening.",
    "basement-right-turn": "くﾆ心、 → 寸ム → 寸ﾊ → ∨i, → Ⅵｉ changes the whole band construction as it steepens.",
    "madonna-nose": "The two bridge-colon members lead into the hooked し nose base, while the cheeks remain pale.",
    "madonna-veil-kawa": "The three disconnected native strokes of 川 cooperate as a veil/fold bundle; they are not three separately selected default verticals.",
    "madonna-hood-slope": "The selected ﾊ and ﾍ are separated samples on the hood boundary. No straight connector across the intervening rows is asserted.",
    "madonna-hair-part": "The two arms of 人 divide the hair sweeps around the forehead opening.",
    "madonna-cowl-meeting": "The left ﾉ:. return, middle ヽ / イ and right .:人 articulate different parts of one cowl meeting; the pale channels separate them.",
    "madonna-veil-form-tone": "Dot/colon strips and intervening paper describe drapery turns; they are not independent brightness votes.",
    "madonna-narrow-stems": "i contains a detached dot and a stem; l has a continuous narrow stem. Their neighboring folds and channels determine this use.",
    "smoke-small-construction": "The cap, opposing flanks and low return cooperate around one protected paper region.",
    "smoke-hooked-cap": "Purple marks distinguish the high bar and descending hooked span of the intact て. Neither span can be placed as an independent glyph.",
    "city-vertical-hatching": "Sixteen selected i occurrences are members of one bounded facade hatch. Their separation is intentional; blue grouping does not mean connected contour ink.",
    "city-horizontal-bands": "Each 三 bundles horizontal strokes. The repeated bundles establish a horizontal facade field, not a sequence of text labels.",
    "city-heavy-frame": "The two paired heavy sides continue across rows while the broad intervening panels remain open.",
    "city-arc-marks": "Short separated vertical groups trace an effect envelope around the skyline. This is not evidence of a physical connection or a timed trajectory.",
    "smoke-colon-field": "Both dots of each colon participate in a bounded smoke field; neighboring open pockets are not holes to refill.",
    "smoke-thinning-passage": "The low dot run forms a thinning passage into the neighboring mass; literal dot-to-dot contact is not intended.",
    "smoke-pointed-notch": "The two spans of ＜ meet at an inward boundary notch, not an isolated mathematical character.",
    "tree-crown-envelope": "Separated punctuation, kana strokes and sky gaps jointly carry the crown envelope. There is no additional enclosing contour to recover.",
    "tree-branch-entry": "The crossing メ and hooked ｿ enter the crown from the trunk-side stem, preserving the adjacent branch-entry gap.",
    "tree-trunk-punctuation": "The selected semicolon/colon groups are bounded by the trunk stems. The still does not resolve bark versus illumination ownership.",
    "tree-isolated-marks": "Each isolated ﾞ keeps surrounding sky. They are separate accents, not one connected path or a proved falling-leaf trajectory.",
    "tree-root-contact": "从 opens the narrow trunk into a spread; ゝ,, continues the ground-contact passage without making all nearby ground marks the same shape.",
    "tree-ground-patches": "Quote/apostrophe groups form separated ground patches. The large paper intervals between patches carry the rhythm.",
    "ruin-caption": "Readable title lettering above the drawing. No glyph-wide drawing permission follows.",
    "basement-pillar-field": "The two | sides bound the colon field; the pillar interrupts the rear arch. Colon dots are region members, not substitutes for either side.",
    "smoke-enclosed-paper": "These three fullwidth spaces are explicitly selected as the small puff's interior, constrained jointly by its cap and return.",
    "ruin-right-wall-bands": "The ﾞi, groups belong to the oblique wall passage. Their grouped direction differs from an upright silhouette rule.",
    "ruin-left-thinning-field": "Semicolon/colon patches thin into paper. These regional selections do not establish a mathematically detected light boundary.",
    "ruin-diagonal-paper": "Selected blank intervals lie within the room's broad pale diagonal passage, not a freestanding white object.",
    "round72-changing-construction": "All 26 ink-bearing source occurrences are read individually below; authored relationships cover both the large round and the tucked small lobe.",
    "round72-shared-ha": "The intact ハ has two disconnected strokes serving different neighboring continuations. Sharing ink identity does not prove physical attachment.",
}
PEN_RELATIONS = {
    "an-t116-rock-sticking-out": [(17,350,18,338,"continuation","The } face division meets the returning ノ below."),(17,318,18,309,"continuation","Upper shoulder and lower left side belong to the same exposed rock." )],
    "an-t16-bad-root": [(21,329,23,307,"interrupted","REJECTED attachment: the lower slants float apart from the trunk foot; this line exposes the gap, not a desired join.")],
    "sk-church99-pew-right": [(46,438,47,438,"continuation","The post continues while the seat/rail turns beside it."),(46,419,47,422,"continuation","The neighboring stepped/sloping members articulate the receding pew side.")],
    "sk-church101-column-spring-junction": [(16,49,17,48,"continuation","Column side enters the flaring capital."),(17,48,18,49,"continuation","The capital's left edge continues into the narrower shaft."),(16,33,16,49,"attachment","The wall diagonal arrives at the column-side junction.")],
    "sk-cup176-rim-ellipse": [(7,286,8,286,"continuation","The vessel's left side legitimately changes i to l below the rim."),(7,388,8,388,"continuation","The opposite side remains distinct from the inner liquid return.")],
    "an-r28-rock-dots": [(25,28,25,53,"interrupted","Opposing face boundaries protect the intervening open face; this is separation, NOT a drawn cross-face line.")],
    "fc-eye-pair-2r-asym": [(1,11,2,11,"continuation","Near-eye cap and lower iris construction cooperate across two rows."),(1,78,2,76,"continuation","The narrower far-eye cap aligns with its own lower return, not the near eye.")],
    "an-t97-cloud-blank-interior": [(5,348,6,336,"continuation","Left crown shoulder continues into the lobe side."),(6,336,7,331,"continuation","The lobe turns into the inward left transition."),(8,320,9,309,"continuation","A separate lower lobe changes shoulder and side without admitting sky tone inside.")],
    "sr-p10-deep-crowns": [(10,208,11,206,"interrupted","REPETITION/RECESSION, not a physical join: successive short crowns shift with the vault's depth.")],
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def decoded(s: str) -> str:
    return re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), s)


def full_source(src: str) -> tuple[list[str], str]:
    kind, value = src.split(":", 1)
    if kind == "txt":
        path = Path(value)
        if not path.is_absolute():
            path = (ARCHIVE if value.startswith("collections/") else ROOT) / path
        return path.read_text().rstrip("\n").split("\n"), str(path)
    path, index = value.rsplit("#", 1)
    path = ROOT / f"assets/glyphs/contextual/component-libraries-20261026/{path}.original.json.gz" if kind == "lib" else ARCHIVE / path
    doc = json.loads(gzip.decompress(path.read_bytes()))
    return html.unescape(doc["aa"][int(index)]["value"]).rstrip("\n").split("\n"), f"{path}#{index}"


def raster(nat: Native, rows: list[str], pitch: int) -> Image.Image:
    width = int(max(map(nat.row_width, rows), default=0)) + 16
    ink = np.zeros((len(rows) * pitch + 16, width), dtype=bool)
    for r, row in enumerate(nat.layout(rows)):
        for ch, pen in row:
            _, xo, yo, mask = nat.glyph(ch)
            if not mask.size:
                continue
            x, y = round(pen) + 8 + xo, r * pitch + 8 + yo
            # Preserve natural ink, including overhangs, clipped to the source canvas.
            a, b = max(0, -x), max(0, -y)
            w, h = min(mask.shape[1], width - x), min(mask.shape[0], ink.shape[0] - y)
            if w > a and h > b:
                ink[y+b:y+h, x+a:x+w] |= mask[b:h, a:w]
    return Image.fromarray(np.where(ink, 0, 255).astype(np.uint8))


def original_candidates(rows: list[str], locator: str, source: dict) -> list[Path]:
    paths = []
    raw_path = Path(locator.split("#")[0])
    if raw_path.suffix == ".txt":
        paths.append(raw_path.with_suffix(".png"))
    url = source.get("url", source.get("aahub_url", ""))
    index = source.get("aahub_index")
    if index is None and "#" in locator:
        index = int(locator.rsplit("#", 1)[1])
    if index is not None:
        if "2f0353dc" in url:
            paths.append(SHALLOT / f"evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-{index}.png")
        if "9636c240" in url:
            paths.append(SHALLOT / f"evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-{index:03}.png")
        key = url.rstrip("/").split("/")[-1]
        paths.append(SHALLOT / f".cache/qual/aahub/{key[:8]}-{index}.png")
    return [p for p in paths if p.is_file()]


def components(mask: np.ndarray) -> list[list[int]]:
    points = set(zip(*np.nonzero(mask)))
    result = []
    while points:
        first = min(points)
        points.remove(first)
        stack, part = [first], [first]
        while stack:
            y, x = stack.pop()
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    q = (y + dy, x + dx)
                    if q in points:
                        points.remove(q); stack.append(q); part.append(q)
        ys, xs = zip(*part)
        result.append([int(min(xs)), int(min(ys)), int(max(xs)+1), int(max(ys)+1)])
    return result


def build(font: Path) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "sources").mkdir(exist_ok=True)
    doc, manifest = occurrences.load()
    bank = json.loads((BASE / "role_lookup.v1.json").read_text())
    nat = Native(font)
    if nat.font_sha256 != bank["font_sha256"]:
        raise ValueError("native font mismatch")
    glyphs, sources, records = {}, {}, []

    def bind(rows, locator, source):
        text = "\n".join(rows) + "\n"
        key = digest(text.encode())[:20]
        if key in sources:
            return key
        comparison = raster(nat, rows, 17)
        selected, pitch, original = comparison, 17, None
        for candidate in original_candidates(rows, locator, source):
            with Image.open(candidate) as image:
                for p in (18, 17):
                    native = comparison if p == 17 else raster(nat, rows, p)
                    if native.size == image.size and np.array_equal(np.array(native) < 128, np.array(image.convert("L")) < 128):
                        selected, pitch, original = image.copy(), p, candidate
                        break
                if original:
                    break
        image_path = OUT / f"sources/{key}.png"
        if original:
            image_path.write_bytes(original.read_bytes())
        else:
            selected.save(image_path, optimize=True)
        (OUT / f"sources/{key}.txt").write_text(text)
        layout = []
        for r, row in enumerate(nat.layout(rows), 1):
            line = []
            for cp, (ch, pen) in enumerate(row):
                adv, xo, yo, mask = nat.glyph(ch)
                if ch not in glyphs:
                    glyphs[ch] = {"advance": adv, "offset": [xo, yo], "components": components(mask),
                                  "points": [[int(x), int(y)] for y, x in zip(*np.nonzero(mask))]}
                line.append({"ch": ch, "cp": cp, "row": r, "x": pen})
            layout.append(line)
        sources[key] = {"id": key, "locator": locator, "text_sha256": digest(text.encode()),
                        "image": f"stroke-review/sources/{key}.png", "text": f"stroke-review/sources/{key}.txt",
                        "image_sha256": digest(image_path.read_bytes()), "width": selected.width, "height": selected.height,
                        "pitch": pitch, "pad": 8, "rows": rows, "layout": layout,
                        "image_kind": "PRESERVED SOURCE PNG; pixel-exact registration" if original else "NEW NATIVE COMPARISON; original PNG unavailable/unregistered",
                        "original_png": str(original) if original else None, "url": source.get("url", source.get("aahub_url", "")),
                        "citation_label": source.get("label", source.get("title", "")),
                        "aahub_index": source.get("aahub_index", int(locator.rsplit("#", 1)[1]) if "#" in locator else None)}
        return key

    for record in occurrences.addressed_reviews(doc, manifest):
        source = manifest["sources"][record["source"]]
        rows = (BASE / source["text_path"]).read_text().rstrip("\n").split("\n")
        locator = str(ARCHIVE / source["path"]) + (f"#{source['aahub_index']}" if source["corpus"] == "aa004" else "")
        key = bind(rows, locator, source)
        selected = [[s["row"], s["start_cp"], s["end_cp"]] for s in record["spans"]]
        if record["source"] == "round72":
            sources[key]["glyph_readings"] = {f"{row}:{cp}": reading for row, values in ROUND72_ROLES.items() for cp, reading in values}
            all_ink = {f"{g['row']}:{g['cp']}" for line in sources[key]["layout"] for g in line if not g["ch"].isspace()}
            if set(sources[key]["glyph_readings"]) != all_ink:
                raise ValueError("Round72 glyph reading coverage differs from the exact source")
        relations = ROUND72_RELATIONS if record["id"] == "round72-changing-construction" else RELATIONS.get(record["id"], [])
        state = "Round72: all 26 ink-bearing glyph occurrences have contextual readings; ハ has two contributing spans. Relations are perceptual readings, not artist intent." if record["source"] == "round72" else "passage reading reviewed; individual semantic strokes not exhaustively assigned"
        records.append(dict(record, source_key=key, selected=selected, state=state, teaching=["ino", "p1-joins", "skill-structure"], relations=relations, group_reading=GROUP_READINGS[record["id"]]))

    unresolved = []
    for entry in bank["entries"]:
        try:
            rows, locator = full_source(entry["source"]["src"])
            key = bind(rows, locator, entry["source"])
            a, b = entry["native"]["row_numbers"][0], entry["native"]["row_numbers"][-1]
            lo, hi = entry["native"]["x_px"]
            spans = []
            for r in range(a, b+1):
                chars = [g for g in sources[key]["layout"][r-1] if lo <= g["x"] < hi]
                expected = decoded(entry["native"]["rows"][r-a])
                if "".join(g["ch"] for g in chars) != expected:
                    raise ValueError("source slice differs from role record")
                if chars:
                    spans.append([r, chars[0]["cp"], chars[-1]["cp"]+1])
            direct = ADDITIONAL_READINGS.get(entry["id"])
            relations = []
            for r1,x1,r2,x2,kind,note in PEN_RELATIONS.get(entry["id"], []):
                first = next(g for g in sources[key]["layout"][r1-1] if g["x"] == x1)
                second = next(g for g in sources[key]["layout"][r2-1] if g["x"] == x2)
                relations.append([r1,first["ch"],sum(g["ch"] == first["ch"] for g in sources[key]["layout"][r1-1][:first["cp"]]),
                                  r2,second["ch"],sum(g["ch"] == second["ch"] for g in sources[key]["layout"][r2-1][:second["cp"]]),kind,note])
            records.append({"id": entry["id"], "source_key": key, "source": entry["source"]["src"],
                            "use": "drawing", "organization": "historical role bank", "roles": [entry["role"], *entry.get("also_roles", [])],
                            "selected": spans, "reading": direct[0] if direct else entry["note"], "paper": entry["context"]["paper"],
                            "reject": direct[1] if direct else "No new transfer decision in this review.",
                            "historical_inspection": entry.get("inspection", ""), "source_status": entry["status"],
                            "state": "region and complete source image re-read this turn; not exhaustive individual-stroke semantics" if direct else "INDEXED HISTORICAL ENTRY; not newly reviewed",
                            "teaching": ["ino", "p1-joins", "skill-structure"], "relations": relations,
                            "group_reading": direct[0] if direct else "No new relationship reading; historical indexing only."})
        except (ValueError, OSError, IndexError, StopIteration) as error:
            unresolved.append({"id": entry["id"], "reason": str(error)})

    media = OUT / "media"
    media.mkdir(exist_ok=True)
    archive_study = ARCHIVE / "collections/aahub-analyses/cloud-session-20261012-turntables/aahub-turntables/v2"
    animations = []
    for subject in ("cloud", "tree"):
        paths = [archive_study / f"{subject}.gif", archive_study / subject / "frames.json",
                 archive_study / subject / "reference.png", archive_study / subject / "reference.txt",
                 *(archive_study / subject / f"view-{i:03}.png" for i in range(0, 96, 12))]
        copied = {}
        for path in paths:
            name = subject + "-" + path.name if path.parent.name == subject else path.name
            (media / name).write_bytes(path.read_bytes())
            copied[path.name] = {"path": f"stroke-review/media/{name}", "sha256": digest(path.read_bytes())}
        animations.append({"subject": subject, "files": copied,
                           "reference": json.loads((archive_study / "references.json").read_text())[subject],
                           "retain": "Lobe/rim relationships with bounded, deliberately thinned dot/colon patches on fixed lobe charts. This is authored surface-form tone, not demonstrated dynamic lighting." if subject == "cloud" else "The historical positive qualification was semi-close roots, not the whole crown/trunk. Surface-owned crown groups and branch-entry gaps are questions to compare, not inherited acceptance.",
                           "reject": "Do not inherit the numerical contour fitter, its repeated upright flank fragments or arbitrary pen placement as the proportional-text construction method." if subject == "cloud" else "The near-round crown and heavy fitted trunk remain departures. Do not treat a qualified root passage as approval of the whole tree or as an all-tree glyph recipe.",
                           "limit": "Historical constructed v2 study, NOT an original AAHub animation. Uses contour fitting and arbitrary pen placements, not proven ordinary-text output. Cloud was the closer positive target; tree was qualified, not approved as a whole."})
    for name in ("render.py", "REVIEW.txt", "references.json"):
        (media / name).write_bytes((archive_study / name).read_bytes())
    skill = Path.home() / ".claude/skills/ascii-art-authoring"
    for name, path in (("skill.md", skill / "SKILL.md"),
                       ("structural-line-selection.md", skill / "references/structural-line-selection.md"),
                       ("temporal-stroke-coherence.md", skill / "references/temporal-stroke-coherence.md")):
        (media / name).write_bytes(path.read_bytes())
    data = {"schema": "aahub_stroke_review.v1", "font_sha256": nat.font_sha256,
            "sources": sources, "records": records, "unresolved": unresolved,
            "animations": animations,
            "coverage": {"current_passage_readings": len(doc["reviews"]), "additional_regions_re_read": len(ADDITIONAL_READINGS),
                         "current_source_drawings": len({r["source_key"] for r in records if not r["state"].startswith("INDEXED")}),
                         "historical_bank_entries": len(bank["entries"]), "available_records": len(records),
                         "unresolved_bank_entries": len(unresolved), "source_drawings": len(sources)},
            "limits": "Ink-component ellipses are measured raster geometry, not semantic stroke classification. Blue relationships are explicitly authored visual readings; neighboring unmarked ink stays unreviewed. No renderer acceptance."}
    (OUT / "review.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    (OUT / "glyphs.json").write_text(json.dumps(glyphs, ensure_ascii=False, separators=(",", ":")))
    print(json.dumps(data["coverage"]))
    for error in unresolved:
        print("UNRESOLVED", error["id"], error["reason"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font", type=Path, default=SHALLOT / "assets/font/Saitamaar.ttf")
    build(parser.parse_args().font)
