---
name: ascii-art-authoring
description: "Author and animate text art through observation, structural construction, contour-fit glyph articulation and comparison; preserve negative shapes, mark purpose and temporal correspondence. Covers Stone Story methods, monospaced art, proportional Shift_JIS / 2ch AA in MS PGothic or Saitamaar metrics, and static DR J spacing-and-layer stereograms."
---

# ascii-art-authoring

## Scope and provenance

This skill records the authoring method used by Gabriel Santos on Stone Story RPG,
separate stereogram guidance, and measured proportional-font observations.
The structural, observational and temporal extensions are operator-adopted guidance,
labelled separately from tutorial statements and corpus measurements; they are not
attributed to those authors.

| citation id | source |
|---|---|
| `P1` | ASCII-art Techniques & Animation Part 1, `o5v-NS9o4yc`, auto-captions |
| `P2` | ASCII-art Techniques & Animation Part 2, `h6a2BKPHPqA`, auto-captions |
| `TALK` | Roguelike Celebration 2019, `5sFVVQcUWVE`, human captions |
| `PAGE` | `stonestoryrpg.com/ascii_tutorial.html` archive, sections 1-14 |
| `DRJ3D` | DR J, *Guide to Drawing 3D Ascii Pictures*, Release v1.0, 1994, Leaping Off The Screen Enterprises; use only for static stereogram work through [stereogram authoring](references/stereogram-authoring.md), which links the staged verbatim source |
| `AAHUB-BK` | AAHub page 爆発・煙 (explosions and smoke), `https://aahub.org/mlt/a60392576bd5eefca3ed22d55606b85f`, 180 posts cited by AAHub post id (`res153`), measured in Saitamaar at 16 px |
| `SJIS-AUDIT` | unicode-glyph-morphology-explorer `docs/research/ascii/sjis_aa_skill_audit/` (README, `aa_slug_stats.py`, `bakuhatsu_kemuri_stats.json`), 2026-09-26, with the operator correction logged 2026-09-27 |
| `SJIS-CORPUS` | Local pinned TRAIN aggregate at `/Users/r/Projects/unicode-glyph-morphology-explorer/assets/glyphs/corpus/aahub_aa003_train.sjis_combos.v1.json` (sha256 `61b0537d…58f8258`, commit `661b220`), produced by `unicode-glyph-morphology-explorer/scripts/sjis_corpus_combos.py`: 114 AAHub training slugs, 23,363 posts, 457,065 lines, archive snapshot `3687cc5`, Saitamaar 16 px, 2026-09-27. The split owner is `/Users/r/Projects/screenshot-of-ascii-art-to-txt-converter/data/aahub_split.json` (sha256 `d61d856f…a8d500`; 57 held-out slugs). |
| `AA004-STYLE` | `unicode-glyph-morphology-explorer/docs/research/ascii/sjis_aa_line_art_style_aa004/` (README, `aa004_style_stats.py`, `results.json`, `candidate_idioms.json`): AA-004 TRAIN, 10,559 pages / 806,288 art pieces, archive `f498eb306`, Saitamaar 16 px, 2026-09-30. Style classes use unvalidated thresholds; exemplar readings are inferred, not artist intent or acceptance rules. |
| `STRUCTURAL-20261003` | Operator-requested structural-line audit amendment, 2026-10-03. Method, illustrative examples, limits and counterexamples: [structural line selection](references/structural-line-selection.md). Not a new corpus measurement or a claim about an individual artist's intent. |
| `OBSERVATIONAL-20261009` | Operator-requested synthesis of the hand-labelled AAHub swipe notes and tutorial precedents, 2026-10-09. [Structural reference](references/structural-line-selection.md#annotation-evidence-and-transfer-boundaries) owns exact note IDs, regional qualifications and source paths. Landscape, vegetation and kana guidance is operator-adopted, not attributed to Standard Combo or inferred from corpus frequency. |
| `TEMPORAL-20261009` | Operator-requested coherence contract, 2026-10-09. [Temporal reference](references/temporal-stroke-coherence.md) separates tutorial evidence, FL4512 design precedents and adopted operational rules. A proposed mechanism is not evidence of successful animation. |
| `REALIZATION-20261009` | Operator-requested platform-neutral implementation contract, 2026-10-09: [runtime realization](references/runtime-realization-contract.md). Defines admission, dynamic-field, material-color and reference-coverage obligations; not an implemented algorithm or evidence of subject approval. |
| `WINDOWS-AA-20261025` | Pinned recovered-editor/converter audit and operator-supplied construction witnesses: [tool capability versus construction](references/structural-line-selection.md#recovered-aa-tools-capability-is-not-construction-or-attribution). Separates manual reuse, local conversion and hybrid workflows; not original-artist attribution, Windows/font parity or temporal proof. |
| `CIRCLES-PROFILE-20261026` | Operator's updated AAHub `circle` My MLT: 51 saved entries / 45 distinct drawings, all original-text matched. [Rounded-construction coverage](references/structural-line-selection.md#rounded-constructions-beyond-one-circle-spelling) and [source routing](references/aahub-reference-index.md#operator-circle-profile-update-2026-10-26) include arches, nested eye rings, vessel ellipses, scallops, clustered fruit, crescents and textured turns. Static evidence, not a fixed template vocabulary or motion proof. |
| `COMPONENT-LIBRARIES-20261026` | [Role-organized component libraries](references/aahub-reference-index.md#role-organized-component-libraries): small faces/eyes/mouths; circles/spheres/lines/branching curves; large eyes/mouths; ears; patterns/gradients; effect lines; mechanical parts. Eight archived libraries are browsable by original section and complete entry in the morphology viewer. Source entries include notes; indexed is not visually reviewed, approved, or a proven LOD family. |

For AAHub sources, start with the [AAHub reference index](references/aahub-reference-index.md):
it routes by category to plain clickable pages, gives selected `aa[index]` source
locators, and preserves existing per-piece retain/reject annotations. Do not treat
locators as deep links or those examples as the whole AAHub corpus or blanket
approval of a page.

Auto-caption sources are noisy. Terms marked `[reconstructed]` were rebuilt from garbled text.

Apply this skill when the agent authors text art, a glyph vocabulary, a glyph material
contract, or a text-art animation. Sections 1-12 state the method on its native medium, a
monospaced cell grid. Their principles are not grid-specific: glyph shape and in-box position,
anisotropy, negative space, anti-aliasing by emptiness, dithering, material contracts and
mirroring govern proportional-font typeset art too. Section 15 is the addendum for proportional
fonts. It keeps sections 1-12 in force and restates only the placement mechanics, which change
from a uniform cell to a per-glyph advance lattice.

For a static picture-type ASCII stereogram, read [stereogram text-art
authoring](references/stereogram-authoring.md). Do not load or apply that reference for ordinary
text art, proportional-font art, or animation; its repeat-spacing method requires a monospaced
font and a still image.

For line-art tasks, read [structural line selection](references/structural-line-selection.md)
before choosing glyphs, simplifying a subject for another scale, or reviewing its readability.
This extension does not impose sparse line art on a requested block, filled or stereogram style.
The consuming project's explicit depiction, layout and motion contract remains authoritative;
authoring advice does not authorize renderer deletions or a different presentation architecture.

**Governing rule:** construct the depicted feature before choosing its glyphs. Select
gesture, attachments, overlaps, contacts, form turns and negative shapes by their
contribution to the intended read; articulate them with locally fitting glyph sequences
in the target font. Preserve feature correspondence through motion and the required
read through scale changes. Compare the whole shot, not just legal glyphs or local fits.

For animation, moving cameras, procedural text art or shimmer/crawl diagnosis, also read
[temporal stroke coherence](references/temporal-stroke-coherence.md). Static handwritten
references inform depiction; they do not establish temporal behavior or runtime acceptance.

For procedural or runtime implementation, also read [runtime realization
contract](references/runtime-realization-contract.md). Bind its feature records,
admission decisions, applicable field/color checks and subject-coverage ledger to
the consuming repository. An unbound schema is not an implementation specification.
The skill defines depictive obligations, not a renderer architecture. Keep a
project's detector, intermediate representation and pipeline choices in that
project; do not turn one implementation lane into a universal authoring method.

### Executor repair contract

This operator-requested process contract is not a tutorial quotation. For a repair,
**MUST** means a completion gate, not a suggested aesthetic preference.
Use the consuming task's canonical work record; do not create a parallel report or
assume this skill grants execution permission. The executor **MUST** bind the following
obligations to the actual editor, assets or runtime before changing them. A hand-authored
frame/layer can be an owner; an engine feature ID is not required.

| Required binding | Record before repair |
|---|---|
| Target | Affected feature/layer, intended read and exact note/reference regions with retain/reject decisions. Distinguish explicit requirements from proposed interpretations. |
| Output contract | Font and metrics, scale/shot, alphabet/material grammar, placement mode, text/paint authority, required motion and forbidden shortcuts. Do not silently substitute another mode. |
| Baseline and trigger | Identifiable artifact/revision, including relevant uncommitted state; reproducible shot/input/time sequence; observed defect and evidence location. An uninspected historical checkpoint is not an accepted baseline. |
| Cause and owner | Suspected failing decision, the file/function or authored layer that owns it, and an observation that could disprove the diagnosis. Mark a hypothesis as such until supported. |
| Acceptance | Observable required change, relationships that must remain unchanged, applicable counter-tests, permitted tolerances and who may execute/accept the checks. |

Missing inputs remain explicit gaps. Continue independent authorized work, but do not
invent labels, declare an unseen baseline accepted, or certify an unobservable result.
If the cause is unknown, diagnose before presenting an intervention as a repair.
Start subject coverage and provenance binding before subject changes, not as final
paperwork. Missing labels block claims of operator approval, not every independent
repair: separate supported transfers, reviewable proposals and genuinely blocked
decisions. Follow the runtime reference's dependency and collision gates; reducing
the size of an omission does not make it a valid repair.

**Repair loop:** reproduce → distinguish the failing decision → change its owner →
compare under the same conditions → challenge preserved behavior. Fix construction,
correspondence, articulation, layout or rasterization according to evidence; symptom
names alone do not select a subsystem. Do not move a defect downstream merely to hide it.

### Revision preservation and authorship gate

Operator-adopted correction, 2026-10-21; applies to repairs and re-authoring,
not a claim about tutorial authors. A rejected whole result can contain useful
passages. Inspect earlier native-font images **and their original text/glyph
records**, then identify what to retain, re-author or reject before replacing it.
Rejection of filler in one region is not a ban on tone elsewhere; “start again”
does not establish that every earlier construction should disappear. Re-express
useful relationships when source/pose changes prevent direct reuse.

- Preserve purposeful bounded dot/band transitions, folds, contacts and glyph
  relationships unless matched comparison supports their removal or replacement.
  Section 8 governs their purpose and thinning. No minimum dot count or universal
  sparse/dense prescription follows; an intentionally empty region stays empty.
  Do not import tone from unrelated references into an explicitly contour-only
  subject. The hollow-smoke examples in section 15.7 do not limit which other
  subjects may intentionally use contour-only construction.
- Distinguish **authored construction**, **authored native glyph passages**,
  **computed fitting/layout/transport**, and **export/raster verification**.
  Curves, landmarks, an alphabet or forced isolated tokens are not a finished
  neighboring two-dimensional text drawing. For an explicitly manual offline
  target, author and compare actual native text passages, including adjacent rows
  and protected gaps; fitting may propose candidates or handle declared mechanical
  work, not silently substitute for the requested glyph decisions. Runtime
  procedural realization remains valid under its own contract.
- Resolve known spatial failures in key views before extending a full animation.
  Preserve disputed complete alternatives and obtain external critique under
  sections 2 and 9; inspect partial motion before the expensive full sequence.
  “Candidate” labels do not waive this gate. Report still-only inspection honestly
  and follow the consuming project's authorized pre-edit playback exception.
- Audit the **meaning of checks** before reuse: a test requiring no tone, no
  interior marks or fewer glyphs is invalid when those marks carry required form.
  Replace the mistaken blanket condition with checks of the intended relationships
  and a known-bad removal/substitution counterexample. Do not invert acceptance to
  make the new output pass. Counts, native legality and GIF/text parity supplement
  visual comparison; none establishes drawing quality or manual authorship.

For each changed behavior, maintain this trace in the existing work record:

`requirement/reference → observed defect → cause/evidence → changed owner → check/result`

One row may cover a coherent group; no per-glyph paperwork is required. Compare before
and after with the same font, shot, inputs and timing unless one is the authorized
subject of the repair; declare that difference. A build or code diff checks implementation,
not the visual result. Numeric checks supplement actual-size comparison and, for temporal
repairs, normal-speed playback plus frame inspection. Do not invent a universal churn
threshold or use an aggregate score to excuse a failed contact, gap or required subject.

**Pass is conjunctive:** the named defect is absent under its trigger, the required read
and motion remain, the output contract is intact, and relevant counter-tests pass.
Include a counter-test against the tempting false fix: required moving water must still advance;
an overlap repair must retain required visible portions; a glyph-fit repair must retain
joins and negative shapes; a stability repair must permit legitimate view/event changes.
Use the temporal reference's applicable playback tests, marking exclusions with reasons.

If a check fails, retain its evidence and keep the repair open. If execution is unavailable
or reviewer-owned, hand off the exact trigger, expected result and unresolved hypothesis;
report **implemented, verification pending**, not **fixed**. Distinguish proposed,
implemented, observed and accepted states per requirement. Acceptance requires the
designated authority's explicit decision; a document update cannot supply it. A conflict
between representation and requirements must be escalated, not resolved by silently
relaxing the requirement. Change only authorized scope and preserve unrelated work.

---

## 1. Setup

1. The agent selects a text editor that accepts an arbitrary font `[P1 @ 00:01:08]`.
2. The agent uses a plain text editor by default `[P1 @ 00:00:51]`. Notepad++ is the editor
   used in production `[P2 @ 00:01:19]`. REXPaint and Playscii [reconstructed] are the named
   dedicated alternatives `[P1 @ 00:01:00]`.
3. The agent sets the editor to a dark theme before drawing `[P2 @ 00:01:37]`.
4. The agent confirms the font is monospaced `[P1 @ 00:14:00]`.
5. The agent confirms the font contains every glyph in the alphabet, including box drawing
   `[P1 @ 00:15:58]`.
6. The agent selects the cell aspect from the camera: 1:1 for top-down, 1:2 for isometric or
   side view `[TALK @ 00:05:37]`. Stone Story ships 16:29 `[P1 @ 00:17:21]`.
7. The agent keeps the glyph alphabet and a personal symbol-table file open beside the drawing
   `[P1 @ 00:38:23]` `[P1 @ 00:41:42]`.
8. The agent keeps the output as selectable text, never as an image `[P1 @ 00:00:45]`.

---

## 2. Authoring a still piece

1. Block the subject with rough shapes `[P1 @ 00:40:57]`.
2. Judge the block as unfinished; do not defend the first pass `[P1 @ 00:41:35]`.
3. For line art, before glyph substitution, select and reduce the subject's structural lines under 2.1
   `[STRUCTURAL-20261003]`. Then substitute single glyphs against the alphabet, one cell
   at a time `[P1 @ 00:41:53]`.
4. Empty any cell you are unsure about `[P1 @ 00:42:00]`.
5. Read the result after erasing; the missing shapes become visible `[P1 @ 00:42:07]`.
6. Add the coarse horizontals `[P1 @ 00:42:25]`.
7. Apply anti-aliasing to round the curved sides `[P1 @ 00:42:54]`.
8. Break seams that falsely merge overlapping parts with negative space `[P1 @ 00:39:52]`.
   Preserve intentional [split-stroke ownership](#split-stroke-ownership) when the forms
   remain distinct; sharing an intact glyph does not by itself make a false seam.
9. Enlarge the piece only after the small version reads `[P1 @ 00:43:04]`.
10. Author two variants of any contested detail and choose by eye `[P1 @ 00:36:24]`.
11. Delete the losing variant immediately `[P2 @ 00:15:27]`.
12. Produce three complete variants of a feature before choosing `[TALK @ 00:13:23]`.
13. Stop when the piece reads at speed in its shot `[TALK @ 00:13:35]`.
14. Time-box the piece; one hour is an admitted stopping rule `[TALK @ 00:19:09]`.

### 2.1 Observation, construction and mark hierarchy

For line art, use **intended shot → gesture and positive/negative shapes → constructed
relationships → selected feature paths → glyph articulation → actual-size comparison**.
Repeat when comparison changes the construction, not just the spelling
`[STRUCTURAL-20261003]` `[OBSERVATIONAL-20261009]`.

Name each mark group's **depictive function**—structure, form, material, tone,
atmosphere, motion or accent—and its independent **hierarchical role**—primary,
supporting or subordinate. No function has a predetermined rank. Rank by contribution
to the gesture and identity of the intended read, not by detector strength; the
[vocabulary](references/structural-line-selection.md#vocabulary) connects gesture,
identity, hierarchy, economy and gestalt grouping. Specify what the
group makes the viewer read; “texture,” “detail” and “variation” alone are insufficient.
Complexity is valid when it explains form, material, motion or atmosphere;
unexplained occupancy is **undirected density**.
This applies to lines and apparently structural marks as well as dots. More branching,
hatching or internal construction can over-describe a form and destroy its bushy,
soft or economical read. Compare a reduced construction without stripping away the
required silhouette, contacts or character; “structure first” does not mean “draw
every structural candidate.”

Select protected negative shapes with positive marks: branch intervals, openings,
overlap gaps, cloud interiors, accent spacing and foreground/background separation.
Emptiness is a constructed relationship, not unfinished fill. Include scene-scale
gesture—horizon, field edge, mountain line or canopy envelope—not only isolated objects.

- Select the visible silhouette portions, structural axes, semantic junctions,
  characteristic features and ground/contact relationships that carry this subject's read.
  These are candidate roles, not five mandatory layers on every object.
- Treat structural lines as authored perceptual decisions, not automatically detected
  image edges, complete contours, mesh edges or medial-axis skeletons. Such geometry
  can supply candidates; it cannot decide what deserves depiction.
- Apply **semantic line economy** at the intended viewing size: prefer a reduced
  candidate when comparison shows that it preserves identity, pose, topology,
  depth/contact, material separation, intentional focus and requested expression/style.
  Reassess the whole drawing after each removal; individually
  redundant strokes may not all be removed together.
- Preserve an internal stroke when it carries an essential trunk, limb, support,
  opening, fold, branch or object junction. An intact silhouette alone is insufficient.
- Compare the selected structure and a reduced variant in the actual font, size and shot.
  If those previews are unavailable, report readability as untested, not established.
- Iterate selection after glyph realization when the font cannot express a chosen cue;
  the sequence is a feedback loop, not a glyph-independent plan that must be preserved.

Economy means descriptive value per mark, not minimum ink. Use the relationship map,
regional reference interpretation and comparison receipt in the structural reference;
do not replace observation with a mandatory template or a stroke quota.

### 2.2 Reduce by perceptual role, not edge count

Use the default comparison order **identity structure → characteristic structure →
material indication → optional texture/detail**, not a fixed hierarchy. At smaller sizes,
remove dispensable detail, shading and secondary contours before identity-bearing axes,
junctions and silhouettes.
A texture or tone edge that carries identity belongs in the first tier, not automatically
the last. Re-author a smaller representation when deletion alone loses the read; random
edge thinning is not a scale design. Compare adjacent scale variants and preserve required
contacts, part relationships and valid temporal attachment. This is an authoring heuristic,
not a measured AAHub multi-size law or permission to omit required subjects
`[STRUCTURAL-20261003]`. If no candidate preserves the required read at that size,
report that size as unresolved; do not declare success by deleting the requirement.

**Four construction checks for proportional AA** (operator-adopted, source-bound
examples in the [structural reference](references/structural-line-selection.md#four-important-aa-construction-patterns)):

- **Let texture carry an edge when it already does.** Preserve the crown/volume
  envelope and its paper contrast; do not automatically trace an extra outline.
- **Let purposeful dots carry form, not just darkness.** Preserve the placement,
  direction, thinning and open paper that describe a fold, rim or light passage.
  Removing them can remove structure even when the silhouette remains intact.
- **Use selected interior strokes without boxing every feature.** Short,
  open-ended cues can explain turns/joints economically; choose their extent
  from the form and context, not a universal 2–4-glyph or “never closed” rule.
- **Construct meetings and continuations jointly.** Compare complete glyph
  alternatives, caps, surrounding rows and protected gaps at contacts/overlaps;
  independent straight-line fits do not establish a cooperating construction.

These are depiction obligations where applicable, not claims that a hand artist
used a named differential-geometric detector or that a particular glyph is mandatory.

### Iteration rules

- Iterate as a series of whole candidates, not local edits `[P1 @ 01:02:35]`.
- Do not settle on the first acceptable candidate `[P1 @ 01:02:45]`.
- Keep every prior version in the file and branch from an earlier one when a direction fails
  `[P1 @ 01:03:03]`.
- Run an external critique before committing to animation `[P2 @ 00:03:24]`.
- Adopt the reviewed variant over your own preference `[P2 @ 00:03:40]`.

---

## 3. Composition and layers

1. Author a scene as separate layers, not one canvas `[P1 @ 00:00:19]`.
2. Order layers back to front; the background layer is static and darker `[P1 @ 00:01:22]`.
3. Give each moving element its own layer and its own frame list `[TALK @ 00:01:05]`.
4. Give sub-details their own layer; small independent details accumulate `[P1 @ 00:02:14]`.
5. Store layers as blank-line-separated blocks in one text file, back layer first
   `[PAGE @ 01-sacrificial-pit-layers.txt]`.
6. Annotate omitted layers in prose inside the file `[PAGE @ 01-…:1122 "(tongue omitted)"]`.
7. Place non-drawn metadata glyphs, such as particle emission points, inside the art block
   `[P1 @ 00:03:24]` `[TALK @ 00:02:07]`.
8. Prefer a one-cell animated layer where the effect allows it `[TALK @ 00:01:46]`.

### Depth checklist

| rule | citation |
|---|---|
| Fast read is the acceptance criterion for depth. | `[P1 @ 00:37:14]` |
| When a shared glyph falsely merges two objects, repair that false connection; do not ban intentional split-stroke ownership. | False-connection example: `[P1 @ 00:36:47]`; qualification: operator-adopted rule below. |
| One repair for a false connection is a partial-coverage glyph placed away from the seam. | `[P1 @ 00:37:23]` |
| In that repair, the replacement connects to one object only; this is not a universal one-object-per-glyph law. | Repair example: `[P1 @ 00:37:34]`; qualification: operator-adopted rule below. |
| A deleted cell at a seam reads as a contact shadow. | `[P1 @ 00:37:42]` |
| In this seam-breaking repair, nominate the foreground element and break seams that falsely join it to the background. | Tutorial example: `[P1 @ 00:38:06]`; scope qualified by the operator-adopted rule below. |
| Erase glyphs from the background piece, never from the foreground piece. | `[P1 @ 00:40:16]` |
| Use a box-drawing junction glyph when you want the parts connected. | `[P1 @ 00:38:23]` |
| Connect where the parts are physically continuous, such as arm to shoulder. | `[P1 @ 00:39:13]` |
| Colour separation is a second, independent depth channel. | `[TALK @ 00:14:21]` |
| Erase behind a moving foreground part on every frame. | `[P2 @ 00:34:17]` |
| The target is a readable abstraction, not a likeness. | `[P1 @ 00:39:35]` |

### Split-stroke ownership

**Operator-adopted distinction, not a tutorial quotation:** one part of an intact
glyph can articulate a curve on one form while another part belongs perceptually
to a different form behind it. A glyph's drawing unit and its perceptual stroke
ownership are not the same thing. Keep that construction when the surrounding
strokes, open paper and overlap order make both forms readable; do not break or
delete it merely to enforce one object per glyph. This permits neither cutting
the glyph into independently rendered fragments nor showing hidden ink through
an occluder.

A **false connection** is an unintended merger of forms or a false physical
attachment. Repair that reading, not the mere fact of glyph sharing. Compare
the intact construction with a separated alternative at the intended font and
scale; preserve the curve, rear form and depth relationship that the construction
is meant to convey. For moving work, check that these relationships remain readable
through the relevant views; a still alone does not establish motion quality.

The [structural reference](references/structural-line-selection.md#split-stroke-ownership)
keeps this distinction separate from physical joins and caps. Its
[concrete examples](references/structural-line-selection.md#four-important-aa-construction-patterns)
link each cited PNG and original TXT directly. Those examples are contextual
construction evidence, not a claim that every pictured glyph has split ownership.

For line art, operationalize that target as the least structural description that
preserves the subject's intended read, not contour completeness or minimum glyph count.
Section 2.1's removal test includes pose, connections, contact and material separation
`[STRUCTURAL-20261003]`.

---

## 4. Glyph vocabulary

### 4.1 The alphabet (`PAGE §5`)

| row | glyphs | count | citation |
|---|---|---|---|
| Basic / classic | `` ` ~ ! ^ ( ) - _ + = ; : ' " , . \ / \| < > [ ] { }`` | 25 | `[PAGE §5]` `[P1 @ 00:18:06]` |
| Extended, preserves style | `´ ‾ ¡ ·` | 4 | `[PAGE §5]` `[P1 @ 00:18:28]` |
| Alphanumericals (whitelist) | `o O v V T L 7 U c C x X` | 12 | `[PAGE §5]` `[P1 @ 00:23:55]` |

Admission rule: a glyph is admitted if it fits the style, not because it is in the ASCII table
`[P1 @ 00:10:33]`.

Source precedence for this table: the author's written plate `[PAGE §5]` outranks the
auto-caption. P1 00:23:55 is captioned "o upper and lower case v t l seven"; the plate resolves
that to `o O v V T L 7`. A tool that encodes the caption reading (`oOvTl7`) is wrong. `x` is
admitted for patterns `[P1 @ 00:24:46]`; `U c C` are the marginal three `[P1 @ 00:24:37]`.

`'` and `´` are different glyphs with different roles: `´` mirrors the backtick `[TALK @ 00:07:12]`
and terminates the plated stair step `[PAGE §6]`; `'` belongs to the anti-aliasing set
`[P1 @ 00:35:19]` and pairs with `´` for a slight inclination `[P1 @ 00:27:39]`. Do not substitute
one for the other silently; if a font lacks `´`, record the substitution. Unicode is admitted where it preserves the style `[TALK @ 00:04:00]`, at the
cost of portability outside a downloaded file `[TALK @ 00:07:17]`.

### 4.2 The four extended glyphs

| glyph | role | citation |
|---|---|---|
| `´` | mirror of the backtick; shallow inclination when paired with `'` | `[TALK @ 00:07:12]` `[P1 @ 00:27:39]` |
| `‾` | occlusion-complement of `_`; drawn one row lower so the row above stays transparent | `[P1 @ 00:18:37]` `[P1 @ 00:19:14]` |
| `¡` | anti-aliasing of near-vertical lines | `[P1 @ 00:19:46]` |
| `·` | balances weight and negative space | `[P1 @ 00:19:58]` `[TALK @ 00:07:39]` |

Underscore and overscore look near-identical in isolation but differ materially under
occlusion; choose by what is behind the cell `[P1 @ 00:19:32]`.

### 4.3 Alphanumerical distraction

1. Treat every alphanumeric glyph as a gaze anchor `[P1 @ 00:22:48]`.
2. Expect it to engage language recognition and break immersion `[P1 @ 00:23:05]`
   `[P1 @ 00:23:12]`.
3. Place one only where you want the reader to look, such as an eye `[P1 @ 00:22:58]`.
4. Do not scatter alphanumerics through a piece `[P1 @ 00:23:31]`.
5. Restrict yourself to the twelve whitelisted glyphs `[P1 @ 00:23:55]` `[TALK @ 00:08:12]`.
6. Treat `U`, `c` and `C` as borderline; use them rarely `[P1 @ 00:24:16]` `[P1 @ 00:24:37]`.
7. Use `7` for a bent seated leg `[P1 @ 00:24:06]`.
8. Use `x` for patterns such as a fence or a grater, not for lines `[P1 @ 00:24:46]`.
9. Never use a letter outside the whitelist, for example `B` `[TALK @ 00:08:28]`.

### 4.4 Line and material combinations

**Contour-fit glyph articulation** is local geometric calligraphy: intact glyphs
articulate selected lines, regions and relationships. A glyph need not depict one
isolated path; apply [split-stroke ownership](#split-stroke-ownership) where appropriate.
Choose rendered ink, not a character name or category.
Compare candidates **in place**, including adjacent rows, in the target font and size:

1. required connection/separation and attachment;
2. endpoint continuation, tangent and concave/convex turn;
3. in-box ink position, coverage and protected negative shape;
4. line weight, edge character and material vocabulary;
5. correspondence with the same feature in adjacent frames, when moving.

Hard connection, layout and temporal requirements cannot be traded away for a lower
local raster error. Frequency, a hash, a motif or alphabet legality may supply candidates;
none proves local fit. Kana and other admitted glyphs must earn their position by the
same tests. Compare contested sequences, not just isolated glyphs
`[P1 @ 00:09:25–00:09:53]` `[P1 @ 00:25:59–00:30:55]` `[OBSERVATIONAL-20261009]`.

| combination | reads as | citation |
|---|---|---|
| `_ . - ´` (and its mirror) | classic shallow stair-step slope | `[P1 @ 00:27:04]` |
| `,` and `.` runs | the shallowest gradient | `[P1 @ 00:27:28]` |
| `'` plus `´` | a very slight inclination | `[P1 @ 00:27:39]` |
| `_` inside a slope | a deliberate bulge; it breaks linearity | `[P1 @ 00:26:53]` |
| `/` or `\` runs | the natural 60° diagonal | `[TALK @ 00:08:51]` |
| `\` → `\|` → `/` | the rotation triple; the vertical bar is the in-between | `[P2 @ 00:37:34]` |

Rules:

1. One angle has several material renderings; angle alone does not choose the material
   `[P1 @ 00:25:59]`.
2. Use a jagged rendering for rock, a clean rendering for a spider web `[P1 @ 00:26:18]`.
3. Learn the craft as a library of 2D glyph permutations on the grid, not as a 1D density ramp
   `[P1 @ 00:28:13]`.
4. Expect a small set of combinations to recur constantly; memorise them `[TALK @ 00:11:55]`.
5. Speed comes from memorised combinations, not from tooling `[TALK @ 00:12:02]`.

For source-bound multi-row examples, use the [hand, veil and tree
constructions](references/structural-line-selection.md#worked-multi-row-constructions).
Each binds original rows to a PNG, contributing marks, protected paper, conditional
variations and a removal/substitution counterexample. These are comparison tasks,
not universal glyph recipes or already-validated view variants. Try native glyphs
early: construction and articulation constrain one another; do not finish every
construction frame before discovering that its glyph passages do not fit.

For recovered AA editors/converters, read [capability versus construction and
attribution](references/structural-line-selection.md#recovered-aa-tools-capability-is-not-construction-or-attribution).
A reusable multi-row block, repeating brush, local image matcher and manually
revised native passage are different mechanisms. Transfer the observed cooperating
turns, paper and bounded tone—not an assumed artist workflow or a fixed stamp.
Missing output characters can exclude exact untouched output of one pinned build;
they do not prove that local matching cannot draw curves or that all AA is manual.

### 4.5 Material language contract

1. Declare a glyph set plus a combination rule for each material `[P1 @ 00:29:13]`.
2. Reuse that binding everywhere the material appears `[P1 @ 00:29:23]`.
3. Keep the binding consistent so the reader internalises it `[TALK @ 00:09:31]`.
4. Apply this to any project large enough to have repeated materials `[P1 @ 00:29:40]`.

Consistency means a **selection grammar**, not unconditional repetition of one glyph
or motif. Local geometry chooses among legal material renderings; do not stamp an
approved spelling around incompatible contours `[OBSERVATIONAL-20261009]`.

### 4.6 Anti-aliasing: spatial contour construction

Text-art spatial anti-aliasing uses partial glyph ink and deliberate empty units to
articulate a contour more finely than full-cell steps. Determine the intended path and
edge character first; select glyphs and spacing together. Judge the resulting curve,
corner or separation, not smoothness in isolation. This authoring technique is distinct
from **glyph rasterization** and **temporal construction/stability**; blur cannot repair a
wrong connection or unstable feature identity `[OBSERVATIONAL-20261009]`.

1. Anti-aliasing here means inserting empty cells, not blending `[P1 @ 00:34:39]`.
2. The problem case is the near-vertical line, called "off-vertical" `[P1 @ 00:34:54]`.
3. Without the technique a near-vertical has exactly two renderings `[P1 @ 00:35:12]`.
4. The anti-aliasing glyph set is `¡ ! . '` plus the space `[P1 @ 00:35:19]`
   `[TALK @ 00:11:00]`.
5. Test the vertical position of a joint glyph three ways: `.` sits too low, `'` sits too high,
   `:` sits in the middle `[P1 @ 00:09:25]`.
6. Use `:` to preserve a corner; `-` converts the corner to a curve `[P1 @ 00:09:44]`.
7. Some curves are unreachable without anti-aliasing `[P1 @ 00:35:45]`.
8. Leave a line deliberately aliased when you want scale texture `[P1 @ 00:36:02]` or a volume
   bulge `[P1 @ 00:36:18]`.
9. The tutorial varies anti-aliasing while authoring animation `[P2 @ 00:25:20]`.
   This does not authorize independent frame-local reselection: preserve the feature's
   sequence/phase until a justified pose, view, visibility or authored articulation
   change requires revision. Follow section 10 and the temporal reference
   `[TEMPORAL-20261009]`.

### 4.7 Drills

1. Type the stair-step run `_ . - ´` repeatedly; the tutorial page plates it as `_.-´` `[P1 @ 00:30:01]` `[PAGE §6]`.
2. Type the same run mirrored `[P1 @ 00:30:08]`.
3. Repeat until the pattern is motor memory `[P1 @ 00:30:08]`.
4. Copy a run and vary its angle `[P1 @ 00:30:26]`.
5. Extend the runs into curves by experiment `[P1 @ 00:30:40]`.
6. Take a plated pattern and draw its mirror by hand `[P1 @ 00:31:12]`.
7. Mirror art by typing the row in reverse order and substituting each glyph for its mirror;
   do not use a software flip `[P1 @ 00:01:46]` `[P1 @ 00:02:01]`.

---

## 5. Perspective and camera

The following is the Stone Story/isometric recipe, not a prohibition on a consuming
project's perspective camera. For perspective work, observe the actual projection:
re-author foreshortening, underside views, overlap and distance rhythm instead of merely
scaling a front-view motif. See the structural reference `[OBSERVATIONAL-20261009]`.

1. Default to isometric; do not construct true perspective `[P1 @ 00:13:01]`.
2. Build the isometric ground as a repeating diagonal-plus-horizontal glyph pattern
   `[P1 @ 00:13:12]`.
3. Eyeball backgrounds; good enough is the target `[P1 @ 00:13:35]`.
4. When a background feels wrong and you cannot say why `[P1 @ 00:11:37]`, escalate:
   1. Build a blocked 3D proxy of the scene from cubes `[P1 @ 00:11:50]`.
   2. Tune the camera field of view until the shot matches the intent `[P1 @ 00:11:57]`.
   3. Screenshot the proxy and use it as a reference asset `[P1 @ 00:12:17]`.
   4. Compare the art and the screenshot side by side to locate the error `[P1 @ 00:12:28]`.
5. Reserve the 3D-reference method for the scenes that fail by eye `[P1 @ 00:12:51]`.
6. Re-derive stroke direction from the subject's orientation in the shot `[P2 @ 00:18:31]`.

### Cell anisotropy (the medium's defining constraint)

| axis | property | citation |
|---|---|---|
| glyph placement | x carries twice the resolution of y in a 1:2 cell | `[P1 @ 00:33:31]` |
| detail inside a glyph | y carries four to five times the resolution of x | `[P1 @ 00:33:44]` |

Consequences:

- Shallow angles have the richest vocabulary because glyphs sit at many altitudes inside the
  cell `[P1 @ 00:32:28]` `[P1 @ 00:32:48]`.
- Angles between 60° and 90° are impoverished because glyphs are horizontally centred
  `[P1 @ 00:32:58]` `[TALK @ 00:10:17]`.
- The two levels run in opposite directions; no single anisotropic scale factor describes both
  `[P1 @ 00:34:01]`.

---

## 6. Style taxonomy (`PAGE §3`)

| style | rule | subject fit | citation |
|---|---|---|---|
| Block / ANSI | solid block glyphs used as low-resolution pixels; per-cell background colour is a second drawing channel | pixel-art-like scenes | `[P1 @ 00:06:02]` `[P1 @ 00:06:22]` |
| Filled | dense letterforms filling a silhouette; the only depth cue is the hole | automatic image conversion output | `[P1 @ 00:07:13]` `[TALK @ 00:04:20]` |
| Line | partial-coverage glyph strokes carrying selected contours and internal structure, not every boundary | organic characters and objects | line style: `[P1 @ 00:07:47]` `[TALK @ 00:04:42]`; structural extension: `[STRUCTURAL-20261003]`, 2.1 |
| Box drawing | junction and rule glyphs from the DOS set | geometric, mechanical, and UI | `[P1 @ 00:10:41]` `[TALK @ 00:05:06]` |
| Line + screen tone | structural strokes with a bounded fine-dot or hatch tone field used as a declared material; the smoke page's 2.4 % median ink share is descriptive, not a general target | smoke, explosions, lit surfaces | page observations: `[AAHUB-BK]` `[SJIS-AUDIT §1.2]`; structural extension: `[STRUCTURAL-20261003]`; see 15.7 |

Secondary axis inside line art: cartoon versus realistic `[P1 @ 00:54:10]`.

Learning route: copy an artist whose style you like, then diverge `[P1 @ 00:09:06]`
`[P1 @ 00:09:19]`.

---

## 7. Colour, foreground and background

1. Author the background layer one step darker than its content `[P1 @ 00:01:22]`.
2. Do not expect a lighting system; paint light into the palette assignment `[P1 @ 00:03:08]`.
3. A three-value grey ramp is sufficient for a lit scene `[P1 @ 00:03:01]`.
4. Carry value with ink density, not with the palette `[P1 @ 00:47:51]`.
5. Use a colour change as an alternative to the negative-space break `[TALK @ 00:14:21]`.
6. Reserve one character for transparency; Stone Story uses `#`, which is skipped at draw time
   `[P1 @ 00:51:39]`.
7. Assume white-on-black rendering; place solid glyphs high in a form so it reads top-lit
   `[TALK @ 00:18:43]`.
8. Check where a glyph sits vertically inside its cell; that position decides where the light
   lands `[TALK @ 00:18:57]`.
9. Prefer a solid box-drawing glyph over a hyphen where the hyphen leaves gaps that change the
   lighting `[TALK @ 00:18:34]`.

---

## 8. Dithering, shadows and ground patterns

### Dithering

1. Build a shading band by alternating two glyphs `[P1 @ 00:48:05]`.
2. Lighten a band by erasing members of it, not by swapping to a lighter glyph
   `[P1 @ 00:48:13]`.
3. Scatter dots at a rim to carry surface curvature `[P1 @ 00:48:21]`.
4. Without the rim dots, one object reads as two materials `[P1 @ 00:48:41]`.
5. Expect banded, cell-shaded regions rather than a smooth gradient `[P1 @ 00:47:58]`.
6. Use narrative context to resolve any read the glyphs cannot `[P1 @ 00:49:01]`.

### Mark-purpose test

For each dot field, hatch group or accent, name **reading + organization + owner**;
for example, “surface turn + rim-following gradient + the stone” or “falling leaves +
isolated spacing + individual trajectories.” Classify the field as discrete accents,
stipple/tone, material, form-following,
atmospheric or edge-transition marks, then specify its boundary, direction, grouping,
rhythm or perspective compression. A category alone is not a depictive function.
Apply the same test to dense inner lines, repeated stroke glyphs and branch networks;
replacing rejected dots with tonal hatching is not a correction. Conversely, rejecting
one interior fill does not reject every intentional tonal or atmospheric treatment.

Compare with the group removed in the actual composition. Retain it when removal loses
intended form, material, rhythm, atmosphere or expression; otherwise remove or redesign
it. Judge groups as well as individual marks. Dots can be deliberate without each dot
depicting a separate object; an organized gradient is not permission for generic filler
or a consuming project's forbidden screen-colour density ramp. Preserve the surrounding
emptiness/contrast that makes the group work `[P1 @ 00:48:21–00:48:45]`
`[OBSERVATIONAL-20261009]`.

### Ground patterns

1. Build a brick ground by copying a row and offsetting the duplicate `[P1 @ 00:49:40]`.
2. Expect the first pattern to be wrong `[P1 @ 00:50:07]`.
3. Enlarge, view, then correct `[P1 @ 00:50:15]`.

### Shadows

1. Shadows require a patterned or textured ground `[TALK @ 00:15:44]`.
2. Leave unpainted transparent space beneath a character; the missing pattern reads as a shadow
   `[P1 @ 00:51:13]` `[P1 @ 00:52:13]`.
3. Author shadows with the transparency character, not with a colour `[P1 @ 00:51:39]`.
4. Budget one edit per frame; apply shadows only where they pay `[P1 @ 00:52:05]`.

---

## 9. Animation process

The process is the same as animation in other mediums `[TALK @ 00:15:55]` `[P1 @ 00:52:52]`.
`PAGE §12` lists eight steps; `P2 @ 00:00:21` restates and then executes them.

### Step a — Find references

1. Search the literal subject `[P1 @ 00:52:52]`.
2. Search the cartoon abstraction of the subject `[P1 @ 00:53:01]`.
3. Search prior ASCII solutions of the subject `[P1 @ 00:53:20]`.
4. Collect references across sizes, including the smallest workable one `[P1 @ 00:53:38]`.
5. Search your own shipped assets first `[P2 @ 00:00:59]`.
6. Paste every reference into the working file `[P2 @ 00:01:09]`.

### Step b — Concept

1. Sketch several concepts, on paper if useful `[P1 @ 00:54:37]`.
2. Concept the parts as well as the silhouette: an arm, a hand, an eye `[P1 @ 00:54:50]`.
3. Keep off-model sketches in the file `[P2 @ 00:03:55]`.
4. Differentiate the silhouette from the existing cast `[P2 @ 00:03:06]`.
5. Concepting protects the expensive animation stage `[P1 @ 00:54:59]`.

### Step c — Primary keyframe

1. Choose the pose that carries the character's personality `[P1 @ 00:55:12]`.
2. Choose by narrative role, not by drawing quality `[P2 @ 00:04:11]` `[P2 @ 00:04:17]`.
3. Derive every later frame from this one `[P1 @ 00:04:46]`.
4. Do not plan animation before this frame exists `[P1 @ 00:55:31]`.

### Step d — Test size and composition

1. Test the size inside the real shot before animating `[P1 @ 00:55:42]`.
2. Place the player character beside the new one to calibrate scale `[P2 @ 00:02:50]`.
3. Borrow proportions from a shipped character `[P2 @ 00:03:00]`.
4. Measure limb lengths in cells and check them `[P2 @ 00:08:56]`.
5. Reserve composition space before drawing an appendage `[P2 @ 00:08:06]`.
6. Failure case: an oversized boss had to be redrawn, costing the whole animation
   `[P1 @ 00:55:51]`.
7. Steps b, c and d may be merged for speed `[P2 @ 00:02:42]`.

### Step e — Plan animations

1. Name every animation the character needs `[P1 @ 00:56:34]`.
2. State each animation's length in seconds and its frames per second `[P1 @ 00:56:34]`.
3. Use the plan as a cost estimate `[P1 @ 00:56:58]`.
4. Write the plan down `[P1 @ 00:57:24]`.
5. Fix the frame-file naming shorthand at plan time `[P2 @ 00:05:09]`.
6. Rank the animations against the time budget `[P2 @ 00:05:16]`.
7. Complete one animation before starting the next `[P2 @ 00:05:29]`.

### Step f — Keyframes

**Operator-adopted construction checkpoint:** compare actual native glyph passages
in the relevant key views, then test a short transition before extending the batch.
Follow the [staged checkpoint](references/temporal-stroke-coherence.md#native-glyph-checkpoint-before-a-longer-batch).
Construction-only frames diagnose paths and relationships; they do not establish
glyph fit or approve the full animation. This does not require hand-authoring every
procedural runtime frame or impose a particular rendering pipeline.

1. Choose keyframes that define the planned animations `[P1 @ 00:57:38]`.
2. Draw the extreme poses first `[P1 @ 00:58:11]`.
3. Never author in playback order `[P1 @ 00:03:59]` `[P1 @ 00:58:11]`.
4. Promote a satisfactory concept sketch directly to a keyframe `[P2 @ 00:05:36]`.
5. Explore cheap facial motion, such as a blink or a two-frame mouth, before expensive body
   motion `[P2 @ 00:05:54]` `[P2 @ 00:06:59]`.

### Step g — Tween

1. Take the in-between count from the plan `[P1 @ 00:59:39]`.
2. Draw the first frame, then the last frame `[P1 @ 00:59:53]`.
3. Draw the middle in-between next `[P1 @ 00:59:53]`.
4. Bisect each remaining gap recursively `[P1 @ 01:00:06]`.
5. For an even gap, draw the middle pair `[P1 @ 01:00:13]`.
6. Onion-skin substitute: paste both keyframes into the in-between cell as a partial merge,
   then resolve it `[P2 @ 00:14:03]`.
7. Mark the before position and the after position of a glyph inside the in-between, then place
   the glyph between them `[P2 @ 00:32:15]`.
8. Animate the foreground part first `[P2 @ 00:33:04]`, or start from the background part
   deliberately `[P2 @ 00:37:07]`.
9. Skip in-betweens for parts the body occludes `[P2 @ 00:36:47]`; omit a fully hidden part
   entirely `[P2 @ 00:30:50]`.
10. Verify symmetry by counting cells on each side `[P2 @ 00:14:44]`.
11. Choose arc magnitude in whole cells and test one row against two `[P2 @ 00:15:16]`.
12. Track a contact point frame by frame along the body `[P2 @ 00:22:10]` and verify contact
    continuity across the full frame set `[P2 @ 00:23:19]`.
13. Accept that some in-betweens fall on a half cell and have no representable position
    `[P2 @ 00:37:55]`.
14. Revise the in-between count during work rather than defending the plan `[P2 @ 00:29:33]`.

### Step h — Test and polish

1. Draw about half the in-betweens, then play the animation `[P1 @ 01:00:33]`.
2. Look for jitter and for repeating symbols stacking into weird patterns `[P1 @ 01:00:42]`.
3. Scroll the text file quickly as a zero-cost preview `[P2 @ 00:39:03]`.
4. Count the rows in the tallest frame `[P2 @ 00:40:13]`.
5. Pad every other frame at the top to that height before rendering `[P2 @ 00:40:47]`.
6. Tune the playback rate after the first render `[P2 @ 00:42:18]`.
7. Add holds by repeating frames `[P2 @ 00:42:51]`.
8. Run a final polish pass over the complete frame set `[P1 @ 01:00:58]`.
9. Import by duplicating an existing animation asset and moving the frame data in
   `[P2 @ 00:43:14]`.
10. Preview in a dedicated animation-test scene `[P2 @ 00:44:19]`.

---

## 10. Timing recipe

| device | instruction | citation |
|---|---|---|
| part tempo | give different parts different tempos on purpose | `[P1 @ 00:05:39]` `[P2 @ 00:25:20]` |
| prop tempo | let a prop drive extra frames outside the body cycle | `[P1 @ 00:05:31]` |
| walk cycle | build a 4-frame leg cycle; add further groups for props (poison adept: 4 + 4 + 2 = 10 frames) | `[P1 @ 00:05:13]` `[PAGE @ 02-poison-adept-walk-cycle.txt]` |
| overshoot | insert a pre-final frame that passes the rest pose | `[P2 @ 00:26:46]` `[P2 @ 00:28:30]` |
| settle | return to the rest pose after the overshoot | `[P2 @ 00:28:42]` |
| stagger | make parts arrive at different times; the arms arrive last | `[P2 @ 00:27:03]` `[P2 @ 00:28:08]` |
| hold | repeat a pose across consecutive frames | `[P2 @ 00:27:48]` |
| bounce | repeat one frame after a move to add a bounce | `[P2 @ 00:39:17]` |
| drag | let the body lead and the limb trail, to read as weak | `[P2 @ 00:30:08]` |
| no dead frame | keep at least one cell of change in every frame | `[P2 @ 00:31:09]` |
| motion blur | type vertical dashes | `[P1 @ 00:03:16]` |
| growth effect | start with one symbol, grow the line, then break the line up | `[TALK @ 00:03:01]` |
| reuse | reverse the body frames for the mirror action, but redraw the limbs | `[P2 @ 00:39:43]` |

### Subtractive animation

1. Draw the finished object as the keyframe `[P1 @ 01:01:20]`.
2. Erase one coarse layer per frame `[P1 @ 01:01:30]`.
3. Subdivide each layer into per-unit deletions `[P1 @ 01:01:56]`.
4. Copy the frame, delete one unit, repeat `[P1 @ 01:02:03]`.
5. Re-sort the frames into playback order `[P1 @ 01:02:17]`.
6. Apply this to any accretive animation; authoring order and playback order are independent
   `[TALK @ 00:17:26]`.

### Temporal coherence

**The depicted feature owns identity; glyphs are its articulation and cells/advances
are its placement domain.** Do not rebuild identity from screen position, visible
membership, enumeration order or the currently clipped path. Maintain correspondence
of the path, contacts, junctions, negative shapes and sequence phase before selecting
glyphs. A valid glyph change can preserve a feature; an unchanged glyph can still slide
off it. Camera motion is not an animation keyframe, although it can legitimately change
projected form or visibility `[TEMPORAL-20261009]`.

For an unchanged projected feature under translation, transport its existing articulation;
do not respell it because it crosses cells. Where a strict text lattice cannot represent
that transport, use only the project's declared placement/keyframe policy and report
unresolved motion—not implicit freezes, whole-run suppression or off-contract offsets.
Floating/intact-run translation does not permit internal glyph crawl. Neither mode may
claim stability by stopping required water, foliage, object or camera motion.

For changing form, select coherent sequences under persistent correspondence. Preserve
phase through clipping and path-length changes; normalized arc length recomputed over
each visible fragment is not stable identity. Hysteresis retains only still-valid
choices, never incorrect contact, occlusion or attachment. Read the temporal reference
for anchoring, event rules, separate raster diagnostics and playback acceptance tests.

**Construction-preserving scale refinement:** as a form approaches, preserve its
corner/turn, junction and negative-shape relationships while extending or locally
refitting the intervening whole-glyph runs. The anchors follow the projected
feature, not fixed screen positions; native glyph masks are not stretched.
This is **persistent feature identity with variable articulation**, not a promise
that every codepoint survives. The operator-confirmed **church INTERIOR
walkthroughs**, exact boxed passages, source records and architectural boundaries
are bound in [the temporal reference](references/temporal-stroke-coherence.md#construction-preserving-scale-refinement).

Tutorial precedents (subject to the consuming project's motion contract):

1. Preserve the glyph pattern wherever the feature's projected form, visibility and
   authored phase have not changed
   `[P2 @ 00:20:18]`.
2. Do not let a dense region collapse to empty between frames; either animate the density out
   or fill it `[P2 @ 00:24:50]` `[P2 @ 00:24:59]`.
3. Keep a glyph whose absence breaks a neighbouring form `[P2 @ 00:35:09]`.
4. Erase behind a moving foreground part on every frame `[P2 @ 00:34:17]`.
5. Accept approximation on fast frames `[P2 @ 00:19:29]` `[P2 @ 00:36:30]`.

---

## 11. Falsifiers

Use these to decide whether a piece violates a principle. Each falsifier names the observable
defect, then the rule it breaks.

### Glyph vocabulary

| observation | verdict | rule |
|---|---|---|
| A letter outside `o O v V T L 7 U c C x X` appears in the art. | violation | `[P1 @ 00:23:55]` `[TALK @ 00:08:28]` |
| Alphanumerics are scattered across the piece rather than placed at one focus. | violation | `[P1 @ 00:23:31]` |
| The eye lands first on a glyph the author did not intend as a focus. | violation | `[P1 @ 00:22:48]` |
| The piece draws from the whole ASCII table rather than a bounded subset. | violation | `[P1 @ 00:18:06]` |
| The same material changes selection grammar without a depictive reason; local geometry-dependent variants are not a failure. | violation | 4.5 |
| A near-vertical line is jagged where smoothness was intended. | violation | `[P1 @ 00:34:39]` `[TALK @ 00:10:39]` |
| A curve was declared impossible without trying the `¡ ! . '` set. | violation | `[P1 @ 00:35:19]` |
| `_` is used where the row above must show background through the cell. | violation | `[P1 @ 00:19:14]` |
| A corner became a curve after a `-` was substituted for a `:`. | violation | `[P1 @ 00:09:44]` |

The whitelist rows judge glyphs that read as letters. In proportional art, narrow Latin glyphs
such as `i l j |` are drawn as 3-4 px strokes and hatching, and read as shapes. Judge them by
section 15.6, not by the whitelist.

### Composition and depth

| observation | verdict | rule |
|---|---|---|
| Two overlapping objects share a glyph and read as one object at speed. | violation | `[P1 @ 00:36:47]` `[P1 @ 00:37:14]` |
| A break glyph touches both objects instead of one. | violation | `[P1 @ 00:37:34]` |
| Glyphs were erased from the foreground piece to create the break. | violation | `[P1 @ 00:40:16]` |
| A part crossing in front of the body has no negative-space break. | violation | `[P2 @ 00:10:13]` |
| A dithered region splits into two apparent materials at the rim. | violation | `[P1 @ 00:48:41]` |
| A band was lightened by swapping to a lighter glyph instead of erasing members. | violation | `[P1 @ 00:48:13]` |
| A shadow is drawn over an unpatterned ground. | violation | `[TALK @ 00:15:44]` |
| A shadow is painted with a colour rather than the transparency character. | violation | `[P1 @ 00:51:39]` |
| Layers are merged into one canvas rather than stored as ordered blocks. | violation | `[P1 @ 00:00:19]` `[P1 @ 00:01:22]` |

### Structural selection and scale (line art)

Judge these through side-by-side target-size previews, not stroke counts alone.
These apply `[STRUCTURAL-20261003]` and `[OBSERVATIONAL-20261009]`, sections 2.1–2.2,
4.4 and 8, with the structural reference's regional evidence.

| observation | verdict | test |
|---|---|---|
| A reduced variant preserves identity, pose, connections, contacts, material separation and intended style, while the extra strokes add clutter. | over-description | Retain the clearer reduced variant; do not infer a universal stroke quota. |
| An interior stroke was removed because the outer silhouette survived, but a limb, trunk, support, opening or junction no longer reads. | structural loss | Restore or re-express the missing relationship. |
| All detected edges were spelled, or ranked by detection strength, without deciding what they contribute to the read. | selection stage missing | Assign perceptual roles and compare a deliberately reduced candidate. |
| A smaller variant keeps ornamental detail but loses the subject's identity or pose. | wrong scale priority | Promote the necessary cue, even when it is a texture, tone edge or interior mark. |
| Individually harmless deletions collectively disconnect or flatten the drawing. | invalid combined reduction | Reassess the complete candidate after each deletion. |
| Scale changes cause arbitrary stroke replacement on unchanged parts. | temporal defect remains | Inspect the transition; a good still is not evidence of coherent motion. |
| A locally approved region is copied together with explicitly rejected dots/fill, or a note for another project is treated as this project's target. | reference misread | Record region, retain/reject and intended transfer; respect qualifications. |
| A frequent/legal glyph misses the required curve or junction, or repeated clumps replace observed patch rhythm. | articulation failure | Compare alternatives in context under 4.4 and the structural reference. |
| Removing a dot/hatch group changes none of its claimed form, material, rhythm or atmosphere. | unsupported mark purpose | Remove or redesign; inspect the whole composition under section 8. |

### Perspective and font

| observation | verdict | rule |
|---|---|---|
| A 1:1 cell is used for an isometric or side view. | violation | `[TALK @ 00:05:37]` |
| A 1:2 cell is used for a top-down game and the tiles read as wrong. | violation | `[P1 @ 00:16:41]` |
| A vanishing-point construction replaces an explicitly requested Stone Story isometric construction. | violation in that mode, not a universal perspective ban | `[P1 @ 00:13:01]`, section 5 scope |
| A background was reworked by eye more than twice without building a 3D proxy. | violation | `[P1 @ 00:11:50]` |
| Stroke direction was carried over unchanged when the subject's orientation changed. | violation | `[P2 @ 00:18:31]` |
| The chosen font is missing box-drawing or extended glyphs used in the art. | violation | `[P1 @ 00:15:58]` |
| The art is delivered as an image rather than as text. | violation | `[P1 @ 00:00:45]` |

### Animation

| observation | verdict | rule |
|---|---|---|
| Frames were drawn in playback order. | violation | `[P1 @ 00:03:59]` |
| In-betweens were drawn before both bounding keyframes existed. | violation | `[P1 @ 00:59:53]` |
| Animation started before the size was tested in the real shot. | violation | `[P1 @ 00:55:42]` |
| Every part moves on the same tempo. | violation | `[P1 @ 00:05:39]` |
| Every part arrives at the rest pose on the same frame. | violation | `[P2 @ 00:28:08]` |
| A limb reaches its rest pose without an overshoot. | violation | `[P2 @ 00:28:30]` |
| A frame is identical to its predecessor and was not intended as a hold. | violation | `[P2 @ 00:31:09]` |
| A feature changes glyph pattern although its projected form, visibility, attachment, material state and authored articulation event are unchanged. | violation | `[P2 @ 00:20:18]`, section 10 qualification |
| A dense region becomes empty between adjacent frames. | violation | `[P2 @ 00:24:50]` |
| Frames have unequal row counts at render time. | violation | `[P2 @ 00:40:47]` |
| In-betweens were drawn for a part the body fully occludes. | violation | `[P2 @ 00:36:47]` |
| The animation was rendered complete before any partial playback test. | violation | `[P1 @ 01:00:33]` |
| The rendered animation jitters, or stacked repeated symbols form a moiré pattern. | violation | `[P1 @ 01:00:42]` |
| An accretive build-up animation was authored forwards frame by frame. | violation | `[P1 @ 01:01:30]` |
| Camera-only translation rekeys an unchanged feature, respells an intact floating run, or shifts its internal AA phase. | unexplained churn/crawl | Section 10; temporal reference correspondence/translation test |
| Clipping or extending one end redistributes marks along the surviving stroke. | phase crawl | Preserve persistent sample correspondence; do not renormalize the visible fragment |
| A rear/overlapping run is hidden wholesale to avoid layout conflicts although its visible structure is required. | popping/omission, not stability | Resolve under the project contract or report unresolved |
| A smaller glyph span is hidden solely because its layout overlaps, without a supported scene-visibility decision. | the same omission at smaller scale | Collision is not occlusion; preserve required visible structure and legal intact glyphs together |
| Codepoints are stable but ink weight sparkles during motion. | raster stability unproven | Inspect raster coverage, sampling, scale and paint separately from identity |
| A repair freezes motion, delays real occlusion, ghosts old marks or drops required structure. | invalid repair | Temporal reference event and motion tests |

### Runtime realization and reference coverage

These apply to runtime/procedural tasks under `REALIZATION-20261009`, not as new
claims about the tutorial or automatic approval of any subject.

| observation | verdict | test |
|---|---|---|
| A detector, template or hash publishes marks with no inspectable admission rule tied to the intended read. | candidate mistaken for depiction | Trace the feature record, admission decision and implementation owner. |
| Adjacent wave/field regions have independent phases with no authored relationship, or shore breaks are detached from incoming fronts. | dynamic-field contract missing or violated | Compare propagation, front correspondence and contact-event playback. |
| A restored tint value is called a color repair without comparing required material pairs through the final output. | color acceptance absent | Hold structure/articulation fixed and inspect paper, ink, light, atmosphere and composition. |
| A subject is attributed to operator labels although its source is undecided, unavailable or approved only for another region/project. | unsupported provenance | Check that subject's coverage row and pinned reference. |
| Required content is silently omitted because its candidate is unresolved. | invalid admission fallback | Retain the requirement and expose the unresolved result; do not claim completion. |

### Process

| observation | verdict | rule |
|---|---|---|
| The first candidate was shipped without a second variant. | violation | `[P1 @ 01:02:45]` `[TALK @ 00:13:23]` |
| A contested detail was decided by argument rather than by drawing both variants. | violation | `[P1 @ 00:36:24]` |
| Prior versions were deleted, leaving no earlier state to branch from. | violation | `[P1 @ 01:03:03]` |
| A character was animated without external critique of the primary pose. | violation | `[P2 @ 00:03:24]` |
| The animation plan has no seconds and no frames-per-second figure. | violation | `[P1 @ 00:56:34]` |
| Polish continued past the point where the piece reads in its shot. | violation | `[TALK @ 00:13:35]` `[TALK @ 00:19:09]` |
| A cell was left uncertain rather than emptied. | violation | `[P1 @ 00:42:00]` |
| The piece was authored at full size from the start. | violation | `[P1 @ 00:43:04]` |

---

## 12. Known gaps

The sources do not state: frame timing in ticks or frames per second for any shipped animation;
how the engine addresses layers beyond blank-line-separated blocks; whether the transparency
character applies to layers as well as sprites; or the full palette model. Do not invent these.

---

## 15. Addendum: proportional-font typeset art (Shift_JIS / 2ch AA)

### 15.1 Scope and status

This addendum covers text art typeset in a proportional font, where every glyph has its own
advance width. The main case is Shift_JIS / 2ch AA, authored for MS PGothic metrics and rendered
on AAHub in Saitamaar, a free face with the same metrics.

It is not a separate method. Sections 1-13 stay in force. This section keeps each of their
principles and restates only the placement mechanics, because the placement unit changes from a
uniform cell to a per-glyph advance lattice.

The original proportional-font observations here are measured from `[AAHUB-BK]`
by `[SJIS-AUDIT]`. They are not stated by an author the way P1, P2, TALK and PAGE
state the Stone Story rules. That source is one page, on one subject (smoke and
explosions). The separately labelled `[STRUCTURAL-20261003]` guidance is
operator-adopted, not a finding of these measurements or of `[SJIS-CORPUS]`.

`[SJIS-CORPUS]` repeats the counts over 114 AAHub slugs covering subjects including character,
face, vehicle and object pages. It records whitespace-law observations and occurrences of the
15.5 idioms beyond the smoke page; it does not establish a universal law of artistic use.
It measures how often each combination occurs, not
what it depicts. The readings in the 15.5 table still come from `[AAHUB-BK]` (section 15.10).

`[AA004-STYLE]` adds broad AAHub counts and heuristic style classes, but supplies neither
human-validated class labels nor a universal density, emptiness, closure or tone rule. Use its
measurements as corpus description, not numeric aesthetic gates; its contextual readings remain
inferences from exemplars. For distinctions between a depicted cue and a mathematical feature,
see [structural line selection](references/structural-line-selection.md#observed-depiction-and-mathematical-predicates).

The opt-in stereogram reference is unaffected. A stereogram still needs a monospaced font, and
its falsifier "a proportional font was used" still holds `[DRJ3D §2]`.

#### 15.1.1 Local corpus paths, split, and admission gate

For AA-004 MLT-crawl work, read [AA-004 corpus routing](references/aa004-corpus-routing.md)
before opening records or measuring/rendering art. It owns the newer folder-grouped
partition and numeric-entity decoding; the AA-003 membership below is not an
AA-004 admission rule. Do not transfer AA-003 measurements to AA-004 without measuring.

The AA-003 local AAHub archive is `/Users/r/Projects/ascii-art-archive/collections/aahub/`.
The deterministic partition owner is
`/Users/r/Projects/screenshot-of-ascii-art-to-txt-converter/data/aahub_split.json`;
the TRAIN aggregate is the `[SJIS-CORPUS]` file named above. Its `per_slug` keys
are the TRAIN membership (114 at the inspected source), not the split file's
`expected_slugs` total or a directory subtraction. Assert that these keys are
disjoint from `held_out_slugs`, and that the aggregate's `split_sha256` matches
the actual split-file SHA-256 before any admission measurement. A TRAIN page is
`<archive-root>/<slug>/resNN.txt` with its sibling `manifest.txt` (some archive
revisions use `resK-NN.txt`; resolve the name through that slug's manifest,
never by renaming a path). A held-out page must come from one of the 57 slugs
in `held_out_slugs` in the split file, at the same archive root. The local
archive contains utility manifest directories in addition to art slugs, so a
naive directory difference is not a held-out partition. Derive and record the
actual per-slug path list from those TRAIN keys and the held-out list, then assert every selected path
has a manifest and that no held-out path was opened for TRAIN measurements.

The checked-in compiler is
`/Users/r/Projects/asciicker-Y9-2/scripts/compile_true_ff_outline_language.py`.
Its admission contract is exact and mode-qualified:

```bash
python3 scripts/compile_true_ff_outline_language.py --help
python3 -c 'import json; d=json.load(open("godot_project/assets/glyphs/true_ff/outline_language.v1.json")); print([(g["name"], g["mode"], len(g["sequences"])) for g in d["groups"]])'
```

The source evidence sections are `idioms`, `bigrams_outline`,
`trigrams_outline`, `stacks_outline`, and `bands`; operator semantic admissions
are separately labelled. Check each candidate as `(mode, sequence)` against
the compiled `groups`, and check every character against the native Saitamaar
catalog for `has_ink` and advance. A glyph's presence in the font catalog or
in a legacy example is not TRAIN admission. At the current checked-in source,
the catalog has `m` and `M` (both native 12 px advances with ink), while the
TRAIN summary has no `m`/`M` `top_glyphs` entry and the compiled
`train_empty`, `train_bounded_fill`, and `train_sparse_scatter` groups contain
no `m`/`M` sequence. Therefore `m` and `M` are Saitamaar catalog glyphs, not
admitted in those compiled modes; do not call them admitted “training glyphs”
without a new source-backed or explicitly labelled semantic admission and a
compiler rerun. Absence from the truncated `top_glyphs` table does not establish
absence from raw TRAIN texts. Compiled admission and corpus occurrence are
different claims.

The Madonna/Saitama mapping is also explicit: the local converter expected
text `/Users/r/Projects/ascii-art-archive/collections/converter/sample/proportional/madonna.expected.txt`
is byte-identical to
`/Users/r/Projects/ascii-art-archive/collections/aahub/shingu-butsugu-mingeihin-zou/res424.txt`;
verify with `sha256sum` before citing it. It is a structural reference, not
an admission override. Render or measure proportional art with the local
`/Users/r/Projects/ascii-art-archive/collections/aahub/Saitamaar.ttf` (record
its SHA-256) or the checked-in atlas/catalog; converter calibration and
Madonna structure never supply missing TRAIN glyph evidence.

For the Stone Story corpus, the locally available roots are
`/Users/r/Downloads/stone-story-consolidated/` and
`/Users/r/Downloads/stone-story-official/`. Record the exact category/slug
directory and `manifest.txt` before using a page. In a base foreground layer,
`#` is the designated transparent character and is skipped at draw time; an
overlay/part layer is opaque authoring content unless its source contract says
otherwise, so spaces in an overlay are not silently treated as alpha. `resNN`
names script blocks (full poses or offset part layers), not necessarily
individual frames. Record
the frame boundaries (`%%` in the local official text where present), the
frame IDs, duration/FPS pacing, and every repeated frame or hold explicitly.
Where the selected source declares `{repeat:N}`, count its holds/repetitions
in the timing receipt rather than treating them as extra poses. Do not invent
that syntax when the selected source does not contain
it. Full-width spaces and punctuation are width-bearing glyphs: preserve them
as grid breaks and record their codepoints rather than normalising them to
ASCII spaces. If a requested local root or manifest is absent, report that
output as unavailable; never promise a corpus measurement from an unverified
path.

#### 15.1.2 Corpus counts are not semantic labels or a complete vocabulary

Counting audit, 2026-11-04: the AA-003 aggregate contains 23,363 `res*.txt`
records in 114 topic directories, not 23,363 independent artists or validated
drawings. Its producer is morphology's `scripts/sjis_corpus_combos.py`;
`scripts/sjis_corpus_audit.py` reproduces the table/filter audit and optionally
replays raw counts from the pinned TRAIN Git blobs. The detailed findings belong
to that repository's `docs/code-provenance.md` counting-audit section.

- **Class is not function.** `glyph_class` uses codepoint ranges and fixed sets.
  `kana` does not mean written text; `kanji` does not mean tone. The same character
  may be drawing, lettering or both depending on its occurrence and neighbors.
  Do not exclude drawing kana/kanji using these labels.
- **The legacy stroke filter is incomplete and context-blind.** It accepts
  `∠ ゝ 丿 乂 从 ｿ`, excludes useful `ﾊ ハ し て 川 人 弋 寸 心`, and admits
  filled `■`. These are facts about the filter, not a new allowlist/denylist.
  Section 15.5 is an example idiom table, not an exhaustive list of stroke kana.
- **Missing is not rare or forbidden.** The snapshot has 4,469 distinct glyphs,
  but `top_glyphs` retains only 300. Each sequence/stack table also retains at most
  300 entries. The three stored outline tables cover 78 distinct glyphs; their
  rendered outline subset covers 43. An external bank intersection may be smaller.
  Neither union is the corpus alphabet. State which table/filter/truncation caused
  an omission; obtain full counts before making a rarity claim.
- **Counts are not artist preferences.** Raw occurrences include labels/captions,
  long hatching runs and repeated pieces; no artist identity, deduplication or
  per-work/subject normalization is applied. A frequency-based cost is an explicit
  modeling hypothesis, not an artist prior established by this data. It cannot
  overrule required shape, joins, protected paper or a source-supported rare form.
- **Sequence labels do not establish construction.** Bigrams/trigrams count
  overlapping adjacent codepoints without U+0020/U+3000, not measured ink contact.
  Other Unicode spacing can remain in legacy tokens; it is still spacing, not ink.
  Stacks test advance-box centres on adjacent rows within 3 px, not actual stroke
  joins or common ownership. `*_outline` means not-all-fine-texture (both members
  for stacks), not a verified contour. Page tags count all kana toward outline
  and all kanji toward tone; they are unvalidated heuristics, not style labels.
- **Do not blanket-remove heavy/filled glyphs.** Compare their complete native ink
  in context; they can construct required weight, bands, foliage or solid shapes.
  Corpus categories and global frequency cannot decide their suitability.

Use counts to locate candidate passages, then inspect original text plus native
images and the relevant occurrence roles. Keep TRAIN/held-out and project-specific
compiled admission separate. Never present a table omission as corpus absence,
an inferred text label as ground truth, or a corpus-derived prior as visual proof.

#### 15.1.3 Multimodal occurrence classification

Classify a **source occurrence or cooperating passage**, not the character in
isolation. Inspect the complete native image, its selected region, and exact TXT
rows together. A source crop alone may omit the context that distinguishes a
caption, a surface hatch, a fold or an interrupted contour. New font-comparison
rasters must be labelled separately from original screenshots.

Record source identity/hash and partition; exact row/codepoint spans and native
pen positions; drawing/lettering/spacing/uncertain use; contributing construction
roles; path-led/region-led/coupled organization; protected paper; the contextual
reading and its uncertainty. Multiple roles may belong to one intact glyph or
passage. Lettering needs a readable linguistic context, not membership in kana,
kanji or Latin ranges. Spacing inside a construction is not automatically a
protected opening: bind that interpretation to the actual surrounding form.

The morphology viewer's `--mode reviewed` surface implements this review route.
`--glyph i` compares its caption, façade-hatching and drapery occurrences;
`--glyph し`, `川`, `寸` or `ハ` finds selected native drawing witnesses.
The labels and source bindings live under that repository's
`assets/glyphs/roles/occurrence_reviews.v1.json`. Its query/checker preserves
unreviewed addresses explicitly; a positive review never grants all occurrences
of that character the same role. Confidence labels are qualitative judgments,
not measured classifier accuracy or operator approval.

Report reviewed passages, selected source addresses and remaining coverage,
including a clear distinction from the complete corpus. Do not turn a reviewed
sample into an exhaustive classifier, artist preference, glyph allowlist or
validated motion/LOD family. References can inform a later method; tests of source
hashes and address integrity do not independently validate its visual readings.

**Repeated upright failure — 2026-11-05.** `i`, `l` and `|` are not default
contour answers because they are common or narrow. A façade's many `i` marks
are one bounded hatching passage, not many votes for generic outline strokes;
caption `i` is not drawing evidence. Madonna's `il` fold stems, a tree's `|ｿ`
attachment, and a round's short upright flanks serve different relationships.
Compare complete turns and protected paper, including the slants/caps/returns
that the uprights do not supply. Do not fix dominance by banning all verticals,
substituting another vertical codepoint, or imposing a glyph-count quota.

The morphology viewer displays this transfer warning beside reviewed passages.
Its `occurrence_review.py --evidence --role ROLE --organization ORGANIZATION`
exports complete selected drawing passages, source bindings, positions and
paper; it rejects `--glyph` filtering and emits no frequency scores/weights.
Glyph queries are discovery-only, not selection permission. The packaged
`review-sources/upright-context-comparison.png` pairs six native crops with
exact TXT selectors. This protects that export boundary, not the live MAIN
selector; renderer admission and visual recurrence checks are separate work.

**Visible annotation review:** morphology's `assets/glyphs/roles/occurrence-review.html`
is linked from Shallot's front door and Studio/MAIN review. It separates unmodified
reference pixels from selectable ink-component circles, explicitly authored
continuation/separation links, shared-glyph span readings and protected paper.
The Ino interview and practitioner/Stone Story tutorials are linked at the
relevant source sections; the historical tree/cloud GIFs retain their original
qualifications and arbitrary-placement limitations. Registered source PNGs keep
their own row pitch (including 18 px); newly rendered comparisons remain labelled.
Measured components are not semantic strokes. The wider historical bank remains
indexed, not silently newly reviewed; a complete reading of one drawing does not
classify another occurrence or establish motion/runtime acceptance.

### 15.2 What carries over unchanged

About 75 % (74.6 %) of the page's non-space glyphs are already in the section 4.1 alphabet
`[SJIS-AUDIT §1.1]`. Each principle below applies as written. Only its mechanism is translated.

| principle (section) | how it appears in proportional art | evidence |
|---|---|---|
| Empty an uncertain cell; break seams with negative space (2.4, 2.8, depth checklist) | Puff and ring interiors stay empty, and each lobe is only its contour. | `res132` `res153` `[AAHUB-BK]` |
| A deleted glyph at a seam reads as a contact shadow (depth checklist) | Space left between an overlapping lobe and its neighbour separates them. | `res153` `[AAHUB-BK]` |
| Anti-aliasing is inserting emptiness, not blending (4.6) | Unchanged. The empty unit is now a half space (5 px) or a full space (11 px) instead of a cell. | `[SJIS-AUDIT §2.1]` |
| Test a joint glyph's vertical position: `.` low, `'` high, `:` middle (4.6.5) | Unchanged. Every glyph still sits inside one line box, so its height within the box decides where the stroke joins. | Saitamaar 16 px line box |
| Cell anisotropy is the defining constraint (5) | Stronger, not removed. Horizontal placement becomes near-pixel (15.3), while vertical placement stays one line pitch (17 px at 16 px). Detail inside a glyph is still richer vertically. | `[SJIS-AUDIT §1.4]` |
| `_` and `‾` are occlusion complements (4.2) | The full-width pair `＿` / `￣` does the same job. | idiom counts, 15.5 |
| Mirror by reversing the row and swapping each glyph for its mirror (4.7.7) | Unchanged, using the swap table in 15.5. Swapped glyphs can differ in width, so re-balance the spaces after the swap. | `[SJIS-AUDIT §4 P2.7]` |
| A band is two alternating glyphs; lighten it by erasing members; rim dots carry curvature (8) | `:.:.` and `;:;:` bands, thinned `..·..` rims, and `.:.` edges on smoke masses. | `res13` `res168` `[AAHUB-BK]` |
| Declare a material language and reuse it (4.5) | The whole page binds `⌒ヽ` lobes to smoke contour, `::::` to smoke body, `从` / `彡` to debris, and `iiii` to a lit wall. | `res9` `res168` `[AAHUB-BK]` |
| Learn combinations as 2D permutations, and memorise the recurring ones (4.4) | Unchanged. The recurring set is the idiom table in 15.5. | `[SJIS-AUDIT §1.3]` |
| The target is a readable abstraction, not a likeness (depth checklist) | Unchanged. | — |

### 15.3 Metric model: what replaces the cell

1. Placement is measured in font units. The canonical font has 1280 units per em. At 16 px,
   one lattice step of 80 units is 1 px.
2. Advances at 16 px in Saitamaar (MS PGothic metrics):

   | px | glyphs |
   |---|---|
   | 3 | `. , : ; ' i l` |
   | 4 | `\| ! j ｌ` |
   | 5 | half space U+0020, `_ ‾ ( )` |
   | 7 | `` ` `` |
   | 8 | `´ / \ - ﾉ （ ）` |
   | 10 | `ｰ` |
   | 11 | full space U+3000, `ノ` |
   | 12 | `ヽ ゝ` |
   | 15 | `ー` |
   | 16 | `＿ ￣ ／ ＼ ― ⌒ ｜ 从 彡` |

3. The line pitch is 17 px at 16 px size, on AAHub's render.
4. Preview and judge the piece only in the target metrics. A monospace preview shows a
   different picture, so do not use it to judge alignment.

### 15.4 Whitespace law

1. Never write two adjacent half spaces (U+0020), and never start a line with one. The board
   collapses such runs. The page has zero violations in 3,214 lines `[SJIS-AUDIT §1.4]`. The
   corpus has 147 adjacent pairs and 78 line-leading half spaces in 457,065 lines (0.03 % and
   0.02 %) `[SJIS-CORPUS]`. Treat these as authoring slips, not as a licence.
   A renderer or validator may reject both forms outright as an authoring choice.
2. Build offsets from full spaces with single interleaved half spaces, for example `　 　 　`.
   The most common interior spellings in the corpus are full + half (15.5 %), two full
   (12.1 %), two full + half (7.2 %), three full (6.5 %) and half + full + half (4.5 %)
   `[SJIS-CORPUS]`.
3. Spaces alone reach 5, 11, 16, 21, 22, 27 px and so on (11a + 5b, with b ≤ a + 1). They cannot
   reach 1-4, 6-10 or 12-15 px. Reach the remaining offsets by choosing the stroke glyph's own
   width (15.3), for example `.` at 3 px, `|` at 4 px or `/` at 8 px, not by adding spaces.
4. Placing a stroke is a joint choice of glyph and space mix. Choose both so the stroke meets
   the stroke on the row above, as section 4.4 does with cell positions.

### 15.5 Stroke idioms: this medium's combination library

These idioms play the role of section 4.4 for this medium. The page counts are from
`[AAHUB-BK]`. The corpus counts are occurrences / slugs of 114 from `[SJIS-CORPUS]`.

| idiom | reads as | page count / posts | corpus count / slugs |
|---|---|---|---|
| `⌒ヽ`, `(⌒`, `⌒)`, `（⌒`, `⌒）` | a puff lobe: a convex contour arc | 128/39, 87/28, 47/21, 14/9, 27/18 | `⌒ヽ` 6,788/112, `(⌒` 1,744/100, `⌒)` 1,992/104 |
| `ヽ_`, `_ノ`, `ゝ__ノ` | the base or turn of a lobe | `ヽ_` 24/18 | 3,769/111, 6,474/113, 39/10 |
| `／￣`, `￣＼`, `＿／`, `＼＿` | shoulders of arches and bowls | 25/14, 29/15, 26/16, 37/20 | 7,222/112, 6,384/113, 4,434/113, 7,165/112 |
| `／￣＼`, `＼＿／` | a complete arch or bowl | 3/3, 4/4 | 676/95, 540/87 |
| `-―-`, `‐--‐` | a flat arc | `[SJIS-AUDIT §1.3]` | — |
| `､_`, `_,`, `'´` | a sub-cell step: the shallow stair of 4.4 at pixel pitch | `[SJIS-AUDIT §1.3]` | 9,068/113, 34,116/113, 16,445/113 |
| `｀ヽ` | a lobe or shoulder entering from above | — | 14,348/113 |
| `从`, `彡` | debris and wisps, as a material | `[SJIS-AUDIT §1.3]` | 5,619/108, 14,752/112 |
| `,,` | base flicker | `[SJIS-AUDIT §1.3]` | 57,030/113 |

`ゝ__ノ` is rare outside smoke pages. Prefer `ヽ_` or `_ノ` for a lobe base.

Vertical combinations follow the same rule as section 4.4 in two dimensions. The most frequent
distinct-glyph stacks, with centres within 3 px on adjacent lines, are `l` over `|`, `i` over
`|`, `｜` over `|` and `￣` over `＿`. The last is the 4.2 occlusion complement, found 5,949 times
at a 0 px offset `[SJIS-CORPUS]`.

Mirror swap table: `ヽ`↔`ノ`/`ﾉ`, `(`↔`)`, `（`↔`）`, `／`↔`＼`, `/`↔`\`, `｀`↔`´`.
Re-check widths after every swap.

### 15.6 Letters as shapes

Section 4.3 still holds: a glyph that reads as a letter becomes a gaze anchor. Narrow Latin
glyphs drawn at 3-4 px don't read as letters inside strokes and hatching. On this page `i`
occurs 4,497 times and `l` 2,513 times, mostly as vertical strokes and hatching, for example the
lit wall in `res9`. The same holds for three glyphs outside the Latin range: `ﾆ` (140,161), `二`
(103,110) and `ニ` are among the most frequent glyphs in the corpus and are used as horizontal
hatching, mostly in runs (`ﾆﾆﾆ`, `二二二`, `-=ﾆ`) `[SJIS-CORPUS]`. Judge each such glyph by how it
reads in context. Apply the whitelist falsifier only to glyphs that read as letters.
These observations do not create a proportional-font allowlist or denylist; judge the complete
glyph and its neighbors in the target metrics.

### 15.7 Contour-led smoke/lobes; bounded material tone

The contour-first/empty-interior recipe below describes the smoke and explosion
examples in `[AAHUB-BK]`. Do not generalize it into a ban on interior structure.
For trees, figures, props and architecture, select structure under 2.1 first;
use these idioms only where they fit the selected role. A trunk, gesture, opening
or pedestal junction may matter more than part of the exterior contour
`[STRUCTURAL-20261003]`.

The contour-first sequence applies only to outline-dominant hollow-lobe designs,
not every smoke design. Bounded, declared-material tone remains available independently;
the pure-tone case below has a density boundary rather than a prior drawn outline.

1. For a contour-led smoke/lobed design, draw the contour first with fitting idioms
   from 15.5 and leave intentionally empty lobe interiors empty. A complete smoke
   piece can be its contour alone (`res153`); not every subject can.
2. State a tone group's depictive function, owner and organization under section 8; use
   section 4.5 when it also has a material-specific grammar. Dots, colons or hatching may
   describe a surface turn, fold or valley-like passage, rim, light/volume transition or
   material field. These are visual readings, not proof of a mathematical curvature valley,
   highlight or other detector predicate. In a contour-led smoke design, establish its
   construction before adding tone; in a pure-tone design, the field itself may establish form.
   Tone can contribute structure and is not generic filler by default.
3. When a group is intended to define a bounded form or material, make its boundary or
   transition legible in context. A contour, density shift, taper, adjacent construction,
   texture edge or interruption may carry it; no separate outline or closed band is mandatory.
   Open-ended bands and sparse interior marks are also valid when their context supports the
   intended read. There is no universal run-length, sparsity or closure threshold.
4. In the 180 smoke-page posts, median ink is 2.4 % of the bounding box. This is a description
   of `[AAHUB-BK]`, not an ink target or style test. Of those posts, 30 are
   outline-dominant, with outline share ≥ 0.6 `[SJIS-AUDIT §1.2]`.
   These are measurements of that page, not density limits for other subjects.

#### 15.7.4 Reproducible material-density measurements

Material density is a measured property of a named rendered window, not a
visual impression and not a corpus-wide number copied from another medium. For
each measurement record: archive slug, exact `resNN.txt`/manifest path, TRAIN
or held-out partition, font file and SHA-256, font size, line pitch, mode and
glyph-admission result, and the pixel bounds `(x0, y0, x1, y1)` of every
material-only window. A window must exclude labels, borders, other materials,
and transparent `#` cells; if an opaque overlay is involved, measure the
overlay in isolation or record the compositing rule and its source layer.

Use the same declared raster and threshold for every window. Report all of the
following per window and for the aggregate, with sample counts: (1) ink area
and ink share of the recorded window area; (2) horizontal runs per 10,000
px², where a run ends at a space or tone dot under the declared material
classifier; (3) run-length median and p90; (4) nearest-ink and in-row gap
median/p90; (5) blank share, including the distinction between transparent
foreground and intentionally empty opaque-overlay cells; and (6) per-glyph
stroke-angle bins from that glyph's raster ink covariance/moments, with the
bin edges, screen-axis convention and occurrence weighting recorded. Do not
substitute whole-window PCA orientation for per-glyph stroke angles; mark
orientation undefined for a glyph whose declared isotropy test fails.
Report whether full-width spaces/punctuation split the window or remain part of
the advance lattice. The command or script that produced the table must be
re-runnable from the recorded paths and bounds; a hand-selected crop without
coordinates is not evidence.

Do not report a density, gap, stroke, angle, or blank statistic when the local
archive, rasterizer, material mask, or exact bounds are unavailable. Mark it
`unavailable` and preserve the missing prerequisite. Existing `[SJIS-AUDIT]`
and `[SJIS-CORPUS]` frequencies are source measurements, but they do not
substitute for these material-only windows and must not be extended with
fabricated values.

### 15.8 Falsifiers (proportional)

| observation | verdict | rule |
|---|---|---|
| Two adjacent half spaces, or a line-leading half space, appear. | violation | 15.4 |
| The piece was previewed or judged in a monospace font. | violation | 15.3 |
| Strokes meant to be continuous miss each other by more than 3 px between rows. | violation | 15.4.4 |
| A tone group intended to bound or separate a form loses that read because its transition is indistinguishable in context, yet is claimed to preserve the boundary. | unsupported boundary claim | 8, 15.7.3 |
| An interior was filled where the design called for an empty lobe. | violation | 15.7.1, 2.4 |
| The same material uses incompatible selection grammars without a depictive reason. | violation; local fitting variants remain valid | 4.5 |
| A mirrored row was not re-balanced after glyphs of different width were swapped. | violation | 15.5, 4.7.7 |
| A narrow Latin stroke glyph was rejected by the whitelist although it reads as a stroke. | invalid judgement | 15.6 |

### 15.9 Evaluation and neighbouring work

1. Evaluate proportional art as a raster rendered in its own font and metrics. Never score it by
   exact-cell text match against a fixed grid. Re-laying the page onto an 8/16 px grid keeps
   12.5 % of its vertically aligned stroke pairs `[SJIS-AUDIT §3]`.
2. Proportional art is a valid style reference for fixed-grid structure-first work (for example,
   Xu or unicasso). As an evaluation set it is valid only under two conditions:
   - raster scoring in its own font;
   - the outline-dominant posts only.

   Any renderer contract stays with the consuming repository's canonical owner; this generic
   authoring method does not select a project tracker or issue ID.
3. Some spellings render to identical pixels, for example `　|　` and ` ｜ `. Text transcription
   cannot tell them apart, so score them at pixel level.

### 15.10 Known gaps (proportional)

The readings in the 15.5 table come from one page, on one subject. `[SJIS-CORPUS]`
adds frequencies across subjects but no readings; `[AA004-STYLE]` adds exemplar-based,
inferred readings for additional idioms, not artist intent or universal meanings. These
sources do not establish:
- a complete, artist-validated grammar of what the idioms depict in character, face
  and hand AA; frequencies are measured, and some exemplar readings are inferred;
- per-post author intent;
- whether 2ch boards other than AAHub collapse spaces the same way;
- how the Stone Story animation process (sections 9-10) behaves under an advance lattice;
- a same-subject multi-size series validating the retention order in 2.2; that order is
  operator-adopted authoring guidance, not an inferred corpus result.

Do not invent these. Measure a new page with `aa_slug_stats.py` from `[SJIS-AUDIT]`, or a new
corpus snapshot with `sjis_corpus_combos.py` from `[SJIS-CORPUS]`, before extending this section.
The rendered combinations can be browsed with `./run-families.sh --mode sjis` in that repository.
