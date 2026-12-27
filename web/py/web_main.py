"""Run the repository's own viewers in the page.

The viewer sources are not edited. When one is loaded, the functions that wait
for a key become coroutines and get an ``await``; every other line runs as it is
written. This needs no special browser feature and no special HTTP headers.

Three things come from the build instead of being computed here, all made by the
repository's own code (see ``web/build_site.py``): the 16x16 glyph rasters, the
discovered families, and the tool comparison text.
"""

import ast
import gzip
import json
import pickle
import sys
import types
from functools import lru_cache
from pathlib import Path

import curses
import glyph_host

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
WAITS = {"getch", "getstr"}


class AddAwait(ast.NodeTransformer):
    def __init__(self, names):
        self.names = names

    def visit_FunctionDef(self, node):
        self.generic_visit(node)
        if node.name in self.names:
            return ast.AsyncFunctionDef(**{k: getattr(node, k) for k in (*node._fields, *node._attributes)})
        return node

    def visit_Call(self, node):
        self.generic_visit(node)
        return ast.copy_location(ast.Await(node), node) if waits(node, self.names) else node


def waits(node, names):
    return isinstance(node, ast.Call) and (
        isinstance(node.func, ast.Attribute) and node.func.attr in WAITS
        or isinstance(node.func, ast.Name) and node.func.id in names)


def load_viewer(name):
    path = SCRIPTS / f"{name}.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    names = set()
    while True:
        found = {f.name for f in functions if any(waits(n, names) for n in ast.walk(f))}
        if found == names:
            break
        names = found
    module = types.ModuleType(name)
    module.__file__ = str(path)
    sys.modules[name] = module
    exec(compile(AddAwait(names).visit(tree), str(path), "exec"), module.__dict__)
    return module


def stub(name, **members):
    module = sys.modules[name] = types.ModuleType(name)
    module.__path__ = []
    for key, value in members.items():
        setattr(module, key, value)


def stub_font_libraries(with_pillow):
    """The rasters are ready made, so the page does not load the font files."""
    import unicode_blocks
    stub("fontTools")
    stub("fontTools.unicodedata", Blocks=unicode_blocks)
    stub("fontTools.ttLib", TTFont=None)
    if with_pillow:
        stub("PIL", Image=None, ImageDraw=None, ImageFont=None)


def fetch(url):
    return glyph_host.fetchNow(url).to_bytes()


def use_packed_glyphs(browser):
    index = json.loads(fetch("glyphs/index.json"))

    @lru_cache(maxsize=None)
    def chunk(number):
        return gzip.decompress(fetch(f"glyphs/{number:x}.bin.gz")) if number in index["chunks"] else None

    class PackedScorer(browser.GlyphScorer):
        def __init__(self, font_path=None, cell_px=browser.CELL_PX):
            self.cell_px = cell_px
            self._cache = {}
            owned = [set() for _ in index["fonts"]]
            for low, high, font in index["ranges"]:
                owned[font].update(range(low, high + 1))
            self.chain = [(cps, None, None, name) for cps, name in zip(owned, index["fonts"])]
            self.font_cps = set().union(*owned)
            self.font_names = index["fonts"]
            self.font = None

        def ink_grid(self, ch):
            data = chunk(ord(ch) >> 12)
            start = (ord(ch) & 4095) * 32
            rows = data[start:start + 32] if data else bytes(32)
            return [[rows[y * 2 + (x >> 3)] >> (7 - (x & 7)) & 1 for x in range(16)] for y in range(16)]

    browser.GlyphScorer = PackedScorer


def use_packed_families(viewer):
    import numpy as np
    import operator_construction_crops as crops
    data = pickle.loads(gzip.decompress(fetch("families.bin.gz")))

    class PackedCorpus:
        def __init__(self):
            self.cps, self.names = data["cps"], data["names"]
            for key in ("raw", "norm"):
                bits = np.frombuffer(data[key], np.uint8).reshape(-1, 32)
                setattr(self, key, np.unpackbits(bits, axis=1))

    viewer.ga.Corpus = PackedCorpus
    viewer.load_default_families = lambda corpus, block, limit: data["families"]
    stub("aa_tools_code_audit", detail_lines=lambda name: data["tool_lines"].get(name, []))

    # The viewer opens its reference picture on every frame. Fetch it once and
    # keep the last few results.
    original = crops.raster_rows

    @lru_cache(maxsize=8)
    def raster(image, width, native, x):
        path = ROOT / image
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(fetch(image))
        return original({"provenance": {"image_path": image}}, width, native, x)

    crops.raster_rows = lambda record, width, native=False, x=0: raster(
        record["provenance"]["image_path"], width, native, x)


class Terminal:
    def isatty(self):
        return True

    def write(self, text):
        return len(text)

    def flush(self):
        pass


async def start(name, args):
    args = list(args)
    sys.path.insert(0, str(SCRIPTS))
    browsing = name == "glyph_morphology_browser"
    stub_font_libraries(with_pillow=browsing)
    viewer = load_viewer(name)
    (use_packed_glyphs if browsing else use_packed_families)(viewer)
    sys.stdout = Terminal()
    glyph_host.ready()
    # The packed data already holds every group the default run loads, so the
    # families page opens a group directly instead of using --mode.
    group = None if browsing or not args else args.pop()
    while True:
        sys.argv = [f"{name}.py", *(args if browsing else [])]
        viewer.main()
        run, rest = curses.take_program()
        if group and any(family["mode"] == group for family in rest[1]):
            rest = (*rest[:2], group, *rest[3:])
        screen = curses.Window(glyph_host.rows, glyph_host.cols)
        await run(screen, *rest)
        screen.erase()
        screen.addstr(1, 1, "The program has ended. Press any key to start it again.")
        screen.timeout(-1)
        await screen.getch()
