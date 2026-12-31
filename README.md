# Unicode Glyph Morphology Explorer

[Try demo in the browser](https://rikiworld.com/unicode-glyph-morphology-explorer/)

Unicode Glyph Morphology Explorer is a terminal browser for finding Unicode
characters by how they look, born from my ASCII art and ASCII rendering experiments. 

Search for a thin stroke, dense block, diagonal ramp or related shapes without
knowing their Unicode names. The browser renders glyphs through a fixed chain
of eight fonts and compares density, orientation, topology and other shape
features. Individual glyphs use a 16×16 raster. Combination and seam tools
measure positioned terminal cells: 8×16 for narrow glyphs and 16×16 for wide
glyphs.

Browse glyphs, compare their shapes and inspect saved families for character art
and rendering work.

![Inspect a turning CJK stroke, ノ, 川 and ﾘ by their ink shapes](docs/glyph-morphology-explorer.gif)

Single-glyph inspection: turns, curves, parallel stems and hooks in the
browser's 16×16 rendering profile.

## Run

```sh
python3 -m pip install -r requirements.txt
./run-browser.sh --block "CJK Strokes"
```

The interactive browser requires a UTF-8 terminal. List the known Unicode blocks without entering the browser:

```sh
./run-browser.sh --list-blocks
```

Controls are shown in the browser footer. `q` exits without changing tracked files.

## Browse discovered families

![Compare native Saitamaar stroke bundles, curved-return runs and multi-row tone bands](docs/glyph-families-viewer.gif)

Native-pattern comparisons: `彡 / ミ / ﾐ`, `川 / 巛 / ﾘ / ﾙ`, crossed forms,
curved-return combinations and multi-row tone columns. These are the packaged
Saitamaar 16 px rasters at native advances, not stretched terminal glyphs.
Replay this view with `./run-families.sh --mode patterns`.

![Animate an Ogham ink ramp, sharp and rounded corners, and angled and curved hooks](docs/glyph-ramps-and-curves.gif)

Ramps and curves: `ᚆ ᚇ ᚈ ᚉ` adds strokes along one stem, `└ / ╰` compares
a sharp and rounded corner, and `レ / し` compares angled and curved returns.
The CLI animator displays complete raw 16×16 font-chain rasters; these selected
comparisons do not stretch glyphs or interpolate between them.

The reproducible recording recipes are
[single-glyph inspection](docs/recordings/glyph-morphology-explorer.tape),
[native-pattern comparisons](docs/recordings/glyph-families-viewer.tape), and
[ramps and curves](docs/recordings/glyph-ramps-and-curves.tape).

The family viewer shows reviewed glyph sequences as animated shape families.
You can switch morphology axes, filter by family length, change speed, pause on
a specific sequence, review distraction ranking, inspect authored multi-cell
seeds beside their mirrors, and browse measured useful-combination candidates
from mined usage, seam pairs, and geometry-discovered Unicode runs.

```sh
./run-families.sh
```

The first run builds local ignored caches under `.run/`: the morphology feature
cache, the discovered-family catalog, the cell-feature cache for the standalone
font-chain repertoire, mined Stone Story tutorial-plate usage, seam-pair
indexes, geometry-discovered run indexes up to length 4, and the measured
combination gallery.
After that, the same command opens the read-only viewer directly. Use `j`/`k`
to select, `m` to change the morphology axis, `1`–`9` to filter by family
length, and `q` to exit.

The direct Python entrypoint uses the same loaded family set. With no arguments
it opens on the `COMBOS` axis first, while `--mode all` starts on the mixed
all-family list:

```sh
python3 scripts/glyph_families_viewer.py
python3 scripts/glyph_families_viewer.py --mode all
```

## More tools

See [glyph combinations and research tools](docs/EXPLORER_REFERENCE.md) for the family registry, source context and stroke comparisons.

## Included data

The repository includes the morphology browser, the read-only family viewer, the
selected saved-family registry, glyph-combination and contextual-source review
data, the candidate enumerator, a committed combination-gallery snapshot, and
the pinned font chain used for rendering. It does not include the full Asciicker
engine or runtime.

## License

Original project code is available under the [MIT License](LICENSE).

Bundled fonts, source artwork, reference data and other third party material retain their respective terms. Font identities, copyright metadata, license mapping, and license texts are recorded in [docs/font-provenance.md](docs/font-provenance.md) and `docs/licenses/`. Source-code identities are recorded in [docs/code-provenance.md](docs/code-provenance.md).
