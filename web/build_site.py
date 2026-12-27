#!/usr/bin/env python3
"""Write the static site. Run it through scripts/build-pages.sh.

The glyph rasters and the families are made here with the repository's own
scorer and loaders, so the page needs neither the 72 MB font chain nor the
discovery caches.
"""

from __future__ import annotations

import gzip
import json
import pickle
import re
import shutil
import sys
import zipfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
OUT = ROOT / ".web"
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import glyph_families_viewer as viewer  # noqa: E402
import glyph_morphology_browser as browser  # noqa: E402

# Everything the two viewers import while they run in the page.
APP_SCRIPTS = (
    "glyph_morphology_browser", "generate_glyph_shape_catalog", "compile_glyph_manifest",
    "fl4482_font_chain", "glyph_families_viewer", "glyph_features", "glyph_audit",
    "sjis_corpus_combos", "operator_construction_crops", "construction_tool_mapping",
)
PAGE_FILES = ("index.html", "families.html", "style.css", "page.js", "worker.js")


def write_gzip(path: Path, data: bytes) -> None:
    path.write_bytes(gzip.compress(data, 9, mtime=0))


def write_glyphs() -> None:
    scorer = browser.GlyphScorer(browser.FONT_PATH)
    folder = OUT / "glyphs"
    folder.mkdir()
    chunks: dict[int, bytearray] = {}
    ranges: list[list[int]] = []
    for cp in sorted(scorer.font_cps):
        font = scorer.font_names.index(scorer.font_for(cp))
        if ranges and ranges[-1][1] == cp - 1 and ranges[-1][2] == font:
            ranges[-1][1] = cp
        else:
            ranges.append([cp, cp, font])
        bits = np.packbits(np.array(scorer.ink_grid(chr(cp)), np.uint8)).tobytes()
        start = (cp & 4095) * 32
        chunks.setdefault(cp >> 12, bytearray(4096 * 32))[start:start + 32] = bits
    for number, data in chunks.items():
        write_gzip(folder / f"{number:x}.bin.gz", bytes(data))
    (folder / "index.json").write_text(json.dumps(
        {"fonts": scorer.font_names, "chunks": sorted(chunks), "ranges": ranges}, separators=(",", ":")))
    print(f"glyphs: {len(scorer.font_cps)} characters in {len(chunks)} files")


def without_home(value):
    """The same record, with file paths starting after the home folder."""
    if isinstance(value, str):
        return re.sub(r"/Users/[^/\s]+/(Projects/)?", "", value)
    if isinstance(value, dict):
        return {key: without_home(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return type(value)(without_home(item) for item in value)
    return value


def write_families() -> None:
    import aa_tools_code_audit as code_audit
    corpus = viewer.ga.Corpus()
    families = viewer.load_default_families(corpus, None, 0)
    used = sorted({i for family in families for i in family["members"]})
    position = {old: new for new, old in enumerate(used)}
    images, mapped = set(), set()
    for family in families:
        family["members"] = [position[i] for i in family["members"]]
        context = family.get("context") or {}
        if context.get("native_reference"):
            images.add(context["provenance"]["image_path"])
        if context.get("tool_mapping"):
            mapped.add(context["tool_mapping"]["id"])
    for name in sorted(images):
        target = OUT / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    write_gzip(OUT / "families.bin.gz", pickle.dumps({
        "cps": [int(corpus.cps[i]) for i in used],
        "names": [corpus.names[i] for i in used],
        "raw": np.packbits(corpus.raw[used], axis=1).tobytes(),
        "norm": np.packbits(corpus.norm[used], axis=1).tobytes(),
        "families": without_home(families),
        "tool_lines": without_home({name: code_audit.detail_lines(name) for name in sorted(mapped)}),
    }, protocol=5))
    print(f"families: {len(families)} records, {len(used)} characters, {len(images)} pictures")


def write_program() -> None:
    from fontTools.unicodedata import Blocks
    with zipfile.ZipFile(OUT / "program.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for name in APP_SCRIPTS:
            archive.writestr(f"scripts/{name}.py", without_home((SCRIPTS / f"{name}.py").read_text()))
        for path in sorted((WEB / "py").glob("*.py")):
            archive.write(path, f"web/py/{path.name}")
        archive.write(Blocks.__file__, "web/py/unicode_blocks.py")


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for name in PAGE_FILES:
        shutil.copyfile(WEB / name, OUT / name)
    shutil.copytree(ROOT / "docs" / "licenses", OUT / "licenses")
    shutil.copyfile(ROOT / "LICENSE", OUT / "licenses" / "LICENSE.txt")
    write_program()
    write_glyphs()
    write_families()
    size = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    print(f"site: {OUT} ({size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
