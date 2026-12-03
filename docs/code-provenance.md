# Code provenance

## Visible stroke / relationship review — 2026-11-05

The earlier six-panel sample was not the requested visible, stroke-level audit.
The requested HTML now lives at `assets/glyphs/roles/occurrence-review.html`,
with its JS under `stroke-review/review.js` and declared asset builder
`scripts/stroke_review_html.py`. Shallot's live front door serves that fixed
owner at `/reference-review/`; the canonical Studio/MAIN review links it, next
to the existing standalone second-devlog draft. The draft's content is unchanged.

The browser pairs unmodified complete source images with selectable geometry
circles, exact glyph/row/codepoint/pen addresses, explicitly authored visual
relationships, paper selections and split-glyph span readings. Blue solid links
mean authored relationships, not automatically certified literal ink contact;
dashed links distinguish interruptions or separation. Red 8-connected raster
components are measured geometry, not semantic stroke identities. In particular,
the intact `て` is connected while its high bar and hooked span contribute
differently; `ハ` has two separated strokes serving neighboring continuations.

Coverage: 33 existing passage readings plus 12 additional regions, now re-read
with their complete source images and exact region rows: vault recession,
asymmetric eyes, a rejected root, pew recession, column spring, ear folds, open
mouth, open cloud against sky tone, staggered wall bands, exposed rock/face turn,
vessel ellipse and bounded rock-face dots. These are 45 records across 19
drawings, not a full-corpus classifier. The 218-entry historical bank remains
separately labelled, giving 251 available records and 121 distinct full-source
texts. Unreviewed ink can be circled geometrically without receiving a role.
Round72 has explicit contextual readings at all 26 ink-bearing glyph addresses
and both large-round/small-lobe relationship chains; that completion is not
silently generalized to the other drawings.

Forty available preserved source PNGs passed exact thresholded-ink registration
against the recorded font at their own 17- or 18-pixel row pitch; their original
bytes are copied unchanged. Other sources explicitly display NEW NATIVE
COMPARISON. Sources retain text/image hashes and exact original locators.
The historical GIFs are unmodified v2 cloud/tree studies with their original
pacing, references and placement records. Running GIF and paused annotated
frames are separate views, never an unsynchronized overlay. Their contour/
authored-dither labels come from the old producer; they are not a new inferred
light/texture classifier. Arbitrary pen placement, fitted upright fragments,
the tree's crown departure and its root-only qualification remain explicit.

Primary sources re-opened: Ino interview (Inside-Games, 2024-12-28), the
practitioner cap tutorial, Stone Story's original tutorial page and relevant
P1 timestamped transcript sections. The HTML cites exact sections/times and
separates their claims from the adopted skill and these reference readings.
No per-glyph counts become drawing preferences, and no renderer code or visual
acceptance is changed by this reference review.

## Upright recurrence and transfer boundary — 2026-11-05

The operator again identified over-selection of `i`, `l` and `|`. Shallot's
canonical ledger already quotes the November 3 complaint, "VERTICALS
DOMINATING", and records the incomplete Studio negative guard. This is a
recurrence, not a newly discovered aesthetic preference.

The pinned AA-003 raw table gives `|` 654,831, `i` 257,551 and `l` 177,782
occurrences. These are mixed-context totals, not contour-selection weights.
Directly re-inspected the eight-source batch's complete Round72, Madonna424,
Smoke09 and Church073 native images and the selected fold, hatch, arch and
round crops. The six-panel `review-sources/upright-context-comparison.png`
shows native crops beside exact selected TXT rows/addresses. It distinguishes
caption lettering, bounded façade hatching, `il` fold stems, a changing round
construction, the turning arch band and a hooked `|ｿ` branch attachment.
These are new Saitamaar comparisons, not original browser screenshots or
current renderer output. Round72 legitimately has short upright side passages;
it does not authorize extending those passages to replace caps and returns.

Executable boundary: `occurrence_review.py --evidence` requires an explicit
passage role and organization and rejects glyph filtering. Its API exports
complete selected drawing passages with all spans, native positions, paper,
confidence, full-source bindings and the paired crop. There is no frequency
score, ranking, glyph-vote multiplication or caption admission. Empty role/
organization intersections stay empty. `--glyph` remains discovery-only.
The viewer displays the same transfer limit alongside every reviewed record.
No global vertical codepoint ban or arbitrary percentage quota is introduced.

Verification: 15 occurrence-review tests pass, including role separation,
preserving complete Round72 source selections, glyph-export refusal, legitimate
hatch/fold uses, and pixel-exact comparison panels. These tests enforce this
new export boundary only. Existing aggregate browsing remains available and
external code can still misuse raw counts; this is not a claim of control over
all consumers. No MAIN/Studio renderer selection code changed. MAIN's existing
single-word grammar and gated upright substitution remain unresolved; this
corpus/export repair is not live visual acceptance or the renderer replacement.

## Multimodal occurrence classifications — 2026-11-04

The corpus counting audit is followed by actual classifications, not a renamed
Unicode bucket. The manual source is
`assets/glyphs/roles/occurrence_reviews.v1.json`; the binding manifest is
`assets/glyphs/roles/occurrence_review_sources.v1.json`. Eight complete reference
drawings and 33 region crops are packaged under the existing role owner in
`assets/glyphs/roles/review-sources/`. `scripts/occurrence_review.py` packages,
validates, queries and measures coverage; it never chooses semantic labels.

### Direct inspection and classifications

Read selected exact source rows together with the complete native images and
target crops: Madonna424; smoke09/72/153/168; tree7; church073/126. Existing source
PNGs were opened where available; all eight new full-text Saitamaar comparison
PNGs and all 33 regional comparisons were also viewed directly. These new
renders retain complete glyphs, natural advances, 16 px font and 17 px row pitch;
they are labelled **comparisons**, not original screenshots or browser parity.
The small nose, veil, caption, arch flank, diagonal-paper, dotted-field and shared
ハ crops were checked in context, not inferred from character names or frequency.

| Source | Contextual classifications retained in this batch |
|---|---|
| Madonna424 | `し` nose hook; `川` veil-stroke bundle; `ﾊ`/`ﾍ` hood slope; forehead `人` versus cowl `人`; bounded drapery punctuation and `il` fold stems. |
| Smoke153 | Multi-row cap/flank/return construction; drawing `て`; explicitly protected fullwidth-space interior. |
| Round72 | Changing crown/shoulder/upright/return construction; the two strokes of intact `ハ` serve neighboring small-lobe/large-round continuations. Sharing is a medium-confidence perceptual reading, not a physical joint or artist-workflow claim. |
| Smoke09 | `i` façade hatching, horizontal `三` bands, deliberately heavy paired `┃`, and separate arc-like effect marks. |
| Smoke168 | Bounded dense colon mass, thinning dot passage and pointed `＜` boundary turn. Interior tone is not automatically rejected filler. |
| Tree7 | Texture carries the crown boundary; branch-entry hooks, trunk-bound punctuation, isolated leaf-like accents, root contact and separated ground patches have different roles. |
| Church073 | Readable caption versus `ｲ二㌃゜ / ｲﾆア゜ / /ﾆｱ` and `くﾆ心、 / 寸ム / 寸ﾊ / ∨i, / Ⅵｉ` arch bands; central pillar's bounded colon field. |
| Church126 | Caption, directional right-wall passages, thinning left field and selected paper intervals within the broad diagonal pale passage. No mathematical lighting detector is inferred. |

Every record gives exact selectors, use, potentially multiple roles, path-led/
region-led/coupled organization, protected paper, visual reading and qualitative
confidence. The resolver adds one-based rows, zero-based half-open codepoint
ranges and native pen positions. Whitespace is kept intact. Selection ambiguity
or conflicting use labels fail validation rather than picking the first match.
Construction roles describe the selected cooperating passage. Per-codepoint
queries expose `passage_roles` explicitly, not a fabricated assignment of every
individual ink stroke to all the roles of a surrounding multi-row construction.

### Measured coverage and limits

**33 reviewed passages, eight source drawings, 320 distinct selected source
addresses:** 246 drawing, 33 lettering and 41 spacing. These sources contain
11,748 codepoint addresses; **11,428 remain unreviewed**. All other corpus
occurrences are also unreviewed. This is not completion of a 23,363-record or
905,073-piece classification, nor a validated general semantic classifier.

`i` in the basement caption is lettering; in the façade it is hatching; in
Madonna's fold it is a stem. An identical `i` immediately outside the selected
façade span remains unreviewed. The query API does not infer labels from glyph,
script, frequency, proximity to another annotation or the old page tag.
Protected-paper roles require explicit selections; ordinary spacing inside a
selected word does not automatically become an opening.

All inputs were read from the pinned archive commits with split hashes checked.
All eight are TRAIN sources under their applicable corpus. AA-003 source text
was also checked against its exact original AA-004 MLT index; filenames were not
assumed to equal entry indices. The canonical role-bank font hash is enforced;
every source codepoint has comparison-font coverage. No held-out source is used
in this batch. Previously browsed component-library references are not silently
included as training examples. No new attribution or approval is inferred.

### Delivered review surface and checks

`./run-families.sh --mode reviewed --glyph i` compares the selected occurrences
in the actual curses viewer; `v` switches between overview and native pixels,
`h/l` pan and `[/]` scroll exact addresses, source rows, rationale and provenance.
The same information is available with `--dump`; no private font, source archive
or discovery cache is needed to browse. `lookup(source,row,cp)` is address-based
and fail-closed to unreviewed; there is no character-wide admission fallback.
The existing 218-entry role bank and both pinned counting aggregates remain
unchanged. No renderer consumes this batch automatically.

The 11 occurrence-review tests pass: exact text/address binding, font/split
provenance, pixel-identical registered crops, same-character different functions,
positive drawing kana/kanji, spacing, shared ink, ambiguity/conflict rejection,
coverage and actual cache-free viewer query. These tests verify transport and
boundaries, not an independent visual judgment. **77 scoped checks pass** with the
prepared environment on PATH: 11 occurrence, 24 corpus, 14 contextual, 10 native
pattern, 7 construction-crop and 11 component-library tests. Initial wrapper
failures used bare Python without dependencies; the prepared-PATH rerun passes
without changing those tests. The 11 occurrence checks were repeated after
clarifying passage-role scope. The cache-dependent full COMBOS gate is not part
of these scoped checks. The actual reviewed viewer was exercised with native
pixel toggling, horizontal panning, detail scrolling and clean quit.
The authoring skill now routes occurrence-level
classification in section 15.1.3. No commit, push, publication or motion claim.

## AAHub counting and classification audit — 2026-11-04

Audited the proposed use of AA-003 frequency as an "artist prior", removal of
rare/heavy/filled glyphs, and classification labels to exclude "text kana".
Those conclusions do not follow from this dataset. The producer is
`scripts/sjis_corpus_combos.py`; the reproducible read-only audit is
`scripts/sjis_corpus_audit.py`. No renderer or original artwork is changed.

### Snapshot and units

`assets/glyphs/corpus/aahub_aa003_train.sjis_combos.v1.json` SHA-256:
`61b0537df3a37cd08904f9be09bd0d48a5e78e6a7a57ff2fbd412590289f8258`.
Archive commit `3687cc564d3f542a3aaaea98b351713b360599f4`; split SHA-256
`d61d856f26b0fd019797e6f5756bce0cc76249618c482962a14c364919a8d500`.
114TRAIN topic directories,57held-out directories excluded;23,363`res*.txt`
records,457,065lines,23,746,955character occurrences including spaces,4,469distinct
characters. "Page" here means a source text record, not an artist, independently
authored work, or a manually validated art-only region. All source rows are counted;
there is no caption segmentation, per-artist normalization or deduplication.

### What the actual code computes

| Field | Definition and limitation |
|---|---|
| `top_glyphs` | Raw character counts over all rows; only the top300retained. Last entry is `王`,876occurrences. The remaining4,169glyphs are not represented in this table. |
| `class` | Fixed sets first, then Unicode ranges. `kana`, `kanji`, `ascii_other` etc. describe codepoints, not the meaning of an occurrence. |
| Combination filter | `is_stroke`: hard-coded stroke/texture/kana/kanji sets, permissive `other_symbol`, and non-alphanumeric ASCII/fullwidth others. No source context or text recognition. |
| Bigrams/trigrams | Overlapping windows inside tokens split only at U+0020/U+3000. They need not touch in ink; other Unicode spacing can remain inside tokens. |
| `*_outline` | Sequence contains at least one non-`FINE_TEXTURE` character; stacks require both. Does not recognize an outline, form edge or tone role. |
| Stacks | All accepted pairs on adjacent rows with advance-box centres within3px, signed offset rounded to an integer. Not ink endpoints, one-to-one correspondence or connected strokes. |
| Idioms | Fixed query strings, counted by non-overlapping `str.count`; not an exhaustive discovered vocabulary. |
| Bands | Maximal fine-texture run of length≥4; one run counted, reduced to shortest period≤3or marked aperiodic. Not a semantic surface band detector. |
| Page tags | All kana plus ASCII/fullwidth stroke classes count toward outline; all kanji plus fine texture toward tone; threshold0.6, otherwise mixed. Unvalidated and context-blind. |
| Mirrors | Reversal plus an explicit substitution table, not a reflected-image proof. `mirror_exact` is table confidence, not measured ink parity. |
| Ranking/display | At most300entries per sequence/stack table. Viewable examples are further selected and omit same-glyph repeats in bigram/trigram/stack examples, although counts retain them. |

### Concrete failures of the proposed inference

- The displayed300class histogram matches the quoted histogram exactly. It is a
  histogram of **300retained glyph types**, not class shares over all occurrences
  or a human annotation of23,363pieces.
- `V`(22,588occurrences) and `L`(7,825) fail the legacy combination filter, not a
  rarity test. `∠`(6,040), `ゝ`(21,538), `丿`(2,553), `乂`(11,421), `从`(5,619),
  `ｿ`(5,021) pass it but occur in none of the three retained outline tables.
  Passing the filter does not guarantee a place in the ranked tables. Separating
  truncation from lack of eligible combinations requires untruncated sequence
  counts; neither omission establishes glyph absence, rarity or unsuitability.
- Known native drawing forms `ﾊ ハ し て 川 人 弋 寸 心` fail the filter. In
  particular, `ハ` participates in the retained S72 shared-contour example;
  `寸` and neighboring bundles construct the source church-basement arch band.
  Whole native context, not script class, establishes their function.
- Conversely `γ` and filled `■` pass the filter. A synthetic kana sentence is
  tagged outline; a `川人寸` string is tagged tone. These are counterexamples to
  semantic/style claims, not an automatic reclassification of those occurrences.
- The stored bigram/trigram/stack outline tables contain64/60/41distinct glyphs;
  union78. Rendered outline examples contain43. The quoted76bank glyphs cannot
  be independently reconstructed without that separate bank and its intersection
  code. Neither number is the full corpus alphabet.

### Correction and permitted use

The immutable aggregate's `notes.stroke_filter` claim that text kana/kanji were
excluded is too strong; it is not a semantic filter. Its page-tag and "outline"
labels also must not become artistic ground truth. Counts can locate candidate
source passages. A frequency cost is an explicit modeling hypothesis, not an
artist preference inferred from these raw counts; it must not discard a required
source-supported form or outweigh relationships merely because its glyph is rare.
Likewise, blanket removal of heavy/filled glyphs can remove required native weight,
bands, masses or foliage. No new universal glyph allowlist follows from this audit.

Updated producer descriptions and future output notes without changing numerical
counting rules or overwriting either pinned aggregate. The viewer displays the
cautions even for historical snapshots, calls bigrams/trigrams codepoint pairs/
triples rather than touching ink, and includes counts/notes in its text dump.
Fixed the SJIS-only launch path to index packaged rasters without requiring an
unrelated private discovery cache; the wrapper now bypasses cache building for it.
Regression tests exercise the misleading predicates, overlapping versus
non-overlapping counts, Unicode spacing, stack multiplicity and ranked omissions.
The authoring skill's section15.1.2 preserves the same interpretation boundary.

### Verification

Executed the optional raw replay against the pinned archive and verified split
and input-set SHA-256, all114TRAIN memberships,23,363records,457,065lines,
23,746,955character occurrences,4,469distinct characters, and all300retained
glyph counts/ranks. Input-set SHA-256:
`ac65fe3f2f583778dbb70ab1dfb6b480997f63b2c9fd13188bfccfdf20e46f7d`.
There are197groups of byte-identical complete source texts and198occurrences
beyond their first copies. This does not measure near-duplicates, copied passages
inside different pieces, or independent authorship. Source counts for several
valid forms below the top300cutoff include `乃`165, `夊`74, `㌧`157, `刋`73;
these are corpus occurrences, not role annotations or automatic admissions.

**66 scoped tests pass:** 24 corpus/counting, 14 contextual evidence, 10 native
patterns, 7 supplied construction crops and 11 component-library checks. These
include actual AA-003/AA-004 SJIS command-line loads without a discovery cache.
The broader standalone contract suite has 13 passes and one startup error:
COMBOS still requires its absent ignored discovery cache. Reproduced the same
startup error using the unchanged HEAD viewer. Its earlier bare-Python dependency
failure disappears with the declared environment on PATH. No discovery cache was
rebuilt and no failure was weakened into a pass.

AST comparison against HEAD confirms unchanged numerical logic in `glyph_class`,
`is_stroke`, `is_outline`, `Accumulator`, `centres`, `mirror`, `period` and
`aa003_input`. Both AA-003 and AA-004 aggregate files are byte-identical to HEAD.
Opened the actual SJIS curses pane, checked counts and the caution while
navigating, and quit; shortened the on-screen caution so native rasters remain
visible in an 80-column terminal. Complete cautions remain in `--dump`.
Sequence/stack totals were inspected and fixture-tested, not fully recounted over
the archive. No corpus-wide semantic ground truth, MAIN rendering, movement,
performance or visual acceptance claimed. No commit, push or publication.

## Component-library discovery and viewer intake — 2026-10-26

User: "LOG AND MAKE IT DISCOVERABLE ALSO LOOK FOR MORE COMBOS WE MISSED".
Root fetched origin before edits; morphology remains0ahead/1behind, with remote
README-only04429ed and earlier unpublished viewer/audit/profile work preserved.
Root reread current ASCII SKILL, applicable structural vocabulary/role/round
guidance and MAIN goal before this reference-tooling iteration. No subagents,
tmux, MAIN renderer, benchmark corpus split, account visibility, publication,
commit or push is involved. The remote README is not overwritten.

**Discovery scope:** scanned all13,981rows of the local pinned AAHub page index,
then inspected headings of39non-adult generic body/effect and generic
parts/symbol/frame/shape candidates. This is title/path-led metadata discovery,
not a claim to have read every artwork or excluded other relevant libraries.
The web search returned no useful results; local source metadata plus direct
live AAHub pages supplied the findings. The39candidate titles, exact headings,
source URLs and packaged-versus-metadata-only status are retained in
[component_libraries.v1.json](../assets/glyphs/contextual/component_libraries.v1.json).

The important direct omission is **線・図形・図表**, key
`a7065b14a8fb85fd61e0a2e01e91501b`: an explicit **円形・球** circle/sphere
section, other solids, angular shapes, straight lines, curved/bent/branching
lines and other diagrams/material. Its147circle-section entries include many
complete native multi-row rings with changing crown/shoulder/flank/return and
band character. This is far stronger direct construction coverage than relying
on one church opening. Other finds are large-mouth, ear, pattern/gradient,
effect-line and mechanical-parts catalogs; the large-eye page was already partly
cited, but not exposed as a whole role-organized catalog. Do not describe every
one of these as previously unknown or every imported source as approved.

**Personal source inspection:** root read exact original AAHub JSON glyph
records at selected indices enumerated per library in the registry. Opened
the live small-face, lines/shapes, patterns, ears, large-mouth, effect-line,
mechanical-parts and large-eye pages and viewed selected native-font examples;
these actions do not establish a visual review of all source entries. Specific
retained relationships: adjacent small-eye rows and asymmetry; ring crown/side/
return/inner paper; ear rim/fold/negative pocket; mouth upper/lower return and
bounded tone; organized repeat/transition rather than scalar density; shared
effect directions; mechanical contacts and planar bands. Reject isolated glyph
strength as importance, implicit fixed-template recognition, forced closure,
normalization of spaces/width variants, and statistical mining being called
personal inspection. No GIF/motion claim applies to this static catalog intake.

**Delivered discovery:** `./run-families.sh --mode parts --list-libraries` lists
eight complete source libraries. `--library faces-small --section 2行` selects
the original50two-row eye entries; `--library shapes --section 円形` selects
147circle/sphere entries; `--section 枝分かれ` selects18curved/bent/branching
entries. The COMPONENT LIBRARIES axis preserves original page/section/entry
order and complete native text rows, also discoverable from COMBOS, CONTEXT and
the default browser. Existing53 ROUND records remain unchanged.

Counts: small faces437; shapes543; large eyes275; large mouths267; ears14;
patterns146; effect lines87; mechanical parts84. This is1,853non-heading
**source entries**, not1,853unique presets or accepted drawings; some entries
are textual notes. All1,886original archive entries, including33section
headings, remain available through the byte-identical original `.json.gz`
pages. No deduplication, whitespace normalization, glyph reselection, cropping
or template fitting replaces a source entry. The original JSON pointer and
whole decoded glyph rows are exposed in each detail pane.

The producer `scripts/component_library_intake.py --write` owns only
`assets/glyphs/contextual/component-libraries-20261026/` and its registry.
Whole source text is rendered in new Saitamaar16px/17px-row comparison PNGs,
not called original PNGs or browser-pixel parity. Source pages, image artifacts,
font and producer are hashed. Per-entry font coverage is recorded and surfaced
if missing glyphs occur. Indexed/unreviewed entries are explicitly labelled;
source artist/editor, automatic selection and animation/LOD relationships
remain unverified. The31other candidates remain metadata only.

The ASCII skill's main provenance table, source front door and structural
guidance now route these complete role/footprint-organized libraries. The
earlier bounded discovery note below is superseded **only** where it says the
small-face page had not yet been imported. Verification is recorded after the
actual checks, not inferred from counts or source presence.

Verification completed:79scoped source/viewer tests across nine modules pass.
They account for all1,886original entries/33headings, validate exact full rows
and whitespace against preserved original JSON, retain the small-eye nested
role/row hierarchy, query147circles/18branching curves/50two-row eyes, check
whole-entry glyph membership (including later rows), native pixel panning,
source pointers, provenance/review labels, all discovery surfaces and cache-free
wrapper/CLI operation.1,861packaged artifacts validate by SHA-256; the producer
hash matches current source. There are8entries with codepoints absent from the
comparison font; their source remains unchanged and their panes explicitly warn
that the comparison is not native-fit evidence. No fallback-font parity is claimed.

The first integration run exposed one real bug: the new cache-free character
directory assumed every older contextual passage had `rows`, but motion-source
passages use glyph records. Fixed the directory to combine available original
rows and focus forms, with a regression counter-test. Remaining failures were
isolated-loader mocks and old aggregate counts that omitted the profile and/or
component catalogs. Updated fixtures to preserve their original source/pixel/
ambiguity checks while accounting for new discovery surfaces; no art-quality
acceptance threshold was changed. Oversized assertion output prompted bounding
aggregate-header assertions and subsequent test result reporting.

Root exercised the actual curses UI in PTYs for shapes/円形 and
faces-small/2行:147and50entries, selection, overview/native toggle, horizontal
panning, source-detail scrolling and clean quit. Unique library/index labels
now precede long titles so entries remain distinguishable in narrow lists.
Opened comparison PNGs shapes002/006, faces-small017/068, ears002, patterns076,
effect-lines002 and mechanical-parts002 at original resolution; these are new
renders, not original art screenshots. Source/skill diff checks pass. All three
packaging commands finished normally; the two UI sessions were closed.
This verifies catalog transport/discoverability, not MAIN rendering or motion.

## Missed role-organized AAHub component library — 2026-10-26

Operator supplied `https://aahub.org/mlt/aa4a08aa52d30eb30ac42f64f068c157`.
Root reread current ASCII SKILL and MAIN goal, opened the live page in Chrome,
viewed native-font1–3-row eye examples and read exact original archive text:
`ascii-art-archive/collections/aahub-mlt/aa/aa4a08aa52d30eb30ac42f64f068c157.json.gz`.
Selected actual reads: headings and aa[2,3,17,29,33,45,46,68,69], mouths318–328,
faces432–434. This is not an inspection claim for every one of447entries.
The web text reader failed; signed-in Chrome and the original archive worked.

The title is `顔・表情01（小型）`, path
`汎用AA/体/顔・表情/顔・表情01（小型）`. It organizes reusable **depicted
features by row footprint**, not a bare n-gram dictionary: eye/pupil heading0;
1row heading1,2rows16,3rows67,4rows191,5rows244,6rows264,other275;
small mouths317;small faces431. The447archive entries include these ten
section headings, so447must not be reported as447glyph-combination presets.
Exact cooperating passages include `灯ぅミ`/`Vリ`, `r示ミ、`/`{辷ﾘ`,
`ｨぅて笊㍉`/`乂rツ` and three-row cap/eye/return constructions.
Retain row relationships, target-font spaces, paired asymmetry and openings;
do not normalize them into independent character matches.

**Why it was missed in the curated intake:** the source already existed in the
archive, but its key was absent from the skill's curated reference index, the
contextual evidence and previous circle-profile registry. The inspected corpus
miner `scripts/sjis_corpus_combos.py` explicitly indexes idioms, touching
bigrams/trigrams, nearby vertical pairs, bands and whitespace—not this page's
part/row hierarchy as whole reusable constructions. This establishes a
discovery/indexing gap, not absence of AAHub component references, proof that
the statistical corpora exclude it, or an attribution to any recovered editor.

The skill's AAHub source front door now identifies the page, row sections and
selected exact locators. No447-entry viewer import is claimed or performed in
this bounded discovery answer. Existing53 ROUND records and all prior evidence
remain unchanged. A future intake should preserve original group boundaries,
whole multi-row passages, spaces and source indices rather than mine this only
as popular adjacent characters. The row families do not prove matched LOD
versions, temporal transitions or a runtime recipe. They supply articulation
alternatives after depiction selection; they do not decide which part matters.

## Operator circle profile intake — 2026-10-26

Root personally opened the operator's native My MLT `circle` in signed-in
Chrome: `https://aahub.org/mlts/6zbpnrsgp96r`, 51 entries, dated2026/10/26,
**private draft**, unchanged. Exported UTF-8 through the site's export modal;
the download event hook timed out, but the actual `Downloads/circle.mlt`
arrived and was read. The preserved export is not a browser-storage scrape.
Its header is `2026/10/26 05:03:38`; CRLF bytes are retained unchanged.
Export SHA-256: `4e97009cc050839c8f00df2302439ae6c28232a33cf2198b1259ffbb5fdb0708`.
An independent live DOM/export comparison of all51 entries agreed after only
outer trim and ordered separator joining:101049UTF-16 code units, FNV-1a32
`af3e6eee` (a transport comparison, not a cryptographic identity). The live art
uses CSS family`aahub`,12px/13px rows; it is NOT asserted identical to the
new16px Saitamaar comparisons. A Web Crypto probe was unavailable in the
read-only page scope; no cryptographic DOM digest is claimed.

Root reread ASCII `SKILL.md` (skills HEADb329fbf plus existing dirty changes),
structural vocabulary/tool/round transfer guidance and the MAIN goal's current
publication intake (trueff HEADcd3044621 observed during this task). This task
adds static reference evidence/viewer access, not a renderer iteration. Viewed
all51 native page entries through overlapping screenshots from top to bottom;
read the export's actual glyph rows and focused source rows. Sources and exact
one-based regions personally inspected are enumerated in the registry below.
No GIF was changed/reviewed and no playback or runtime acceptance is claimed.
Keep different caps/returns, nested rim/opening/paper relationships, partially
hidden contours, overlaps/attachments and bounded tone. Reject treating every
example as `γ⌒ヽ`/`乂__ノ`, as independent circle stamps, or as closed empty
outlines. Do not import a thick architectural band onto every rounded subject.

**Source identification:** whole-text comparison against13,981 archived AAHub
pages found exact decoded original text for all51 entries. Only outer
whitespace is ignored for matching; interior whitespace and fullwidth/halfwidth
forms are not normalized. There are45 distinct drawings and six duplicate-save
pairs: `[0,1]`, `[5,6]`, `[8,9]`, `[19,20]`, `[21,29]`, `[25,26]`.
Profile35 occurs in corpse101 and human/mob10-261; profile40 in laboratory26
and ruins141. Both occurrences are retained, not falsely resolved to one artist
or publication. Profile positions and original archive `aa[index]` values are
different zero-based namespaces; neither is asserted to be a live post ID.

The canonical machine-readable owner is
[profile_circle_evidence.v1.json](../assets/glyphs/contextual/profile_circle_evidence.v1.json).
Each of45 records identifies its exact rounded passage, quoted glyphs,
interpretive retained relationships, all profile positions, original category
URL/indices, archive hashes, full raw/decoded TXT and image provenance.
Originals/export and separately labelled comparison PNGs are packaged under
[profile-circle-20261026](../assets/glyphs/contextual/profile-circle-20261026/).
The new rasters are **Saitamaar16px,17px-row comparisons from the original TXT**,
not recovered original PNGs, original-browser pixels or inferred font parity.
The original native PNG pairing remains unavailable in this intake; the live
page was personally viewed independently. Source authors/editor workflows
remain unverified. Operator-selected membership is not an invented rectangle
annotation or blanket approval of every mark.
Root also opened newly packaged comparison PNGs15,28,31,34,37,41,43,50 at
original pixel resolution alongside their actual TXT-derived passages, checking
the ring of cells, perspective band, scallops, clustered fruit, vessel returns,
cylinder orientations, nested eyes and berries. Those are new comparison
images, not retroactive claims of recovered originals.

The source curation/producer is
[`scripts/profile_circle_intake.py`](../scripts/profile_circle_intake.py):
`--write --mlt PATH` owns only the profile evidence snapshot/artifact directory.
Viewing validates packaged hashes without the private profile, archive or font.
The viewer's **ROUND CONSTRUCTIONS** axis (`--mode round`) now exposes all45
profile drawings plus the unchanged eight operator crops,53records total;
CONTEXT and COMBOS discover them too. Native-pixel mode/panning distinguishes
the original crops from new comparison renders. Detail panes show source rows,
profile positions, duplicate saves, every original match and interpretation
limits. No converter/tool overlap is invented for the new examples.

Coverage includes compact/tall rounds with different returns, domed caps,
thick/receding/carved arches, nested stained-glass cells, perspective ellipses,
vessels/cylinder ends, scalloped lobes, long lost-and-found envelopes,
overlapping fruit/berries, eye/iris/pupil/highlight rings, fur-carried turns,
crescents and interrupted openings. The skill's source index and structural
reference now route these cases; the prior eight crops and cup remain intact.
This is still-reference construction evidence, **not a fixed runtime template
catalog or proof of temporal scale insertion**.

Existing unpublished viewer/audit and skill work was preserved. The morphology
checkout was0ahead/1behind after fetch (remote04429ed changes README); this task
does not edit README, merge, commit or push unrelated work. Verification results
are recorded here after execution, not inferred from inventories.

Verification:30 focused tests pass across `test_profile_circle_intake`,
`test_operator_construction_crops`, `test_operator_reference_sources` and
`test_construction_tool_mapping`. They check all51 ordered profile positions,
six duplicate pairs,45 complete originals, verbatim focused rows/fragments,
raw/decoded identity, explicit comparison-image provenance, both multi-source
bindings,53-record discovery and cache-free CLI. The initial run failed one
old CLI assertion still expecting8total records; changed it to53 while retaining
all original crop/source/ambiguity checks. It was not an artwork failure.
Both ROUND and CONTEXT dumps expose the new entries; COMBOS uses the same
tested loader. Root ran the actual curses viewer in a PTY, selected through
to profile50, toggled native pixels, panned to x160 and scrolled, then quit
normally. Displayed53records and the explicit NOT ORIGINAL PNG comparison
label were observed. No detached shell remains from that UI check.
`git diff --check` passes for morphology and the changed ASCII skill paths.
These checks establish reference transport/viewer behavior, not renderer art
quality or animation acceptance. No commit, push or profile publication was
requested/performed in this task.

This standalone implementation was extracted from `rikiyanai/asciicker-Y9-2`
at commit `242ecba44f76ed1120dadf06653fd6de47017b7f`.

The glyph-family tooling was refreshed from `rikiyanai/asciicker-Y9-2` commit
`90d2f5edab212a9a1ecb9ec5d7161066047c7810`, then the standalone viewer's
read-only hardening was re-applied.

The 2026-09-08 seam-analysis refresh imports committed source from
`rikiyanai/asciicker-Y9-2` through `7a87dcd0dbfa99520803794e6ab46046a744b2ee`
plus the same checkout's observed working-tree corrections for the U+00B4
stair-step glyph and cell-feature cache builder. The
standalone wrapper keeps generated caches under `.run/` and does not package the
Asciicker runtime.

## Packaged owners

The extracted package includes these source owners:

- `scripts/compile_glyph_manifest.py`
- `scripts/fl4482_font_chain.py`
- `scripts/generate_glyph_shape_catalog.py`
- `scripts/glyph_audit.py`
- `scripts/glyph_combo_candidates.py`
- `scripts/glyph_combo_gallery.py`
- `scripts/glyph_combo_mine.py`
- `scripts/glyph_run_walker.py`
- `scripts/sjis_corpus_combos.py`
- `scripts/glyph_seam_index.py`
- `scripts/glyph_cell_features.py`
- `scripts/glyph_cell_pairs.py`
- `scripts/glyph_families_viewer.py`
- `scripts/glyph_features.py`
- `scripts/glyph_morphology_browser.py`
- `scripts/glyph_skeleton.py`
- `assets/glyphs/authored/glyph_combinations.v1.json`
- `assets/glyphs/corpus/aahub_aa003_train.sjis_combos.v1.json`
- `assets/glyphs/authored/stone_story_tutorial_plates/01-sacrificial-pit-layers.txt`
- `assets/glyphs/authored/stone_story_tutorial_plates/02-poison-adept-walk-cycle.txt`
- `assets/glyphs/authored/stone_story_tutorial_plates/03-styles-fonts-alphabet.txt`
- `assets/glyphs/authored/stone_story_tutorial_plates/04-lines-materials-antialiasing.txt`
- `assets/glyphs/authored/stone_story_tutorial_plates/05-depth-dithering-shadows.txt`
- `assets/glyphs/authored/stone_story_tutorial_plates/06-animation-subtractive.txt`
- `docs/research/ascii/glyph_audit/saved_families.jsonl`

## Packaged review artifacts

- `docs/artifacts/glyph_combo_gallery.html`
- `docs/artifacts/SHA256SUMS`

These are generated review snapshots, not source owners. The canonical local
working outputs remain ignored under `.run/glyph_audit/`.

The family viewer differs from its source copy through deliberate read-only hardening:
the standalone removes the key that appended a selected family to
the tracked `saved_families.jsonl` registry. Rendering, navigation, animation,
filtering, and family discovery remain available.

## Registry update

The saved-family registry retains its original 81 nonblank extracted rows and
now includes 15 additional rows observed in the Y9-2 source checkout at
revision `54f0c8b2c256fd41d6dcb9e1b369d8b41235e31e` on 2026-08-31. The source
checkout was dirty when observed, so these rows are recorded as source-artifact
evidence rather than attributed to a clean committed source revision.

Twelve additions use the existing `cycle` family vocabulary. Three additions
use `stroke`; they are retained for evidence but are not represented as a
current interactive axis in `glyph_families_viewer.py`.

Public-facing wording and diagnostics may differ from the source extraction so
they describe behavior directly instead of carrying private development labels.
Those wording changes do not change the font identities or the morphology
algorithms.

The 2026-09-08 refresh adds the CJK Strokes dir8 exception, the distraction
metric, the authored combination dictionary, and the exhaustive useful
combination candidate enumerator. These are offline review tools only.

The seam-analysis refresh adds as-positioned cell features, pair/composite seam
measurement, the measured HTML combination gallery, and `glyph_families_viewer`
`--mode seam`. The standalone `./run-families.sh` command builds those caches on
first interactive launch and then opens the read-only viewer.

The run-walker refresh adds the packaged Stone Story tutorial plates, the
`glyph_combo_mine.py` usage counter, the whole-repertoire `glyph_seam_index.py`
pair index, and `glyph_run_walker.py` for variable-length beside and stacked runs. The
2026-09-08 follow-up sync imports the relation-aware stacked-run walker from
`rikiyanai/asciicker-Y9-2` through
`24dc777cf9ab4a99b3020c4438dd228b9cd486d2`, while preserving the standalone
viewer hardening and packaged Stone Story plate paths. A later same-day wrapper
fix keeps each run file as a separate gallery section and rebuilds stale length-3
Unicode/Kana/CJK/Arabic run caches to length 4. These remain offline exploration
tools; no Asciicker runtime source is packaged.

The family-viewer UI now reserves `AUTHORED` for the nine seed combinations and
uses `COMBOS` for the complete useful-combination review surface: authored seeds,
mined tutorial-plate usage, measured seam pairs, and generated Unicode run
buckets. The direct Python entrypoint opens on `COMBOS` first when launched
without arguments.

The 2026-09-08 D42.8 review sync keeps that standalone browser contract intact.
It records the Stone Story tutorial alphabet as 25 basic marks plus 4 extended
marks, and treats runtime `combo_hits` from Asciicker's seam-DP harness as a
candidate-transition diagnostic rather than selected or rendered run usage.
That runtime metric is not packaged as an explorer surface.

The later D42.10 review sync did not import Asciicker runtime Pieta media or the
prototype pack-v2 font routing into this repository. Those artifacts prove the
runtime contour-selection experiment, while this standalone package owns glyph
and combination exploration. The only added artifact here is the static combo
gallery snapshot generated from the standalone explorer data.

The D42.10 doc-hygiene follow-up also records the measurement boundary between
this repository and the current Godot target. Standalone combo/seam data is
measured on the pinned font-chain terminal profile: 8×16 half-width cells and
16×16 full-width cells. The Godot native terminal now targets 16×32 half-width
cells, with intact 32×32 full-width masks spanning two adjacent tall cells, and
keeps orthographic and perspective election/proof conditions separate. Therefore
standalone families are candidate-discovery evidence only; runtime thresholds,
D_SM radii, altitude bands, and run offsets require a cell-unit rebase before
Godot consumption.

Font identities and licenses are recorded separately in
[font-provenance.md](font-provenance.md).

## Corpus-derived Shift_JIS combinations (2026-09-27)

`scripts/sjis_corpus_combos.py` is new code in this repository, not an import.
It scales `docs/research/ascii/sjis_aa_skill_audit/aa_slug_stats.py` from one
AAHub page to every training slug of the private ascii-art-archive snapshot
`3687cc564d3f542a3aaaea98b351713b360599f4`. The screenshot converter's
`data/aahub_split.json` (sha256 `d61d856f…a8d500`) decides which slugs are
training. `assets/glyphs/corpus/aahub_aa003_train.sjis_combos.v1.json` is its
output. It holds counts, and rows rendered in Saitamaar (font sha256
`8f8c9b6e…35890`); no archive text is copied into it beyond combinations of
at most three glyphs and band samples of at most 12.

## Contextual construction evidence (2026-10-23)

`assets/glyphs/contextual/shallot_native_contexts.v1.json` is a separate curated
evidence owner, not regeneration of the AA-003/AA-004 count files above. It
includes bounded longer/multi-row source excerpts, original row locators,
source hashes, regional operator-label scope and selected ordered turntable
glyph records. Its eight records retain unassigned and text-only candidates
alongside paired PNG/TXT witnesses. Exact local/private source paths document
origin; their availability on another installation is not promised.

The viewer's `context` mode and `combo` integration expose those relationships.
Terminal text preserves source codepoints but does not reproduce proportional
Saitamaar spacing; use paired native art for visual review. Neither record
membership, corpus recurrence, old renderer limits nor a whole-piece verdict
establishes a mathematical curve family, runtime implementation or acceptance.
`scripts/tests/test_contextual_combo_evidence.py` checks provenance and
source-passage consistency when the private source files are available.

## Native pattern intake (2026-10-23)

The operator supplied the stroke-bundle stdout from session
`f84bdfc6-58ab-4abb-bdf3-87932b50e456`. The surviving `bundles.py` and
`glyphcheck2.py` were inspected; their SHA-256 identities and the source-font
identity are retained in `assets/glyphs/contextual/saitamaar_pattern_intake.v1.json`.
All 47 supplied bundle rows reproduce with that pinned Saitamaar font, including
duplicate observations. The original term "strokes" denotes 8-connected ink
components; the viewer corrects that label without altering the raw stdout.
PCA describes a component's major axis, not its constituent pen strokes.

`scripts/saitamaar_pattern_intake.py` supplies a maintained reproduction and
native-advance raster builder. Its declared output is
`assets/glyphs/contextual/saitamaar_pattern_evidence.v1.json`; both input and
generator hashes are checked before viewing. The tracked rasters make the
comparisons viewable without those temporary scripts or an external font.
No font bytes are newly bundled. No claim about another renderer is imported.
Tone/curve combination layouts are explicit comparison proposals derived from
the supplied target spellings, not source-region approvals or motion evidence.

## README recording refresh (2026-10-23)

The two README GIFs were re-recorded from the actual terminal tools using their
maintained VHS tapes in `docs/recordings/`. The morphology browser recording
inspects U+31D6, ノ, 川 and ﾘ in its font-chain raster profile. The family recording
uses the native-pattern axis: parallel and vertical bundles, crossing forms,
curved-return combinations and multi-row tone columns. Startup/exit shell screens
are hidden; these are tool demonstrations, not renderer or artwork acceptance.
Both outputs were decoded and sampled at two-second intervals for visual review.

The operator approved the displayed native-pattern demo; its GIF is retained
unchanged (SHA-256
`66a036f299ae3d25299e61c0e8132739bf0a7f085f1fade1c35b96bb373d9c26`).
A separate `glyph-ramps-and-curves.gif` records the existing `glyph_audit.py anim`
CLI: U+1686–U+1689 (22, 28, 34, 40 ink pixels), U+2514/U+2570, and
U+30EC/U+3057. These are explicitly selected comparisons in the raw 16×16
font-chain profile, not newly discovered clusters, interpolation, native
Saitamaar measurements, or evidence of feature-anchored runtime refinement.
The 11.68-second output was fully decoded, and sampled frames were inspected
for all four ramp steps and both members of each corner/hook comparison.
The two earlier GIF hashes were verified unchanged after recording.

## Circular-construction coverage check (2026-10-23, before intake)

The operator asked for actual AAHub circular/rounded constructions involving
more than the previously cited cap and lower-return idioms, specifically
`メ/ﾒ`, `イ/ｲ`, `ノ/ﾉ`, punctuation and an unidentified kanji. Do not identify
that kanji by guesswork or equate a glyph's presence with a circular use.

At `79cff43`, direct inspection of `scripts/sjis_corpus_combos.py` shows that
`is_stroke` rejects `メ` and `ﾒ`. This excludes them from the mined touching
pairs, triples and vertical stacks. The tracked AA-004 `viewable` list contains
zero entries with either glyph; it contains 1 with `イ`, 2 with `ｲ`, 4 with
`ノ` and 5 with `ﾉ` (entries containing the character, not occurrence counts).
Those counts establish packaged availability only, not circular depiction.
The native-pattern axis separately includes `メ/ﾒ` as whole-glyph comparisons;
it does not thereby preserve their source-context combinations. The existing
`aahub-rounded-cap-exemplar` preserves a `/⌒ヽ` passage with PNG/TXT provenance,
not a comprehensive circle-construction collection.

The requested Luna review confirmed a broader rounded-head source,
`ningen-mobu-09/res91`: paired PNG/TXT inspected, with `メ` on row 1's
upper hair contour, `ノノ` on row 2, and `ｲ` on row 8. `彡` and `州` also
occur in the hair mass, but neither identifies the operator's forgotten kanji.
The parent additionally inspected the paired PNG/TXT for these two controls:

| Source in `/Users/r/Projects/ascii-art-archive/collections/aahub/` | Observed construction | Whole passage in the viewer at `79cff43`? |
|---|---|---|
| [ningen-mobu-09/res91.png](/Users/r/Projects/ascii-art-archive/collections/aahub/ningen-mobu-09/res91.png), [TXT](/Users/r/Projects/ascii-art-archive/collections/aahub/ningen-mobu-09/res91.txt), rows 1–8 | Rounded portrait/hair contour involving `メ`, `ノノ`, `ｲ` and neighboring rows; not a universal meaning for those glyphs. | No. The AA-003 slug aggregate is not a packaged res91 source passage. |
| [yasai-kudamono/resK-185.png](/Users/r/Projects/ascii-art-archive/collections/aahub/yasai-kudamono/resK-185.png), [TXT](/Users/r/Projects/ascii-art-archive/collections/aahub/yasai-kudamono/resK-185.txt), rows 1–20 | Round watermelon: punctuation traces much of the rim, stripe constructions include `ｲ` and `州/洲`, and row 20 has `ﾒﾌ` where a stripe reaches the lower rim. Interior striping is not interchangeable with the outer contour. | No. |
| [bakuhatsu-kemuri/resK-72.png](/Users/r/Projects/ascii-art-archive/collections/aahub/bakuhatsu-kemuri/resK-72.png), [TXT](/Users/r/Projects/ascii-art-archive/collections/aahub/bakuhatsu-kemuri/resK-72.txt), rows 1–8 | Open-paper circular ring built across rows from shallow punctuation/horizontal arcs, diagonals, vertical sides and a small cap; not one repeated curve glyph. | No. The existing source-context record is resK-147, not resK-72. |

These checks correct the earlier broad availability claim: the original archive
contains the examples, but the viewer at `79cff43` did not package these full
contextual constructions as directly viewable reference families. No remembered
kanji was identified conclusively. This initial check was documentation-only;
the subsequent intake below supersedes its availability result.

## Portable AAHub round-reference intake (2026-10-23)

**Operator-rejected selection; uncommitted and not pushed.** The operator
rejected these examples after inspection. The selection substituted rounded
subjects and scattered glyph occurrences for the requested local combinations
that construct circular contours. Packaging exact bytes and passing viewer
tests did not validate that selection. Do not cite this batch as confirmed
coverage of the requested circle-construction vocabulary. The unidentified
kanji remains unresolved. The following records retain what was investigated
and built, not a recommendation or approval to ship it.

At the operator's request, seven byte-identical native PNG/TXT pairs are now
packaged under `assets/glyphs/contextual/aahub-round-refs/`. The source definition
and generated index are `aahub_round_refs.sources.v1.json` and
`aahub_round_refs.v1.json` in the parent contextual directory. The maintained
producer `scripts/aahub_round_refs.py --write` copies only those declared pairs
and writes that index. Read-only loading verifies definition and pair SHA-256
identities; viewing needs neither the original archive nor an external font.

The first three sources are the portrait, watermelon and ring recorded above.
The explicitly requested Luna follow-up inspected four additional native pairs:

| Source | Observed relationship and limits |
|---|---|
| `yasai-kudamono/resK-232`, rows 1–15 | Raised stem/calyx, rounded shoulders, sides and lower arc; a tomato-section item per the archive heading, not an artist-intent label. |
| `jitensha/resK-01`, rows 7–20 | Two rounded punctuation-band wheel rims and their hubs/frame. Parent text/image review refined the initial dot/dash-only description; the rims also use colon/period bands and sloped returns. No live URL was established from its manifest. |
| `shingu-butsugu-mingeihin-zou/res373`, rows 1–35 | Tapered oval/teardrop enclosure around the figure, then pedestal. Repeated `非` is inside the enclosure, not the outer contour or an identification of the forgotten kanji. |
| `shingu-butsugu-mingeihin-zou/res424`, rows 2–24 | Nested head, veil and shoulder arcs, including upper-turn `イ`; interior punctuation is distinct from the outer boundary. This exact archive pair is retained separately from the older annotated S#424 artifact. |

The parent inspected all seven native pairs, compared the original three with
their live AAHub passages, and retained the narrower observed roles rather than
promoting glyph co-occurrence to circular meaning. All original PNG and TXT bytes
are preserved; no font bytes were added. Package paths and direct PNG/TXT links
are in the README's round-reference table.

`./run-families.sh --mode round` opens the new **ROUND REFERENCES** axis without
building discovery or seam caches. The same records appear under **CONTEXT
EVIDENCE** and **COMBOS**. Its labelled overview is integer ink pooling, not native
glyph-fit evidence. `v` selects a 1:1 native-pixel viewport, `h/l` pans, and `[/]`
scrolls the image and exact source text/provenance. Native pixels are not
resampled, rotated or respelled in the terminal font. This addition does not
change the skill, renderer or historical AAHub corpus measurements/filter.

### Chrome receipt and verification scope

The original three live pages are open in Chrome: 人間・モブ09, 野菜・果物 and
爆発・煙. Initial historical `#res` fragment navigations returned `undefined`;
using AAHub's live search and selecting the matching page loaded each correctly.
The exact portrait, watermelon and ring text was located and brought into view,
and the resulting screenshots were inspected. Page URLs are retained without
invented post anchors; archived piece IDs and pair hashes identify the drawing
independently of live numbering. A local `file:` navigation was rejected by the
browser policy and was not bypassed.

The new tests check all seven source pairs, exact TXT rows and focus strings,
archive-byte reproduction where available, bounded labelled overviews, pixel-
exact native panning, all discovery surfaces, and cache-free CLI/wrapper dumps.
The real TUI was exercised through a 9.84-second VHS capture under the ignored
`.run/glyph_audit/round-reference-check.*` outputs. All seven overviews plus
native and panned views were sampled and visually inspected; the GIF fully
decoded. This is viewer verification, not artwork or renderer acceptance.
All 197 tests passed across the repository's twelve test modules (31 contextual/
pattern/round-reference tests, 68 cell/combination/export tests, and 98 directed/
distraction/run/corpus tests). The three existing README GIF hashes were checked
unchanged during this intake.

## Original AAHub reference index — operator's eight crops and cup (2026-10-24)

**Current source locator, updated after the parallel Luna search:** all eight
local crop constructions now have matched source references, and the complete
cup has its exact original text. Seven crops have a single full-artwork source;
**crop 04 matches a motif shared by three artwork variants**, so its unique
variant and repeated left/right occurrence are not asserted. Saving a crop alone
was not sufficient; the new bindings follow full-page image search plus parent
inspection of the actual crop and corresponding archived glyph passages.

The machine-readable owner is
[operator_reference_sources.v1.json](../assets/glyphs/contextual/operator_reference_sources.v1.json).
Its producer `scripts/operator_reference_sources.py --write` rechecks the church
source bindings and all three shared-motif variants against the original compressed archive, and rechecks
the **complete cup drawing** against its own AAHub archive. It retains original
page URLs, zero-based archive indices, source/crop paths and SHA-256 identities.
The viewer's source panes expose `reference registry path` and `original
reference status`; screenshots and full original text are separate fields.

**Correction, 2026-10-27 — crop 03 rebound.** Crop 03 shows `γ⌒ヽ'´` above
`{　　　 }` brace sides. That is archived church `aa[121]` rows 2–3
(相州戦神館學園 八命陣（聖堂）), not Assisi `aa[36]` rows 7–8 (`γ⌒ヽ` above
`乂__ノ` on a cornice), which this section originally bound it to. The binding was
corrected in `operator_construction_crops.sources.v1.json` and the producers
re-run (`operator_construction_crops.v1.json`, `operator_reference_sources.v1.json`,
`construction_tool_mapping.v1.json`, and the records of `windows_aa_code_audit.v1.json`).
Assisi `aa[36]` stays packaged as `church-036.txt`; findings below that quote its
text (`γ⌒ヽ` / `乂__ノ` overlaps with Orinrin palettes 22/24, AAJ coverage, upstream
MLT line 939) remain true of that text, but they are not findings about crop 03.
The upstream MLT line of `aa[121]` was not rechecked in this correction.

| Operator example | Preserved exact supplied crop/text | Original AAHub artwork and source binding |
|---|---|---|
| **Cup, steam, plate and reclining character** | [Complete exact drawing](../assets/glyphs/contextual/aramaki-cup-plate-176.txt), all 21 rows | **Matched**: [荒巻スカルチノフ](https://aahub.org/mlt/e8e2f681204d649ea2033d2f62399a04), archived `aa[176].value`. Rim/side/return rows 5–14; plate/context rows 15–21. No exact original native PNG packaged. |
| Crop 01 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-01.png) | **Matched**: [church page](https://aahub.org/mlt/2f0353dc8e23bde120d1c050746f937c), archived `aa[161]`, MTG Godless Shrine / `ＭＴＧ 神なき祭壇`; [complete original text](../assets/glyphs/contextual/operator-constructions/church-161.txt), [raw text](../assets/glyphs/contextual/operator-constructions/church-161.raw.txt), rows 11–13: `ｧ宀v`, `弋__人`, `∧`. |
| Crop 02 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-02.png) | **Matched**: [church page](https://aahub.org/mlt/2f0353dc8e23bde120d1c050746f937c), archived `aa[165]`, Karnak; [complete original text](../assets/glyphs/contextual/operator-constructions/church-165.txt), [raw archived text](../assets/glyphs/contextual/operator-constructions/church-165.raw.txt). Crop passage rows 7–10. |
| Crop 03 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-03.png) | **Matched (corrected 2026-10-27)**: [church page](https://aahub.org/mlt/2f0353dc8e23bde120d1c050746f937c), archived `aa[121]`, 相州戦神館學園 八命陣（聖堂）; [complete original text](../assets/glyphs/contextual/operator-constructions/church-121.txt), [raw archived text](../assets/glyphs/contextual/operator-constructions/church-121.raw.txt). Crop passage rows 2–3: `γ⌒ヽ'´` / `{　　　 }`. Previously mis-bound to Assisi `aa[36]` rows 7–8. |
| Crop 04 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-04.png) | **Shared motif matched, not a unique variant**: same church page, rows 6–7, `（(⌒Y⌒)）` / `)Ｉi(`, in [aa[105] wedding](../assets/glyphs/contextual/operator-constructions/church-105.txt), [aa[106] wedding without people](../assets/glyphs/contextual/operator-constructions/church-106.txt), and [aa[107] ordinary-church variant](../assets/glyphs/contextual/operator-constructions/church-107.txt). Each repeats the motif twice. All three full original texts and raw counterparts are packaged; none is claimed to be uniquely identified by this crop. |
| Crop 05 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-05.png) | **Matched**: same church page, archived `aa[97]`; [complete original text](../assets/glyphs/contextual/operator-constructions/church-097.txt), [raw text](../assets/glyphs/contextual/operator-constructions/church-097.raw.txt), rows 4–7: `(　)`, `/⌒Ｙ`, `乂__ﾉ`, `しく__`. |
| Crop 06 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-06.png) | **Matched**: [church page](https://aahub.org/mlt/2f0353dc8e23bde120d1c050746f937c), archived `aa[73]`, church basement; [complete original text](../assets/glyphs/contextual/operator-constructions/church-073.txt), [raw archived text](../assets/glyphs/contextual/operator-constructions/church-073.raw.txt). Crop passage rows 7–17. |
| Crop 07 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-07.png) | **Matched**: same church page, archived `aa[57]`, Poland / Kraków St Mary's Church; [complete original text](../assets/glyphs/contextual/operator-constructions/church-057.txt), [raw text](../assets/glyphs/contextual/operator-constructions/church-057.raw.txt), rows 12–14: `(__)`, `γ⌒ヽ`, `乂__ソ`. |
| Crop 08 | [Exact screenshot](../assets/glyphs/contextual/operator-constructions/crop-08.png) | **Matched**: same full original `aa[57]` as crop 07; [complete text](../assets/glyphs/contextual/operator-constructions/church-057.txt), rows 9–14, including upper `γ⌒ヽ` / `{　　　}` / `乂__乂` and the lower neighboring round. |

Archive indices above are **zero-based local `aa` array positions**, not verified
current live post IDs. No guessed `#post` anchors were added. The additional
[complete Milan church text](../assets/glyphs/contextual/operator-constructions/church-027.txt)
is preserved, but is not falsely assigned to an unresolved crop.

**Cup provenance:**
`/Users/r/Projects/ascii-art-archive/collections/aahub-mlt/e8/e8e2f681204d649ea2033d2f62399a04.json.gz`,
`aa[176].value`; packaged full drawing SHA-256
`8a9030fade504f4033854e98d677830aecdf5b884cbd2df5f48e8b4c7e745808`.
The contextual record remains `aramaki-cup-plate-surface-following-tone` in
`assets/glyphs/contextual/shallot_native_contexts.v1.json`, with the operator's
positive explanation verbatim. The related food-page cup with **rice** is a
different drawing and is **not** substituted for this reference.

Verification after source matching: **37 focused tests passed**, covering the nine individual source
entries, original archive equality, complete cup identity, unchanged crop hashes,
explicit unresolved statuses and viewer links. `git diff --check` passed. This
is archive-source verification, not a new native-image or visual-quality claim.
The public cup page returned the JavaScript-required shell to the web reader;
the available Chrome binding could not be used for new live-page confirmation.
The exact source match is therefore grounded in the inspected saved archive.
Source-discovery candidates, if any, are not admitted by image-match score alone.

## Operator-supplied cup/plate tone example (2026-10-23)

The operator supplied the complete cup, steam, plate and reclining-character
drawing and explicitly called it a positive example of sparse dots **together
with directional multi-stroke glyphs that hug/bend with the surface**. The exact
text is preserved in `assets/glyphs/contextual/aramaki-cup-plate-176.txt`; the
source-context owner is `aramaki-cup-plate-surface-following-tone` in
`shallot_native_contexts.v1.json`. This is separate from the rejected seven
round-reference candidates and must not be used to rehabilitate that selection.

An exact text match was found at `aa[176].value` in the local AAHub
`e8e2f681204d649ea2033d2f62399a04` (荒巻スカルチノフ) archive. The stored file
SHA-256 is `8a9030fade504f4033854e98d677830aecdf5b884cbd2df5f48e8b4c7e745808`;
the LF-trimmed source-text SHA-256 is
`2e97412f21e7dece93d4019afc548c6df9d749f3450920a95a9e0580dee08b28`.
The index is a zero-based archived array index, not an asserted live post ID.
The original operator explanation is retained verbatim in the context record.

The important combination is not "dots make tone." Rows 5–14 tie the upper rim,
sparse-to-denser punctuation, directional `彡` side marks, and changed `彳`/`ジ`
lower returns to the same form. Rows 15–21 retain the plate ellipse, paper and
shadow as neighboring context. These are observed relationships, not a universal
brightness-to-glyph rule or evidence of a renderer implementing them.

The related `tabemono-01/resK-182` native PNG was inspected, but it depicts a rice
mound on the plate rather than this reclining character. It is not the exact
paired image and is not attached as one. The new record is therefore honestly
text-only until the exact variant's native image is preserved. The statue and
church/architecture pages requested by the operator are open in Chrome under
their verified page titles; no new circle-example approval is claimed.
The 14 contextual-evidence tests pass, including exact archived-text identity,
the distinct plate variant, the operator explanation and the stored row spans.

## Operator-supplied local construction crops (2026-10-23)

The operator supplied eight screenshot crops and three full architectural text
passages after rejecting the rounded-object selection. All eight original PNG
byte streams are now retained in `assets/glyphs/contextual/operator-constructions/`.
These are screenshot witnesses with their actual pixel dimensions and hashes;
no font size, advance lattice or original source-pixel crop coordinates are
invented. The canonical definition/index are
`operator_construction_crops.sources.v1.json` and
`operator_construction_crops.v1.json` in the contextual data directory. Producer
`scripts/operator_construction_crops.py --write` owns only those declared outputs.

The three supplied architectural passages match church-page archived entries
27 (Milan), 36 (Assisi) and 165 (Karnak). Crop 06 additionally identifies archived
entry 73, the Fate/stay night church-basement drawing. All four complete source
texts are packaged, preserving raw `aa[index].value` and HTML-decoded display
text separately; for example, Assisi's raw `&#8561;` must not be silently treated
as literal drawn ampersand text or as byte-identical to the pasted decoded form.
The index pins the archive file SHA-256 and hashes every preserved artifact.

Source correspondences verified by neighboring glyph passages, not inferred
from a rounded subject label:

- Crop 02: entry 165, rows 7–10, column-cap `jI斗-─--ミ`.
- Crop 03: entry 36, rows 7–8, `γ⌒ヽ` above `乂__ノ`.
- Crop 06: entry 73, rows 7–17. The left band changes through `ｲﾆア゜` and
  `/ﾆｱ`; the right changes through `寸ム`, `寸ﾊ`, `∨i,` and `Ⅵｉ` as the arch
  becomes steeper. The kanji **寸** is directly identified in this source, not
  guessed from memory. The central column interrupts the visible arch; the
  cropped drawing does not assert that every stroke belongs to one isolated path.

The exact crop-to-row bindings for 01, 04, 05, 07 and 08 remain unresolved. Their
original images remain viewable, with no guessed Unicode transcription or false
source-page attachment. The supplied Milan text remains available for further
binding rather than being assigned to a crop without evidence.

**This supersedes the rejected selection in the active TUI.** `--mode round`
now opens **CONSTRUCTION CROPS**, loading only these eight supplied witnesses.
They also appear in CONTEXT EVIDENCE and COMBOS; none of the seven rejected
rounded-object candidates is returned by that loader. Overview pooling and
unscaled source-pixel view are labelled separately. The source screenshot is
not retyped in the terminal font; exact source rows remain separate text evidence.
This intake changes neither the skill nor any renderer or historical corpus counts.
The 31 focused crop/context/pattern tests pass. The real TUI was captured under
the ignored `.run/glyph_audit/operator-crop-check.*` outputs and the GIF fully
decoded. Sampled views for crops 01, 03, 06 and 08 plus a panned 1:1 crop-06
viewport were visually inspected. This verifies the viewing path, not unresolved
source bindings or renderer behavior. These changes remain uncommitted.

## Circular construction synthesis and saved Windows tools (2026-10-24)

### What was unresolved, and what the supplied examples actually show

"Unresolved" meant **five exact screenshot-to-source-row bindings**, not an
absence of observable construction. The requested Luna follow-up compared crops
01/04/05/07/08 with the four retained church passages and the suggested statue
archive; it returned no confident additional binding. Keep those five screenshots
viewable without guessing their Unicode. Crops 02/03/06 remain source-matched.
The earlier rounded-object examples were a selection failure, not an explanation
of the operator's requested local constructions.

The following is an observational synthesis, not knowledge of the artists'
unseen workflow or a claim about all AAHub art:

1. **Construct an opening and its turns across rows.** A circle is often made
   from shallow crown/bottom marks, changing shoulders, steeper sides and returns,
   rather than repeated parentheses or a large `O`. The enclosed paper and where
   strokes approach/meet are part of the construction.
2. **Change articulation as the tangent changes.** Crop 06's broad arch uses
   the complete `x≪ニ二ﾆ`/`／二-＞''~` shoulder region, then `ｲﾆア゜` and `/ﾆｱ`
   on the left; the right descends through `寸ム`, `寸ﾊ`, `∨i,`, `Ⅵｉ` toward an
   upright. These are differently shaped whole-glyph combinations cooperating
   along a curved band, not a fixed diagonal repeated down a staircase. Exact
   witness: [church-073 rows 7–17](../assets/glyphs/contextual/operator-constructions/church-073.txt)
   and [crop 06](../assets/glyphs/contextual/operator-constructions/crop-06.png).
   **寸** is identified there; this does not prove it is the operator's formerly
   remembered kanji.
3. **Fit adjacent ink and spaces, not character names.** Assisi's `γ⌒ヽ`
   above `乂__ノ` builds the small round opening from cap/shoulder and lower-return
   relationships. The cross-strokes are part of the intact glyphs, not disposable
   noise. The source's proportional spacing must be retained; terminal columns
   are not a substitute for its native positioning. Witness:
   [church-036 rows 7–8](../assets/glyphs/contextual/operator-constructions/church-036.txt)
   (crop 03 is `aa[121]` rows 2–3, not this passage; see the 2026-10-27 correction).
4. **A curved band is more than one thin contour.** In crop 06, multiple strokes
   establish band thickness/inner and outer turns; the central pillar interrupts
   its visibility. Treating every character as a single isolated centerline loses
   that cooperation. The other supplied crops also show paired lobes, narrowed
   meetings and stacked rounded openings; their exact text remains unassigned.
5. **Surface-following tone uses both sparse and directional marks.** The
   operator's cup example combines dot/colon/semicolon fields with `彡`, then
   changed `彳`/`ジ` lower returns, next to the rim and protected paper. Density
   alone cannot describe the orientation or surface turn. This is the separately
   preserved [cup/plate witness](../assets/glyphs/contextual/aramaki-cup-plate-176.txt),
   not an exact paired raster or a universal dithering rule.

### Recovered saved patterns, not newly invented presets

The packages were already saved in `/Users/r/Desktop/shift_jis_research/` and
extracted in `inspection-20261015/`. Shallot's existing evidence owner had already
recorded the static inspection and 40 motifs. This turn directly rechecked the
saved files and made portable text evidence available here instead of repeating
that earlier report as a new discovery. No PE/installer was executed.

`scripts/windows_aa_intake.py` pins AA Judgment's executable SHA-256 to
`891dc66d0fe134e0002c7cfb1e296dec407ccb0afb0253418d77741b33756fb5`.
It reads the PE section table, recognizes the bounded Delphi compare/assign
instruction chains and decodes their referenced AnsiStrings. **All 41 builder
mappings agree with the first 41 output mappings**: 40 multi-character candidates
plus a separate ideographic space. A 42nd output-only substitution maps ASCII
space to underscore; it is not counted as a matching-template motif. The retained
JSON contains literal strings, codepoints and instruction/string addresses.
This is a build-pinned extractor, not a general decompiler or a full port.

All 40 recovered strings:

| | | | |
|---|---|---|---|
| `__` | `,-^` | `^-,` | `..` |
| `.;` | `;;` | `ll` | `lll` |
| `^)` | `(^` | `ﾟl` | `lﾟ` |
| `...` | `^^^` | `^^` | `.-` |
| `-.` | `--` | `-^` | `^-` |
| `.l` | `l.` | `./` | `.ヽ` |
| `:l` | `l:` | `,,` | `..l` |
| `l..` | `.／` | `.＼` | `li,` |
| `ﾞ､` | `｀､` | `-､` | `ﾟ｡` |
| `ﾞ:､` | `.｡` | `｡.` | `,il` |

Lowercase `l`, ASCII `i`, halfwidth punctuation and fullwidth slants are distinct.
These are small local mask candidates, **not the artist's circular/architectural
dictionary**. The saved Orinrin brush groups are `.,:;`, `l|`, and `ニ三`, including
variants with trailing spaces and `彡`/`ミ`. Its broad insertion palette and three
multiline user items are preserved too. The bundled lettering sets have 10
numeral, 85 hiragana/punctuation and 91 katakana/punctuation entries. The fourth
top-level AST (packaged as `lettering-3.ast` for deterministic inventory order)
is an **illustrated manual with 36 tags, not another lettering preset set**.
Raw CP932 bytes and strict UTF-8 decodes are both retained, with separate hashes.
No template appearance in its intended Windows font was certified.

### Tracing: recovered mechanism and limits

**AA Judgment — automatic local image matching.** Directly inspected pinned
native disassembly at the builder, source-sampling, scoring and output ranges:

- `0x45065b–0x450ad7`: substitute short combinations before rasterization.
- `0x450ad7–0x450c2a`: measure/draw the native text candidate and sample its
  black pixels into 192-byte slots, 16 pixels high and at most 12 sampled columns.
- `0x451a2d–0x451b08`: sample 12 columns × 16 rows at the current image position;
  integer grayscale `(3R + 6G + B)/10`, then compare with the black-level threshold.
- `0x451ec0–0x452307`: compare candidate and source masks. Dark/dark and white/white
  matches earn rewards; missing source ink and added ink incur separate penalties.
  Density/width, mode and sharpness affect weights/normalization. This is not
  average-brightness-only matching. A complete scorer-equivalent port has **not**
  been implemented or tested here.
- `0x452805–0x45291e`: append the selected text, measure the accumulated row's
  native width, and continue from that horizontal position; row pitch is 17 pixels
  proportional or 16 monospaced. Blank/tone shortcuts also exist. The inspected
  handler is sequential local fitting, not evidence of cross-row opening/junction
  preservation or feature-anchored animation.

**Orinrin — actual source found and retrieved.** Its saved readme explicitly
points to GitHub; the author's [upstream repository](https://github.com/SikigamiHNQ/OrinrinEditor)
was located. Four original source files were retrieved at commit
`f5dd6da43198eccbf58fbe2eec71ebe8c7fdb874` (Ver0.341), as raw CP932 and decoded
UTF-8, with GPL text and a hash manifest. They were not compiled. Source/binary
reproducibility is not established merely by their matching version label.

- `TraceCtrl.cpp:930–953` adjusts contrast, gamma, gray mix and rotation;
  `:997–1030` positions, scales, optionally mirrors/flips and blits the image into
  the view. It does **not** choose glyphs in these routines. Its tracing mechanism
  is a manipulable underlay for manual construction, not automatic vectorization.
- `LineTemplate.cpp:838–943` reads `[ListName=...]` groups and passes each intact
  line to the template callback; `BrushTemplate.cpp:584–605` selects a brush item
  and calls `ViewBrushStyleSetting`. This establishes reusable textual insertions,
  not a hidden curve synthesizer.
- `DocAdjustant.cpp:172–195` exchanges one 11-dot fullwidth space for two 5-dot
  ASCII spaces to reduce a gap by one dot. `:244–295` uses remainder tables and
  Unicode spaces for additional widths. These are that editor's metric assumptions,
  not measurements of Saitamaar or a universal license to alter glyph ink.

**Historical checkpoint, superseded by the bytecode recovery below:** at this
earlier inspection ASCII Justice had manual evidence only. Its saved CP932 manual, rows 103–113,
distinguishes tonal gradation from outline extraction (three line thicknesses)
and quality/speed modes. Its exact scorer had not yet been recovered; do not
assign AA Judgment's algorithm to it because the author is the same.

**Useful transfer:** evaluate intact short combinations in their actual font,
preserve their advances/spacing, and distinguish manual construction over a guide
from local automatic image fitting. The AAHub examples additionally require
multi-row turns, band thickness, openings and meetings—none is supplied merely
by discovering these 40 candidates. No renderer or skill changes were made.

The portable pattern/mapping index and decoded source files are linked in the
README. Three new records are discoverable in CONTEXT EVIDENCE and COMBOS.
Context-only viewing now uses its own codepoint index, so it does not depend on
a private glyph-discovery cache. That fixes a directly observed cache-missing
CLI failure without claiming any new font rasterization.

Verification: **39 focused tests passed** across Windows intake, contextual
evidence, operator crops and native-pattern intake. Checks include direct PE
recovery when the saved original is present, builder/output agreement, exact
CP932/UTF-8 identity and trailing spaces, pinned upstream source/license hashes,
and cache-free context discovery. The wrapper dump returns 20 context records
(12 textual records plus eight operator crops). A real TUI capture exercised
the three new records; its selected brush-pane screenshot was directly inspected.
That verifies textual accessibility, not native Windows rendering or artistic
quality. `git diff --check` passed. No commit or push was performed in this turn.

## AA Judgment browser completeness and further algorithm recovery (2026-10-24)

### All 40 combinations are individually viewable

The previous intake exposed all 40 AA Judgment strings inside one textual
context record. That was not a dedicated per-template morphology view. It is
now supplemented, not replaced, by the **AA JUDGMENT** axis (`--mode aaj`):
40 independently selectable records in builder order, also included in COMBOS
and the default browser. The axis and wrapper bypass discovery-cache creation.

`scripts/aaj_template_intake.py --write` produces only
`assets/glyphs/contextual/aaj_templates.native.v1.json`. It takes the complete
40-entry recovered mapping—not a manually selected subset—and checks the pinned
Saitamaar font hash `592bf6be…b9b3a28`. Each record retains the original string,
codepoints, internal label, executable/string addresses, actual per-character
advances/positions, and a 16px-font / 17px-row thresholded raster. Whole glyphs
are drawn without shape normalization, deformation or replacement. The tracked
pixels make viewing independent of the original font/downloads. Narrow panes
clip the raster with a warning rather than wrapping or stretching it.

**Font boundary:** these are explicitly labelled **Saitamaar comparison rasters**,
not a recovery of AA Judgment's original Windows/MS Gothic bitmap atlas.
Template-text completeness does not establish original-font pixel equivalence
or that these motifs construct the operator's AAHub examples.

### Orinrin: the recovered algorithm is spacing and manual tracing assistance

The pinned `TraceCtrl.cpp` routines inspectably manipulate and display an image
underlay; they do not automatically generate glyph contours. Contrast/gamma/gray
operations are delegated to `imgctl` DLL functions. This task does not claim to
have recovered that DLL's internal filter formulas, or a nonexistent glyph chooser
from the blitting routines. The template parser/brush selector retain intact
textual insertions; the artist remains responsible for their construction.

The reusable algorithm in `DocAdjustant.cpp` has now been transcribed into
`scripts/orinrin_spacing.py`, with the original copyright, source commit and
GPL-3.0-or-later notice retained for that derived file:

- `DocPaddingSpace` / `SpaceWidthAdjust`: start with 11-dot fullwidth and 5-dot
  ASCII spaces; replace one fullwidth space by two ASCII spaces to shrink the
  gap by one dot until an exact representation is found or fullwidth spaces run
  out. `SpaceStrAlloc` fills backward, alternating half/full spaces where possible.
- `DocPaddingSpaceUni`: divide the requested width by 11, emit that many fullwidth
  spaces, then use the exact source remainder table for widths 1–10. Examples:
  U+200A=1, U+2009=2, U+2006=3, U+2005=4, ASCII space=5, U+2002=8,
  U+2007=10; widths 6/7/9 pair a thin space with an ASCII space.
- Both routines reject nonpositive widths. The port preserves that behavior and
  the exact returned text ordering, rather than merely finding any equal-width sum.

Exhaustive checks over widths 1–1000 verify representability/assumed width.
They do not measure those codepoints in Saitamaar or the user's terminal. The
result is an inspectable spacing precedent, not permission to stretch glyphs or
to assume one font's spacing constants in another renderer.

### ASCII Justice: static bytecode recovery succeeded

This supersedes the earlier **manual-only** status. The saved executable hash
remains `e640f35c4ff70506e2db76d2c6bcf83e8670277fd53ad3319f4f50b9a5dc4ac7`.
It contains an unencrypted DPM archive with `start.ax` HSP2 bytecode,
`mjdata14.dat`, `mjnodo14.dat` and help text. Every recovered payload was checked
byte-for-byte against its offset in that pinned executable. The JSON manifest
retains sizes, offsets and SHA-256 identities. No Windows PE/DLL was executed.

The source of [deHSP](https://github.com/xsyetopz/deHSP) was downloaded at commit
`491d12d935758a7563b6588b934247536f185b44`, inspected and built as a native .NET CLI
in the ignored `.run/aa_algorithm_recovery/` workspace. SDK 10's new CA2263 lint
initially failed its warnings-as-errors gate; setting `AnalysisLevel=8.0` rebuilt
the **unchanged** upstream source successfully. Runtime roll-forward used the
installed .NET runtime. The target executable was passed strictly as file data
from an input copy inside that declared workspace. No Wine, target execution,
target installer or LFS operation was used.

The resulting **919-line HSP2 decompilation** is preserved as original CP932 bytes
and a strict UTF-8 decode under `assets/glyphs/contextual/windows-aa/ascii-justice/`.
`ascii_justice_recovery.v1.json` owns the source hashes, label/line ranges, tool
provenance and decoded glyph table. This is recovered decompiler output, not the
author's original source: variable/label names are reconstructed. In particular,
the negative-darkness clamp statements at lines **409 and 515** are malformed.
They remain visibly unchanged; the listing was not silently repaired or executed.

The two original `.dat` files are also retained. They encode 96 slots of 8×16
32-bit masks and 96 density integers. The recovered candidate string maps the
first **93 slots** to ASCII characters; three trailing slots are not mapped.
Reading the first HSP array index fastest and interpreting **0=ink, 1=paper**
gives a decisive check: all 93 mapped masks' black-pixel counts equal their
corresponding density entries. These are original table pixels, not newly
rendered approximations or claims about a Japanese proportional alphabet.

### What ASCII Justice actually computes

The following mechanisms are visible in the recovered listing. They are not
borrowed from AA Judgment:

| Stage | Listing witness | Recovered mechanism |
|---|---|---|
| Layout and vocabulary | lines 20–58, 235–244, 345–350 | Fixed 8×16 cell traversal and a 93-character ASCII candidate map. This is not AA Judgment's proportional multi-character candidate library. |
| Tonal preparation | `label_10/11/12/13` | Weighted RGB thresholding, nearly blank/dense shortcuts, quality-dependent sampling, plus accumulated darkness for later density selection. Fast examines 15 candidates; normal 48; nice 93; highest uses three alignment blocks built from the first 48 candidates. |
| Edge extraction | `label_14`, lines 837–890 | Compare each RGB channel separately between adjacent vertical/horizontal samples; an edge exists if **any squared channel difference > (12×darkness_setting+16)²**. Not Sobel, luminance-only gradient or RGB-vector-length thresholding. |
| Edge thickness | `label_73/76`, lines 891–912 | Mark the comparison's starting pixel, then optionally the next one/two pixels in the positive comparison direction. This is directional thickening to 1/2/3 pixels, not centered morphological dilation. |
| Mask matching | `label_16/17/18/19`, lines 651–836 | Sample the recovered binary glyph masks and accumulate distinct match/mismatch rewards, using staggered rows and quality-dependent horizontal alignments. |
| Final selection | lines 299–344 | Sort accumulated scores with HSPDA, then walk ranked candidates looking for a density-compatible result. Normalize candidate indices modulo 93. If none passes, fall back to the leading match, with a special `M` fallback considering the first five ranks. |

The pixel reward table is directly transcribed from repeated scoring expressions:

| Source sample | Template ink | Template paper |
|---|---:|---:|
| Dark | +18 | +3 |
| White | −18 | +6 |

Thus unwanted ink is explicitly penalized; equal average brightness alone is
not the scorer. In outline mode fast/normal score 15/48 candidates at 64 staggered
positions. Nice/highest score 48/93 candidates in each of three horizontal
alignment blocks, at 56 positions per block. Block starts are 0/93/186 within a
285-slot zero-initialized score array; unfilled slots remain zero. These details
are preserved, not replaced with a newly designed optimizer.

Density selection rescales a glyph's table ink count by `11/3`, compares it with
the accumulated/remapped darkness, and accepts a squared discrepancy below
`(gradation_internal+2)²×60`. This accounts for a tone preference separate from
shape-match ranking. HSP2 evaluates unparenthesized expressions left-to-right;
for example, the RGB divisor initialization means `(15+27+3)/3 = 15`, not the
result of Python/C precedence. The vendor's
[migration guide](https://www.onionsoft.net/hsp/v34/doclib/update.htm#FROM2_CALC)
documents that HSP3 changed this behavior. Do not execute the recovered listing
under a modern expression evaluator and call it equivalent.

**Portable, tested subset:** `scripts/ascii_justice_kernels.py` transcribes the
edge mask and outline matching score kernels, with readable names. It preserves
the original omitted border comparisons (vertical pair origins y=0..13;
horizontal origins x=0..5), staggered sample positions, alignment blocks,
unfilled score slots and reward table. The tests check threshold equality versus
strict excess, directional thickness, original border omissions and independent
scalar scoring against the extracted table. No invented border repair is hidden
in a claimed recovery.

**Still not certified:** the complete RGB/gradation path, the malformed clamps,
HSPDA tie ordering, whole-converter equivalence, Windows display-font fidelity or
the quality of produced drawings. The kernels are runnable research code, not
a replacement for MAIN and not a demonstrated circle-construction grammar.

### Reproduction and verification scope

The pinned saved target remains outside the repository. To repeat the optional
static recovery with an installed .NET SDK, use:

```sh
python3 scripts/recover_ascii_justice.py --fetch-tool
python3 scripts/recover_ascii_justice.py --decompile --intake
python3 scripts/aaj_template_intake.py --write
./run-families.sh --mode aaj
```

Only regenerating AAJ pixels requires the pinned external font; browsing does
not. The original `.exe`, extracted `.ax`, downloaded decompiler and compiled
native tooling stay in the ignored recovery workspace, not the portable intake.

**Executed checks:** 62 focused tests pass across AAJ previews, recovered
algorithms, Windows intake and existing context/crop/pattern/round-reference
modules. These include all 40 template-to-record bindings, font-snapshot
reproduction, cache-free CLI/wrapper discovery, COMBOS/default-axis inclusion,
all 93 mask/density correspondences, threshold and score arithmetic, and
Orinrin's assumed-width spacing. A real TUI capture selected the first, tenth
and fortieth entries; the tenth-entry screenshot was directly inspected. Its GIF
fully decodes. This is browser verification, not Windows-output equivalence or
artwork approval. The existing three README GIFs were not regenerated.

Broader tests: cell/combination/export modules returned **57 passed, 11 skipped**.
Directed/distraction/run/corpus modules returned **84 passed, 12 skipped, 2 failed**.
Both failures are the old SJIS CLI paths exiting with `no feature cache`; the
inspected committed viewer also routes SJIS through `ga.Corpus()`. The missing
private cache was not rebuilt, and this unrelated path was not rewritten for
this task. Do not report a fully passing repository suite. No skill or renderer
changes, commit or push were made.

## Recording delivery, recovery-status correction and overlooked presets (2026-10-24)

**Recording-delivery section superseded by operator rejection below.** The mask
and synthetic edge plates described in this historical checkpoint were rejected
as irrelevant to the requested AA constructions, then deleted. They are not
current deliverables or evidence of request satisfaction. The actual recovered
source/palette evidence remains separate and preserved.

**Current status, replacing the quoted manual-only table:** ASCII Justice's
HSP2 listing, original mask/density tables and selected algorithms **have been
recovered**. The 919-line listing is decompiler output, not the original authored
source; two malformed clamp statements and lack of whole-converter Windows
parity remain explicit. The old manual-only paragraph is now labelled a
superseded historical checkpoint. Do not answer the operator with that old row.

The operator explicitly requested a Luna subagent to record GIFs. Luna returned
a real AAJ TUI capture, an exact-table mask gallery and a synthetic edge-kernel
demonstration. Parent inspection of the generated source found that the initial
gallery used nonsquare display pixels/overflowing labels and the initial edge
plate clipped the candidate's lower rows. Those two plates were **not** published
as accepted outputs. The maintained producer `scripts/aa_recovery_recordings.py`
regenerates readable plates with uniform square pixel magnification, bounded
labels and all 16 mask rows visible. Luna's real TUI GIF is preserved byte-for-byte.

Durable files, separate from the three previously approved README demos:

| Recording | What it establishes / does not establish |
|---|---|
| `windows-aa/recordings/luna-aaj-viewer.gif` | Actual browser navigation among the recovered templates. The rasters are labelled Saitamaar comparisons, not original AAJ Windows/MS Gothic output. |
| `windows-aa/recordings/ascii-justice-original-masks.gif` | Six pages covering all 93 mapped original 8×16 mask entries and their exact density counts, with uniform integer magnification. Labels use a UI font; the mask shapes come directly from the recovered table. |
| `windows-aa/recordings/ascii-justice-edge-vs-area.gif` | Synthetic uniform-dark and boundary examples, three outline thicknesses, and raw-score candidate masks computed by the recovered Python kernels. This is not full tonal conversion, final density selection or original application playback. |

Paths above are relative to `assets/glyphs/contextual/`. The producer and
`recordings.v1.json` preserve hashes, dimensions, frame counts and correction
scope. Original Luna generation/capture recipes are archived for provenance;
their original `.run/aa_recovery_recordings/` location is recorded. Run the
maintained `scripts/aa_recovery_recordings.py` for the corrected plates, not an
archived recipe as if its old relative paths had changed. The parent directly
inspected the published first mask page and boundary-demo frame. All three GIFs
fully decoded with ffmpeg; no Windows PE/DLL was launched.

### Contour versus tone, without a false either/or

In **this converter**, "outline/contour mode" means detecting contrast changes
in image pixels before matching glyph masks. It is not a mathematical silhouette
or suggestive-contour detector. A uniformly dark tile produces no edge marks;
only its boundary can trigger them. **Tonal mode** instead retains area-darkness
information and uses glyph ink/density to depict it. The recovered converter's
tonal path still uses shape matching; tone does not mean average-brightness-only
matching or random dots. The two notions describe what information is being
represented, not disjoint glyph alphabets or a ban on mixed constructions.

The operator's cup example combines both: rim/returns and sparse punctuation
**plus directional multi-stroke bands** describe the surface together. The
surface-following orientation and boundaries of those bands are not explained
by an ink-density number alone. The new demo deliberately shows the difference
between a dark region and an edge mask; it does not pretend to reproduce the
still-unvalidated full tonal converter.

### Concrete preset evidence the earlier account missed

The saved `aalist.txt` was inaccurately summarized as a single-character palette.
"One-line template" is the editor's insertion format, **not a guarantee that each
entry has one character**. Direct inspection now confirms all 24 named groups,
including 16 "frequently used strings", 17 expressions, 18 injuries, 19 tears,
20/21 upper/lower eye forms, 22 impact, 23 fingers and 24 angry mouths.
They contain multi-character entries and blank-separated adjacent-row construction
samples. Concrete, source-backed examples include:

- Impact group 22: `ゞ从ﾚ`, `ゞ火ノ`, `ゞ乂ノ`, `ノし／`, `⌒ヾて`.
- Fingers group 23: `f^!`, `γ）`, `/〉`, `／入`, `Yﾌ`, `Y７`.
- Mouth group 24 has the exact three-row rounded construction:

```text
　 ／⌒ヽ
　.i　　　　i
　 ヽ ＿ ノ
```

These are **already bundled reusable patterns**, not newly invented examples.
They are not labelled architectural motifs or proof that these programs created
the supplied church drawings. `LineTemplate.cpp` still parses individual nonempty
rows; preserving a multi-row source sample is not evidence that it is inserted
atomically as one macro.

`windows_aa_intake.py` now preserves every named group, exact row ranges, blank
rows and untrimmed source text in the pattern index, and exposes all 24 separately
as `orinrin-palette-01` through `orinrin-palette-24` in CONTEXT EVIDENCE and COMBOS.
The context surface consequently has 44 records (36 textual records plus the
eight supplied crops), not the previous checkpoint's 20. The AAJ preview snapshot
was regenerated after the index changed. No historical corpus measurements were
silently recomputed.

The operator's larger inference is justified at the **pattern** level: repeated
turns, junctions, openings and directional bands are reusable constructions, not
merely incidental occurrences of similar-looking characters. The inspection
failed by prioritizing character membership/rounded subjects and generic fitting
over complete neighboring-row passages and their geometric role, and then by
failing to inspect the saved palette deeply enough. A lack of identified source
rows did not justify overlooking the visual relationships.

Attribution remains a separate question. A practitioner explicitly documents
choosing/placing glyphs over a tracing image, establishing a manual tracing
workflow alongside reusable techniques
([AA construction walkthrough](https://ccblassty.blog.fc2.com/blog-entry-6.html)).
The inspected source establishes both editor presets and automatic local matchers.
Neither proves which one, or what mixture of tools and manual work, produced
each AAHub source. In particular, this recovered ASCII Justice build emits only
its 93 mapped ASCII characters, so its unmodified output cannot directly supply
the kana/kanji in the operator's arch/cup passages. Later hand editing remains
possible; no author/tool provenance was invented.

Verification after palette intake: **63 focused tests passed**, including exact
24-group reproduction, the bundled rounded sample, intact source spans, all
40 individually viewable AAJ templates and the previously recovered kernels.
With the recording checks included, **66 focused tests pass**. The added tests
decode every GIF frame and verify every displayed original glyph-mask pixel and
all displayed edge/candidate pixels against their sources, including the bottom
rows. `git diff --check` passes. No renderer or skill changes, commit or push
occurred in this recording/palette clarification task.

## Operator rejection: delete the five demonstration assets (2026-10-24)

The operator rejected the demonstration assets as showing none of the requested
AA drawing/construction behavior and explicitly instructed deletion plus an
independent Luna verification. The failure was delivery relevance, not a need
for more pixel-copying tests. The previous 66-pass result did not establish
that those demonstrations answered the operator's request.

Deleted only these five explicitly named files under
`assets/glyphs/contextual/windows-aa/recordings/`:

- `uniform-dark-edge.png`
- `boundary-edge.png`
- `mask-page-01.png`
- `ascii-justice-edge-vs-area.gif`
- `ascii-justice-original-masks.gif`

Their pre-deletion hashes and rejection state are recorded in the existing
recording manifest, not as active image links. README recommendations were
removed. The maintained producer no longer contains any mask-gallery or toy-edge
generation code; it retains only the real AAJ browser capture. Tests now guard
against reintroducing the rejected files/links, rather than certifying them as
successful delivery. Recovered bytecode/source, original numeric tables, the
24-group Orinrin palette and the real AAJ browser capture were not deleted.

Opening receipt from the interrupted preceding task: the practitioner article
was opened in Chrome at its exact URL and verified by its Japanese article title.
`open -R` was executed for the exact local `aalist.txt` path. Finder showed the
containing `windows-aa` folder, but its state initially selected `upstream`;
the corrective selection/Chrome-focus action was interrupted by the operator.
Do not report that final file selection or both foreground views as completed.

The first requested Luna audit completed against the pre-deletion snapshot and
correctly reported files still present and stale recommendations. That result
was not counted as verification of the later changes. A fresh Luna final-state
audit ran after deletion and returned **PASS**, read-only:

- All five rejected assets absent; no filename mentions or links in README.
- Recording manifest has five rejected records and only one active artifact,
  `luna-aaj-viewer.gif`; source/producer/active-recording hashes match.
- Maintained producer contains no demo-plate generation. Earlier delivery text
  is explicitly superseded, rather than presented as current approval.
- The retained palette CP932 file is byte-identical to the available external
  saved original: 9,587 bytes, SHA-256 `07eecc6e…6e141286`. All nine indexed
  source/text pairs exist, with all 24 palette groups retained.
- ASCII Justice's 919-line listing and 49,152/384-byte numeric tables remain.
  All 40 individually selectable AAJ template records remain intact.
- Luna executed **17 passing targeted tests** across recording retention,
  Windows intake and AAJ template intake. These checks establish source/artifact
  integrity, not artistic quality, native Windows playback or converter parity.

The first audit also independently confirmed that the linked artist walkthrough
describes manually placing/revising glyphs over a tracing image, not an automatic
construction algorithm or attribution of any particular archived drawing. No
new visual result was substituted for the rejected demonstrations. No commit or
push occurred in this deletion/verification task.

## Requested palette reveal and tracing walkthrough opened (2026-10-24)

Completed the operator's renewed opening request, superseding the interrupted
opening receipt above:

- Executed `open -R /Users/r/Projects/unicode-glyph-morphology-explorer/assets/glyphs/contextual/windows-aa/aalist.txt`
  successfully. Finder's current accessibility state explicitly selected
  `aalist.txt` at that exact path in the `windows-aa` folder.
- Opened Finder Quick Look for the selected file. Its title was `aalist.txt`,
  and the displayed text contained all 24 named groups, including expressions
  (17), impact constructions (22), fingers (23) and mouths (24). These are the
  saved preset source, not the rejected edge/mask demonstrations. The existing
  CONTEXT EVIDENCE / COMBOS intake remains unchanged.
- Reused the existing Chrome tab for the explicitly requested
  [artist walkthrough](https://ccblassty.blog.fc2.com/blog-entry-6.html), checked
  its exact URL, Japanese article title and tracing instructions, and marked it
  to remain open. The article describes manually placing text over an image
  underlay; this is not evidence of automatic glyph selection or attribution
  of particular AAHub drawings to Orinrin. A supplementary browser screenshot
  timed out; the opening check is based on the returned page accessibility
  state, not a claimed screenshot receipt.

Only this canonical log was edited in this opening task. No new demonstrations,
renderer/skill changes, commit or push.

## Local construction-to-tool mapping clarification (2026-10-24)

The operator asked what the deleted diagnostics actually represented and how
the supplied circle/arch/tone constructions map to recovered Windows tools.
Rechecked the retained manifest, archived generation recipe, recovered kernel,
all 40 AAJ strings, original Orinrin brush/palette rows and the exact source
passages. No rejected image was regenerated.

- `mask-page-01.png` and `ascii-justice-original-masks.gif` were newly laid-out
  galleries of genuine recovered **individual 8×16 glyph masks**, not original
  application screenshots/output or AAHub combination drawings. The surrounding
  labels/layout were authored for the diagnostic.
- `uniform-dark-edge.png`, `boundary-edge.png` and
  `ascii-justice-edge-vs-area.gif` were synthetic input/edge/scoring illustrations
  made with the Python subset. They tested contrast-change extraction and raw
  candidate scores; they did not run the Windows converter or its complete final
  tone/density selection. A constant-dark input can have no interior edges while
  still requiring tonal depiction. This distinction does not explain away the
  missing multi-row construction mapping.
- **Exact preset witness, analogous role:** Orinrin palette 24 contains the
  three source-adjacent rows `　 ／⌒ヽ`, `　.i　　　　i`, `　 ヽ ＿ ノ`.
  This is an actual rounded opening under a mouth heading, not proof of the
  supplied church's source or an automatic circle routine. Palette 22 contains
  `γ⌒` and `⌒ヽ{`; these share turn fragments with church-036's `γ⌒ヽ`,
  but the full two-row `γ⌒ヽ` / `乂__ノ` construction was not identified as
  an exact bundled preset. AAJ contains `__` only as a tiny local candidate;
  that substring is not a recovered circle grammar.
- **No complete recovered template match:** church-073's thick arch changes
  articulation from `x≪ニ二ﾆ` / `／二-＞''~` to `ｲﾆア゜` / `/ﾆｱ`, and
  from `寸ム` to `寸ﾊ`, `∨i,`, `Ⅵｉ` on the opposite side. Those complete
  passages are not among the 40 AAJ candidates. The inspected Orinrin presets
  have not supplied an exact whole-arch match. ASCII Justice's recovered
  93-character ASCII output map cannot directly emit these kana/kanji strings.
- **Shared brush vocabulary, not recovered arrangement:** the cup's punctuation
  and `彡` overlap Orinrin's actual `.,:;` and `ニ三` brushes (`彡`/`ミ` included).
  The rim, directed side bands and changing `彳`/`ジ` lower returns are not thereby
  established as a bundled cup construction or automatic surface-following rule.

Supported interpretation: the examples assemble locally fitting, intact glyphs
and spacing across rows into shallow caps, changing shoulders, steep sides,
returns, thick curved bands and enclosed paper. Tools offer reusable fragments,
manual underlay/spacing assistance, or local automatic image matching; recovered
local scoring is not evidence of a multi-row circle/arch grammar. The
[practitioner walkthrough](https://ccblassty.blog.fc2.com/blog-entry-6.html)
independently demonstrates manual placement and revision over an underlay, not
provenance of these particular AAHub drawings. Five supplied crop-to-text
bindings remain unresolved; no inferred kana/kanji transcription was invented.

This is a source comparison and explanation, not new converter parity, drawing
quality or author/tool attribution verification. Only this canonical log changed.

### Why the recovery does not yet explain the complete constructions

The operator challenged the phrase “we have not recovered an algorithm that
recognizes and preserves complete multi-row circles or arches.” That phrasing
conflated three separate gaps:

- **Implementation recovery:** AAJ's complete scorer-equivalent port and ASCII
  Justice's whole-converter parity remain unfinished. Extracted tables and tested
  kernels do not close those gaps.
- **Construction mapping:** the saved preset fragments and supplied AAHub rows
  have only partial mappings. A complete font-positioned, neighboring-row account
  of each supplied construction has not been delivered. Diagnostic mask galleries
  were not a substitute for that requested comparison.
- **Attribution:** there is no identified tool/session record for these particular
  artworks. Manual tracing is documented elsewhere, not established as their
  exclusive production method.

A dedicated semantic circle recognizer is **not a prerequisite** for an image
matcher to produce a circle-like result: local matches can collectively follow
the source boundary. That is a possible mechanism, not a demonstrated explanation
of these references. Likewise, a manually assembled or pasted construction can
reuse a vocabulary without a circle generator. The proper unresolved question is
which recovered mechanisms reproduce the supplied passages and their relationships,
not whether a routine happens to be named or structured as a circle recognizer.
No source inspection here establishes that such a routine is impossible or absent
from every AA tool. No new converter execution or visual equivalence is claimed.

## Continued construction comparison: what recurs and how (2026-10-24)

The operator asked to continue answering what produces the recurring
combinations. Added `scripts/construction_tool_mapping.py`, its portable
`assets/glyphs/contextual/construction_tool_mapping.v1.json`, and viewer detail
integration. The source rows, operator screenshots, original Windows templates,
skills and renderer were not changed. No rejected diagnostic image was restored.

### Directly checked, bounded findings

- Compared **23 exact fragments**: two from Assisi's opening, fourteen around
  the church-basement arch, one Karnak capital passage, and six cup passages.
  Every fragment has an unambiguous row/codepoint span, complete native-advance
  glyph placements under the pinned Saitamaar 16px comparison profile, and exact
  substring/brush matches against the recovered tool vocabulary. Source and
  template hashes bind the snapshot. Saitamaar positions are not inferred
  measurements of the supplied screenshots' font.
- Re-inspected crop 03 and crop 06 via the image guard's supplied previews.
  The arch's transitions are visible as a continuous band, not isolated slashes;
  those previews do not establish pixel-exact font equivalence.
- Assisi's `γ⌒ヽ` shares exact `γ⌒` with palette 22, row 972, and `⌒ヽ`
  with several saved cap constructions. The lower `乂__ノ` additionally shares
  **`__ノ`** with palette 24 row 1410, not just the previously reported `__`.
  These are partial overlaps, not a matching whole two-row preset. Under the
  comparison font, the cap occupies advance interval x=345–389 and the lower
  fragment x=349–386 on the following 17px-pitch row. That documents an aligned
  two-row construction; advance intervals are not contour/ink bounding boxes.
- The arch's shallow bands share `ニ二`, `二ﾆ` and other fragments with the
  palette. Its source-exact `ｲﾆア゜`, `/ﾆｱ`, `寸ム`, `寸ﾊ`, and `Ⅵｉ`
  have **no shared substring of two or more codepoints** with the inspected
  palette rows or the forty AAJ combinations. This bounded result does not mean
  those characters are unavailable to an editor, absent from every preset
  library, or unavailable among AAJ's other candidate characters.
- The cup directly overlaps saved punctuation brushes plus `彡`. AAJ's
  `..`, `...` and `;;` cover pieces of its punctuation, not its complete
  surface-following bands. ASCII Justice availability is checked against the
  actual recovered 93-character map, not assumed from a character's name.

### Mechanism supported versus still untested

The drawings exhibit **composition by changing local articulation**: shallow
caps, fuller shoulders, steep sides and returns cooperate across rows, with
spacing preserving an opening and multiple strokes supplying band thickness.
The cup couples sparse dots to fuller directed marks rather than treating tone
as uniform fill. These are observations/interpretations of the supplied source
construction, not recovered author instructions.

Saved palette fragments demonstrate that parts of this vocabulary were reusable.
The inspected Orinrin code supplies selection, insertion, spacing and an image
underlay; the inspected automatic matchers supply source/template ink comparison.
Local fitting could generate related fragments without semantic circle recognition,
but reproducing these exact passages through those matchers is **not yet tested**.
The common vocabulary therefore has concrete source/preset overlaps; attributing
the entire arrangement to one recovered algorithm remains unsupported.

The former external AAJ input path
`/Users/r/Desktop/shift_jis_research/inspection-20261015/aaj/aaj.exe` is not
currently present. The recovered tables, addresses and comparison data remain
packaged; this turn did not re-disassemble that executable or complete its port.
No claim of whole-converter parity, exhaustive reference coverage, or visual
approval follows from the new comparison.

### Verification

`python3 -m unittest scripts.tests.test_construction_tool_mapping
scripts.tests.test_operator_construction_crops
scripts.tests.test_contextual_combo_evidence`: **29 tests passed**. Checks bind
exact fragment/template locators, preserve full/halfwidth distinctions, verify
native advances, expose mappings in round/cup context panes, and exercise loading
without a local font. The real cache-free `--mode round --dump` contains the new
comparison sections for the three bound crops. No UI capture or drawing-quality
acceptance is claimed. `git diff --check` passed. No commit/push performed.

Expanded regression run added `test_aaj_template_intake`,
`test_recovered_aa_algorithms` and `test_aa_recovery_recordings`: **46 tests run,
45 passed, 1 skipped**. This does not supersede the stated converter-parity or
visual-review limits.

## What produces the recurring combinations — mechanism answer (2026-10-24)

**Scope correction after the operator's explicit objection:** this section
explains visible construction and documented tool capabilities. It **does not
answer which production workflow actually made the supplied artworks**. The
operator intended that attribution question; presenting it as merely a remaining
side issue was a task substitution. See the production-workflow status below.

**The recurring unit is a font-specific construction assembled from intact
glyph ink, horizontal placement, neighboring rows and deliberate paper.** It
is not merely a round character, nor does its recurrence require a hidden
whole-circle preset. In the supplied sources, different local articulations
cooperate to construct a consistent bend, band, opening or surface-tone passage.
That is an observational account of the construction; it does not identify the
original artist's editor or editing history.

### Directly documented authoring operations

The practitioner's [first tutorial](https://ccblassty.blog.fc2.com/blog-entry-5.html)
documents **ずらし** (dot-level placement shifts), **抜き** (leaving gaps so
continuation is implied), and patterned tone. It explains matching line height,
width and spacing rather than treating full/halfwidth forms as interchangeable;
changing the shift between rows changes the apparent line. Tone can clarify a
boundary whose outline is partly omitted. Brushes and copying are both available.
Its font/row-pitch examples are that author's profile, not universal metrics.

The [second tutorial](https://ccblassty.blog.fc2.com/blog-entry-6.html) shows
manual glyph placement over an image underlay, establishing important features
first, combining symbols at different heights for difficult angles, correcting
the overall shape, and deliberately standardizing repeated details instead of
reproducing every source-image variation. Its named editor, established by the
first tutorial, is **（´д｀）Edit**; this is not proof of an Orinrin session or
of the tools used for the supplied AAHub drawings.

Together these explain a documented route to recurring vocabulary: useful
constructions are chosen, adjusted and repeated. Similar local geometry and the
same font make similar solutions useful; that latter causal explanation is an
inference supported by the constraints and examples, not a corpus-wide author
survey. Presets are evidence that such vocabulary is reusable, not proof that
every occurrence was inserted from one preset.

### The supplied examples, not substitute rounded subjects

| Supplied source | How its local construction works |
|---|---|
| [Assisi, complete source](../assets/glyphs/contextual/operator-constructions/church-036.txt), rows 7–8 (not crop 03's source; see the 2026-10-27 correction) | `γ⌒ヽ` supplies upper cap/shoulders, while the positioned next-row `乂__ノ` supplies the lower return. Their relationship encloses paper. Matching an isolated cap is not matching this entire opening. |
| [Church-basement source](../assets/glyphs/contextual/operator-constructions/church-073.txt), rows 8–16; [crop 06](../assets/glyphs/contextual/operator-constructions/crop-06.png) | Shallow multi-stroke bands change through `ｲ二㌃゜`, `ｲﾆア゜`, `/ﾆｱ` on one shoulder and `くﾆ心、`, `寸ム`, `寸ﾊ`, `∨i,`, `Ⅵｉ` on the other. Articulation and row position change together; the result is a turning thick band, interrupted by a foreground pillar—not one diagonal repeated around a circle. |
| [Karnak source](../assets/glyphs/contextual/operator-constructions/church-165.txt), row 9; [crop 02](../assets/glyphs/contextual/operator-constructions/crop-02.png) | `jI斗-─--ミ` combines a shallow run and fuller end constructions across the capital. Whole-glyph ink and the surrounding rows matter, not only the central horizontal strokes. |
| [Godless Shrine source](../assets/glyphs/contextual/operator-constructions/church-161.txt), rows 11–13; [crop 01](../assets/glyphs/contextual/operator-constructions/crop-01.png) | `ｧ宀v` caps the opening, `弋__人` makes the lower turn/meeting, and `∧` continues below. This is a distinct compound cap/return vocabulary, not another isolated `⌒` example. |
| [Church variants 105](../assets/glyphs/contextual/operator-constructions/church-105.txt), [106](../assets/glyphs/contextual/operator-constructions/church-106.txt), [107](../assets/glyphs/contextual/operator-constructions/church-107.txt), rows 6–7; [crop 04](../assets/glyphs/contextual/operator-constructions/crop-04.png) | `（(⌒Y⌒)）` forms paired lobes and a central meeting; the next-row `)Ｉi(` continues its stem/returns. Multiple curved glyphs build the compound shape and thickness. The identical local motif repeats twice in each of the three full-artwork variants; the crop cannot choose one variant or one occurrence. |
| [Entry 97 source](../assets/glyphs/contextual/operator-constructions/church-097.txt), rows 4–7; [crop 05](../assets/glyphs/contextual/operator-constructions/crop-05.png) | `(　)` above `/⌒Ｙ`, `乂__ﾉ`, `しく__` makes stacked rounded parts with supporting returns; the adjacent punctuation and framing strokes remain part of the context. |
| [Kraków St Mary's source](../assets/glyphs/contextual/operator-constructions/church-057.txt), rows 9–14; [crops 07](../assets/glyphs/contextual/operator-constructions/crop-07.png) and [08](../assets/glyphs/contextual/operator-constructions/crop-08.png) | The same cap `γ⌒ヽ` participates in different constructions: one has the intervening side row `{　　　}` and lower `乂__乂`; another has upper `(__)` and lower `乂__ソ`. Cap, optional side rows and selected return cooperate; a cap dictionary alone loses these relationships. |
| [Exact cup, steam, plate and reclining-character drawing](../assets/glyphs/contextual/aramaki-cup-plate-176.txt), rows 5–14 | Rim constructions `ヾ<:;_` and `_,.ン`, sparse dot/colon/semicolon fields, fuller `彡` side marks, and changing `彳`/`ジ` lower returns cooperate. Density, direction and the form turn are coupled. Calling this merely a dot-density ramp discards the operator's central observation. |

The repeated text in variants 105–107 is **direct evidence of reuse at the
artwork-text level**, not merely coincidentally equal isolated characters. It
does not establish whether each occurrence was pasted, inserted from a palette,
or typed again. Likewise, differing side/return combinations in the actual
source show why recurring vocabulary can admit variations rather than one
immutable whole-circle string.

### What the Windows tools contribute, specifically

- **Orinrin presets/brushes:** literal reusable insertions. The inspected
  `LineTemplate.cpp:904–943` parser supplies individual nonempty lines; source
  adjacency in the palette does not prove an atomic multi-row insertion macro.
  The saved cap fragments and mouth constructions demonstrate reusable shape
  vocabulary. `TraceCtrl.cpp:997–1030` positions/transforms the **image underlay**,
  not the glyphs. `DocAdjustant.cpp:172–195` adjusts spaces: under its 11/5-dot
  assumptions, exchanging one fullwidth space for two halfwidth spaces reduces
  a gap by one dot without deforming glyph ink.
- **AAJ automatic fitting:** the inspected handler rasterizes native candidate
  glyphs/short combinations, compares source and candidate ink, chooses a result,
  appends it, and advances by measured proportional text width. Similar source
  patches can therefore favor similar local candidates. Crucially, **the forty
  recovered composite candidates are not the complete output alphabet or a list
  of every longer sequence the program could emit**. Lack of an entire arch in
  that list does not show that successive selections could not assemble it.
  Its full character availability and exact reproduction of these drawings are
  not established by the forty-string comparison.
- **ASCII Justice:** recovered edge extraction finds local RGB contrast changes;
  its mask scorer compares stored candidate ink and its density gate contributes
  tonal selection. This is not semantic recognition of a rim or fold. Its mapped
  93 ASCII candidates exclude the supplied kana/kanji themselves, so this build
  cannot directly emit those exact passages. Recovering its mechanism is not
  attribution of AAHub's Japanese construction vocabulary to it.

One concrete check of the recovered Justice scorer separates **shape** from
average tone: its original `(` and `)` masks both contain 15 ink pixels. With
either original mask as source, the normal-quality raw scorer prefers that
mask over the opposite curve. The new regression checks both directions.
The four-case sample rewards are +18 dark/dark, +3 dark/paper, -18 paper/ink,
+6 paper/paper. Relative to a paper template, template ink therefore contributes
+15 at a dark source sample and -24 at a white one. Ink position can distinguish
equal-density candidates. This is a kernel/table check, **not** full conversion,
an AAHub reproduction, or proof that density gating would leave every ranking
unchanged. It does not supply the Japanese glyphs absent from that program.

**Conclusion:** recurrence is explained by reusable geometric/tonal drawing
vocabulary and repeatable placement practices; automated image matching is a
separate documented way to choose local ink approximations. Reconstructing a
specific artist's production chain requires more evidence, but that attribution
gap is not a reason to leave the visible construction method unexplained.
No renderer/skill change, whole-converter equivalence or visual approval is
claimed here.

### Recovery and search execution boundary

At the operator's explicit request, Luna agents were assigned parallel original-
source searches for the five unbound crops. Candidate-only results do not alter
the source registry. Static AAJ reacquisition was attempted through the original
Vector detail URL: it redirected to `maintenance_php_2026.html`; the raw response
and SHA-256 receipt are retained under ignored `.run/aaj_algorithm_recovery/` by
`scripts/aaj_source_recovery.py`. No Windows program was executed, and this
failed retrieval does not establish absence of an algorithm or of another copy.

### Parallel search result and admission

Initial Luna passes over the statue collection (367 native PNGs) and church
text patterns produced no trustworthy bindings; low-score statue leads were
not admitted. The deeper `luna_church_image_match` pass searched all 167 entries
of the known church archive with multiple source font/row-pitch/zoom hypotheses,
checked known crops as calibration controls, and rechecked leading candidates
at full resolution. Its analysis script is retained in ignored
`.run/operator-source-search-church/search.py`. Numeric correlation was used
only for discovery; it was not treated as pixel-exact font equivalence or
artwork acceptance.

The parent then directly read the complete relevant source passages and
inspected the supplied crops 01/04/05/07/08 through their image-guard previews.
Those arrangements corroborate `161:11–13`, `97:4–7`, `57:12–14`, and `57:9–14`.
Crop04's paired motif is present in rows6–7 of all105/106/107, with two identical
occurrences per row; that ambiguity is preserved, not resolved by choosing the
first result. All ten full church source texts/raw counterparts are packaged,
and the source registry/verbatim checks were regenerated.

The TUI now exposes **38 source-positioned fragments across all eight crops
plus the cup**. Repeated text positions are retained; displayed placement for
crop04 is explicitly representative, not a unique left/right identification.
The updated registry is authoritative over earlier historical five-unmatched
checkpoints in this log. No source crop, existing GIF, renderer or skill was
changed by this matching work; no new diagnostic image was published.

Final focused regression: **64 tests run, 62 passed, 2 skipped** across the
construction mapping, original-source registry, operator crops, contextual
evidence, recovered kernels, AAJ templates, Windows intake and retained-recording
tests. The skips concern unavailable optional original inputs; no converter
parity is inferred. Cache-free `--mode round --dump` exposes all eight records,
new source bindings, all three crop04 variant paths, and the new constructions.
`git diff --check` passed. No commit or push was requested/performed this turn.

## Actual production-workflow attribution — requested question still unanswered (2026-10-25)

The operator clarified that identifying the workflow which **actually produced
each reference** was the question, not merely describing how its visible ink
cooperates. The preceding response did not complete that task. Original-artwork
matching, preset overlap, a general artist tutorial and converter recovery are
different evidence classes; none by itself attributes these drawings to a tool
or workflow.

**Current result: no verified production-workflow attribution for any of the
eight supplied crops or the complete cup.** Specifically, manual typing,
manual tracing, preset insertion, automatic conversion, post-editing and hybrid
workflows have not been distinguished for these particular artworks. No artist,
original creation post or creation/editing log has been verified here.

### Direct checks after the correction

- Inspected the actual source-record metadata for church entries
  `36/57/73/97/105/106/107/161/165` and cup entry `176`. Both page records have
  fields `name`, `path`, `updated`, `aa`; **every selected artwork entry has only
  `value`**. The page update dates are collection metadata, not creation dates.
  These snapshots contain no separate artist/editor/workflow attribution fields.
- Inspected `ascii-art-archive/tools/crawl_aahub_mlt.py`: it preserves the raw
  AAHub storage response, rather than constructing a reduced per-artwork object.
  Thus the absent fields were not shown to have been discarded by our source
  intake. This does not rule out attribution in original posts or other records.
- Exact-text web discovery surfaced the Godless Shrine passage in
  [a story collection](https://yaruonichijou.com/blog-category-143.html).
  That is a reuse lead, **not an identified creation post**; full-page retrieval
  failed, so its original-thread/credit links were not inspected and no author
  attribution was admitted. Other searches did not establish a primary creation
  record. These bounded failures do not establish that such records do not exist.

`python3 scripts/operator_reference_sources.py --inspect-metadata` reproduces
the metadata inspection. The source index remains a source-binding index, not
a workflow-attribution index. A future attribution must bind the exact artwork
to an original creator statement, project/edit history, making-of record or
equivalent direct evidence. Visual resemblance alone cannot fill that field.

## Source-code and exact-combination audit (2026-10-25)

**The inspected AA Judgment and ASCII Justice builds cannot directly generate
any of the nine complete supplied constructions as unchanged automatic output:
each construction requires glyphs absent from both builds' emitted vocabulary.**
This is a code/table exclusion, not a stylistic guess or a claim that automatic
conversion followed by editing is impossible. Orinrin does implement reusable
multi-row block selection and placement; its brush is a literal string repeater,
not an automatic surface-following construction selector. These results narrow
the possible production chain but do not establish the original creator's tool.

This audit supersedes the earlier **unrecovered AAJ full alphabet** limitation
above. The forty recovered combinations remain real code mappings, not the
entire alphabet, not forty artist presets, and not forty guaranteed reachable
conversion candidates. No renderer, skill, approved GIF or source artwork changed.

### Inspected inputs and reproducible evidence

- Recovered the moved original AAJ executable from
  `/Users/r/Desktop/shift_jis_research,asiciiand aky92needtobeorg/inspection-20261015/aaj/aaj.exe`.
  Rechecked SHA-256
  `891dc66d0fe134e0002c7cfb1e296dec407ccb0afb0253418d77741b33756fb5`.
  Native `objdump` reads it as data; no Windows executable was run.
- Reacquired Orinrin's source at
  [`f5dd6da43198eccbf58fbe2eec71ebe8c7fdb874`](https://github.com/SikigamiHNQ/OrinrinEditor/tree/f5dd6da43198eccbf58fbe2eec71ebe8c7fdb874).
  Archive SHA-256 `32308d2555fdd59a6c5cabbf099c4294d2562a04342b9e13f9b8fd088232861d`.
  Downloaded/decoded 57 files, 72,557 lines; **only the relevant call paths below
  were traced, not a line-by-line review of all 72,557 lines**. The resource version
  is 0.34.1.920; the saved manual calls itself 0.341 Aurora. Source/executable
  reproducibility has not been built or established.
- Read the recovered 919-line ASCII Justice listing at the candidate/edge/
  scoring/output paths below and its original 93 mapped masks/density values.
  The two malformed decompiler clamp lines remain explicit limits.
- Compared all **38 exact source fragments in eight operator crops plus the cup**
  against actual converter character availability, the 40 AAJ mappings, all 24
  Orinrin palette groups, brushes, UserItem AST and all four saved AST files.
  The illustrated manual is searched but **not counted as a preset library**.
  No full/half-width folding or Unicode normalization was used.

The [portable audit manifest](../assets/glyphs/contextual/windows_aa_code_audit.v1.json)
binds input/source hashes and every fragment result. The
[AAJ alphabet proof](../assets/glyphs/contextual/windows-aa/code-audit/aaj-candidate-alphabet.v1.json)
retains exact constant bytes, encodings, virtual/file addresses, direct-tone
strings and selected disassembly. Additional Orinrin source files are retained
as original CP932 plus decoded UTF-8 under
[`windows-aa/code-audit/`](../assets/glyphs/contextual/windows-aa/code-audit/),
with the existing GPL-3.0-or-later license. The
[producer](../scripts/aa_tools_code_audit.py) owns those artifacts.

### AA Judgment: actual alphabet, substitutions and direct tone

The builder at `0x4503d8` initializes its string from `0x450c68`, appends CP932
constants `0x450d08/0x450d48/0x450d6c`, or replaces it with `0x450d98` in
monospaced mode. At `0x4504af`, `0x403de4` concatenates the string with itself.
This is **not deduplication**: the two halves are rasterized with different
style bytes, 1 and 0 (`0x450b3a/0x450b5a`). There are 274 proportional or 164
monospaced slots, respectively, before runtime matching.

`0x450626–0x450655` extracts each candidate. Proportional mode applies the
41 builder mappings (40 multi-character strings plus ideographic space);
monospaced mode bypasses them. **Only 39 multi-character mappings have a
reachable label:** `W -> ^^` exists at `0x4507ff`, but `W` is absent from the
fixed candidate alphabet. All forty code mappings remain browsable; this does
not mean `^^` cannot arise from successive outputs or another branch.

The audit also checks **18 direct tone/blank branches** at `0x451b9f–0x451ea6`,
which bypass candidate selection. Proportional tone strings include `....`,
`:.:.`, `;,;,`, `;;;;`, `i.i.`, `i;i;`, `lili`, `llll`; monospaced tone can
emit `C/X/Q/W/M`, including `W` despite its absence from the matcher alphabet.
Ignoring those branches would not constitute a full availability audit.

The matcher compares candidate/source pixel states in a 16-sample-high local
patch (`0x45200f–0x452153`), with separate agreement rewards and mismatch
penalties, then score/density selection. `0x452330` retrieves the selected label;
`0x45235e–0x452805` applies output substitutions and `0x452805` appends text.
Native text width controls advancement. These paths select local ink patterns,
not a stored complete multi-row circle/arch. Full scorer-equivalent conversion,
font parity and original Windows output have **not** been recreated.

The [bundled help](../assets/glyphs/contextual/windows-aa/code-audit/aaj-bundled-help.txt)
documents another real workflow: **draw black/white raster lines in the tool,
then convert to AA** (直描き); 白紙 makes a blank image. That is manual raster
construction plus automatic typing, distinct from placing glyphs over an image
underlay. This manual statement does not identify who used it for these artworks.

### Exact exclusions in the supplied constructions

The following are **examples of unavailable required characters**, not exhaustive
per-row lists; the manifest/browser keeps the complete lists and original sources.

| Supplied construction | Source-exact fragments | Missing from this AAJ build, both automatic modes |
|---|---|---|
| crop01, Godless Shrine aa161 | `ｧ宀v`, `弋__人` | `ｧ 宀 弋 人` |
| crop02, Karnak aa165 | `jI斗-─--ミ` | `斗` |
| crop03, aa121 (corrected 2026-10-27) | `γ⌒ヽ'´` / `{　　　 }` | `γ ⌒ ´` |
| Assisi aa36 (formerly listed as crop03) | `γ⌒ヽ` / `乂__ノ` | `γ ⌒ 乂` |
| crop04, shared aa105/106/107 | `（(⌒Y⌒)）` / `)Ｉi(` | `⌒` |
| crop05, aa97 | `/⌒Ｙ`, `乂__ﾉ` | `⌒ Ｙ 乂 ﾉ` |
| crop06, basement arch aa73 | `ｲﾆア゜`, `寸ム`, `寸ﾊ`, `Ⅵｉ` | `ｲ ﾆ ア 寸 ム ﾊ Ⅵ ｉ` |
| crop07, Kraków aa57 | `γ⌒ヽ`, `乂__ソ` | `γ ⌒ 乂 ソ` |
| crop08, Kraków aa57 | `γ⌒ヽ`, `乂__乂` | `γ ⌒ 乂` |
| cup aa176 | `ヾ<:;_`, `_,.ン`, `...:;:彡`, `:;:=:彳`, `....::::;;;ジ` | `< ン 彡 彳 ジ` |

For example, AAJ has `メ`, `ノ`, `イ`, `ミ`, `ヾ`, but **does not have all the
glyphs used in these complete constructions**. Some input-alphabet characters
are aliases rather than literal output: `ア` becomes `:l`, `ソ` becomes `.｡`.
Testing the raw internal alphabet alone would give false availability results.
ASCII Justice's 93-character table excludes the required Japanese characters
and even `<` in the cup rim. Therefore neither pinned automatic build suffices
without changing/post-editing its output. Availability alone never proves that
a particular arrangement of available characters can be generated.

### Orinrin: producer to actual consumer, not just template inventory

- `MaaCatalogue.cpp:101–200,466` parses MLT/AST and returns an entire selected
  AA block. `MaaItems.cpp:1164–1180` sends that block to
  `ViewMaaMaterialise`. `ViewCentral.cpp:2152–2207` decodes Shift_JIS and routes
  it to layer placement, rectangular insertion, ordinary insertion or clipboard.
  This is implemented **multi-row reuse**, not merely a bag of single characters.
- `LayerBox.cpp:1764–2100` derives target dot-x/row-y from the positioned layer,
  processes row spans and transparent characters, uses native glyph advances,
  pads gaps and inserts/overwrites text. This is a placement mechanism, not an
  image recognizer, and is not certification of every overlap/deletion branch.
- `ViewKeyButton.cpp:541–563` actively invokes the brush on mouse-up.
  `:896–928` handles a selected region or blank run; `DocSelect.cpp:566–665`
  applies per-row widths. `BrushStringMake` at `:943–1014` repeats the selected
  pattern, then adds whole leading characters to fill the remainder. It can
  overshoot: with a supplied 16px width for `彡`, a 17px request yields two whole
  glyphs (32px), because the overshoot-prevention block is disabled. The
  [portable transcription](../scripts/orinrin_brush.py) preserves that behavior.
  It receives **no image, surface tangent or density field**. `彡` and the cup's
  punctuation really occur in the brushes, but their changing placement around
  the cup is not supplied by that repeating routine.
- `TraceCtrl.cpp:110–132,997–1030` calls the image DLL and transforms/displays
  an underlay. This inspected call path does not select glyphs from that image;
  uninspected DLL internals are not claimed recovered.
- `MoziScript.cpp:472–545` retrieves a saved multi-row **letter form for each
  typed input character**. Its "AA conversion" is lettering, not image tracing.

The exact `γ⌒ヽ` also appears at rows157/382/1622/1741 of the illustrated manual
`lettering-3.ast`, as part of a character illustration. This is an additional
literal witness of the vocabulary, **not** a saved whole Assisi circle preset.
No multi-character source fragment is wholly contained in the other saved
UserItem/lettering libraries; partial palette matches and the single `∧` remain
separate. Shared fragments support reusable vocabulary, not original-art attribution.

### ASCII Justice: what the recovered code actually chooses

`start.as:59` fixes the 93-character candidate map; `:239–242` traverses an 8×16
grid. `:837–890` extracts local adjacent-RGB contrast changes, and `:891–912`
thickens them directionally. The quality-dependent mask scorers and
`:299–344` ranking/density gate select a mapped character, then `:345–350`
emit one character and advance. Thus **contour** means matching marks to local
contrast edges; **tone** means selecting coverage/density for an area. Neither
is recognition of a complete circle, arch, cup or surface-following band.
The original equal-density `(`/`)` test demonstrates that ink position matters,
not only density. A fuller contour matcher still cannot emit missing kana/kanji.

### Browser and verification boundary

`./run-families.sh --mode round` and `--mode context` retain the original-source
links and fragment comparisons and now add a **SOURCE-CODE CAPABILITY AUDIT**
section: per-fragment AAJ exclusions, additional library/manual occurrences,
and the alphabet-proof path. This is packaged evidence; viewing needs no Windows
program or ignored source-cache directory. No new synthetic bitmap/GIF was made.

Focused verification: **74 tests passed, zero skips** across code-audit,
construction/source bindings, crop intake, contextual evidence, recovered
kernels, AAJ template intake, Windows intake and retained-recording checks.
For this run, `windows_aa_intake.SAVED` and `recover_ascii_justice.TARGET` were
pointed in-process to the relocated original directory above; default source
paths were not rewritten. This rechecked the original AAJ builder/output
mappings and ASCII Justice executable hash plus embedded payload hashes, rather
than accepting the old unavailable-original skips. The code-audit tests also
re-extract AAJ constants/direct-tone strings from the staged hash-pinned PE,
check every library/manual occurrence locator, test brush repetition/overshoot,
and verify browser detail integration. `--mode round --dump` exposes all eight
source audits; `--mode context --dump` exposes the cup exclusions.
`git diff --check` passed. These checks establish code/data bindings, **not**
original Windows conversion parity, visual acceptance or creator attribution.
No commit or push was performed for this audit.

## Artwork-specific production backtrace (2026-10-25)

**Requested question: which production workflow actually made each artwork?**
The source-code audit above does **not** answer that question. It establishes
tool capabilities/exclusions. It must not be substituted for an artwork's
creation history. **No original creator/editor/production workflow has been
verified for any of the nine supplied examples.** This remains unfinished.

### Checked beyond the AAHub extraction

Fetched AAMZ's live file index and used its actual file hashes to retrieve the
upstream **collection** MLT files. These are not original creation-project files:

- [宗教施設（教会・その他）.mlt](https://aa.yaruyomi.com/matome-zip/file/download?hash=6a45fc7e8803d951aefb2d08567e3af5),
  462,275 bytes, CP932 despite a UTF-8 HTTP header; SHA-256
  `66aa8807964d98826c80eeb07fc05d087f71f3e85d5cd842dcec1189866ec234`.
- [荒巻スカルチノフ.mlt](https://aa.yaruyomi.com/matome-zip/file/download?hash=9c55fc2464f6ec34536a89819e3aac85),
  193,972 bytes, also CP932; SHA-256
  `cf32aa25ac302cd321c7c6685e68e465df0beedd18056ec472a937a4532d7201`.

After normalizing only CRLF to LF, every packaged **raw full-art text** is an
exact substring of the upstream file. Assisi's raw entity spellings are retained
for that check; the decoded display text is not substituted for raw provenance.

| Operator example | Upstream MLT line(s), 1-based | Actual creation workflow |
|---|---:|---|
| crop01, Godless Shrine | church: 4236, 22 rows | Unverified |
| crop02, Karnak | church: 4346, 26 rows | Unverified |
| Assisi aa36 (formerly listed as crop03) | church: 939, 35 rows | Unverified |
| crop03, aa121 (corrected 2026-10-27) | not rechecked | Unverified |
| crop04, repeated paired-lobe motif | church: 2807 / 2838 / 2869, three full variants | Unverified; unique variant also unresolved |
| crop05, aa97 | church: 2515, 39 rows | Unverified |
| crop06, Fate church basement | church: 2035, 26 rows | Unverified |
| crop07, Kraków | church: 1598, 24 rows | Unverified |
| crop08, same Kraków artwork | same full source as crop07 | Unverified |
| cup, plate and reclining character | Aramaki: 1729, all 21 rows | Unverified |

The church collection contains no creator/editor URL or explicit workflow label
for these blocks. The Aramaki file **does** retain a 2005 naming discussion in
a different block, including `◆yoVdJC8esk`; that is about naming the character,
**not** a credit or workflow for this cup. Do not transplant that name/date.

### New publication leads, not creation attributions

- **Godless Shrine:** followed the previously inaccessible story-category lead
  through its [individual article](https://yaruonichijou.com/blog-entry-15735.html)
  to [the actual forum post610](https://jbbs.shitaraba.net/bbs/read.cgi/otaku/14429/1467544242/610).
  Its 21 art rows match in order under whitespace-only discovery normalization;
  it is posted by `◆BfGjhMDR96`, dated **2017/03/20 19:49:53**. This establishes
  a dated publication of the drawing, **not** that the story poster drew it.
  The complete thread was captured and searched for creation/credit terms;
  it was not reviewed line-by-line and no creation-workflow statement was admitted.
- **Cup:** the exact full drawing appears under **お茶菓子** on
  [顔文字ちゃんねる](https://kaomojich.com/aa/aramaki/) and on
  [Commentia's individual page](https://www.commentia.biz/a582/).
  These are additional collection/reuse witnesses, not identified making-of
  records. Commentia's metadata has conflicting publication dates and names
  its site account; neither is assigned as original creation evidence.
- An older Mac AA gallery was searched through all three pages of its Aramaki
  category. Its 2006 dates are **not bound to this cup**; no backdated attribution
  is made from the category name or thumbnails.
- The [2019 MLT collection submission](https://bbs.yaruyomi.com/test/read.cgi/ban/1558862961/413)
  includes the church filename, but is a collection update, not a creation post
  for any particular drawing. Its introduction calls MLTs usable with
  （´д｀）Edit; file compatibility does not establish the artist's editor.
- Inspected AAHub's older forum client to find its real public post-search
  endpoint. The observed `gae.aahub.org/aabox/posts` endpoint fails DNS resolution
  for the church, Aramaki and background tag queries. This is a specific failed
  lookup, not evidence that original posts never existed. No authentication or
  private-account endpoint was used.

The bounded fetch/inspection helper is
[`scripts/artwork_workflow_audit.py`](../scripts/artwork_workflow_audit.py).
Raw response bytes, SHA-256 receipts, decoding choices and exact upstream
verification are retained under ignored `.run/artwork_workflow_audit/`.
`--verify-upstream` reproduces all eleven full-variant matches across nine
records using those captured sources. Plain MLT is **not** parsed as HTML;
angle brackets and literal entity spellings remain intact.

The canonical original-source registry now gives each example explicit null
creator/editor/workflow fields and `verified: false`. Both ROUND and CONTEXT
detail panes display **production workflow status: UNVERIFIED** independently
of **original reference status: matched**. This is a scope correction and honest
research status, **not completion of the requested attribution**. No renderer,
skill, original crop, source artwork or GIF was altered.
