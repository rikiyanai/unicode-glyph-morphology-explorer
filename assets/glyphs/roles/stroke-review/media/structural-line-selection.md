# Structural line selection

Read before choosing glyphs for line art, reducing a subject for another scale,
or reviewing whether its structure reads. Sections 2.1–2.2 of SKILL.md own the
compact rules; this reference supplies examples and the comparison procedure.

Contents: authority; vocabulary; observed depiction and mathematical predicates;
annotation evidence; relationship map; subject examples; split-stroke ownership;
attachment distinctions; image/text-linked construction patterns; worked passages;
comparison loop;
vegetation/landscape; ground forms; scale families; recovered AA-tool boundaries;
review receipt.

## Authority and limits

`STRUCTURAL-20261003` names the operator's adopted audit amendment of 2026-10-03.
It answers **which lines should exist**, before the existing glyph technique
answers **how to express them**. The examples below are illustrative authoring
decisions, not transcriptions or measured findings from newly inspected AAHub pages.
Do not cite them as proof of an artist's intent, a runtime algorithm, a universal
ink percentage or a measured level-of-detail series.

`OBSERVATIONAL-20261009` adds the operator's note-informed construction and
articulation rules below. The evidence map distinguishes actual annotations from
the procedures synthesized from them. It does not claim new raster measurements.

Apply this to a requested line-art representation. Do not replace an explicitly
requested filled, block, screen-tone or stereogram style with sparse outlines.
The project's required subjects, materials, text-layout constraints, projection,
occlusion and animation behavior stay in force. This guide does not authorize
dropping required features or changing renderer ownership to make an image simpler.

## Vocabulary

- **Identity-bearing lines:** strokes needed for the subject's intended read in
  the chosen shot; internal as well as external.
- **Structural line representation:** the selected arrangement of those strokes
  and supporting cues, including purposeful gaps and visible contacts.
- **Semantic line economy:** selecting strokes by their perceptual contribution,
  not by how easy geometry makes them to extract or by a target glyph count.
- **Gesture:** dominant directional action or flow; not necessarily a drawn axis.
- **Construction:** how volumes attach, support, contact and overlap.
- **Contour / cross-contour:** a visible boundary / a line describing surface turn.
- **Negative shape:** a designed empty shape between or within depicted forms.
- **Line quality:** weight, taper, curvature, continuity and edge character as
  realized by glyph ink and gaps. A lost-and-found edge is deliberately omitted
  and resumed, not a randomly missing segment.
- **Hierarchy / rhythm:** relative importance / organized recurrence and variation
  of marks, shapes, directions and gaps. Neither is equivalent to ink density.
- **Gestalt grouping:** the viewer groups and completes marks—closure across a
  deliberate gap, continuation along a gesture, figure/ground through protected
  negative shapes. Only an omission that context supplies counts (an *implied
  line*); a random gap is not closure.

**How these connect (selection priority).** Gesture and identity-bearing lines are
what marks serve; hierarchy ranks each mark or group by how much of that read it
carries; semantic line economy keeps the most read per mark; gestalt grouping lets
the viewer supply what was omitted. Rank by that contribution, not by detector
strength or local edge salience: geometry supplies candidates, the hierarchy decides
admission. Review synonyms: *visual hierarchy* = hierarchical role (SKILL.md 2.1),
*glyph economy* = semantic line economy, *semantic identity* = identity structure /
persistent feature identity. Spelling every strong edge without this ranking is the
SKILL.md 11 failure "selection stage missing"; the FL-4512 corpus records the same gap
(Cole et al. 2009: artists drew locally weak features and omitted locally stronger ones).
Operator-requested terminology link, 2026-10-26; not a new source measurement.

Use **depictive structure** for the intended visual relationships, **feature path**
for a selected line, and **persistent feature identity** for its temporal owner.
Reserve **topology** for connectivity, components, holes, incidence and split/merge
events—not as a synonym for composition or artistic quality. Visibility-indicating
lines and form-indicating lines can both be essential; “not a silhouette” does not
mean dispensable decoration.

Do not use “semantic skeleton” as an instruction to run skeletonization.
Detected edges, contours, mesh creases and geometric axes may inform candidates;
none of those sets is automatically the finished drawing. A structural axis is
a visual relationship to preserve, not necessarily a literal centerline to draw.

## Observed depiction and mathematical predicates

Use visual terms for what the artwork shows, and reserve a technical feature name for
the mathematical predicate it requires. A still may show a ridge-like fold, crease,
contact, light passage or boundary without establishing the corresponding differential-
geometry or visibility computation. Keep three claims separate: **observed depiction**
(what the marks and surrounding forms read as), **detector predicate** (the exact
geometry/view conditions a named detector tests), and **implementation limitation**
(what a specific inspected code path computes or omits). A limitation in one branch is
not an impossibility theorem for its representation class.

- A tree-root or hand-palm contact depicts attachment/contact; it does not by itself
  prove a transverse surface-intersection curve. A tree/sky boundary is chiefly an
  occupancy or occlusion edge, not automatically a material boundary on one surface.
- A light shaft or pale passage can depict lighting, volume and negative space without
  proving principal-highlight extraction. Likewise, a dotted/colon band may describe a
  turn, fold, rim, light transition or valley-like form; it is not automatically a
  principal-curvature valley, apparent ridge or suggestive contour.
- Technical meanings such as **suggestive contour** or **apparent ridge** require their
  defined curvature, view, derivative and/or visibility conditions. A suggestive-looking
  tick or sharp fold in a still is not evidence that those predicates were computed.
- Report algorithm gaps at the inspected version/owner: “this detector does not compute
  X” is narrower than “SDF cannot compute X.” A historical 20-glyph typist's vocabulary
  or merge behavior describes that branch, not a mathematical limit on SDF, proportional
  glyph art or other implementations.

These limits matter when interpreting the local examples below: preserve what their
construction visibly depicts, but label an unverified physical or differential-geometric
reading as an analogy or inference.

## Attachment is not construction

Choose attachment by the depicted relationship, not by a two-way split of
"fresh every frame" versus "ray-cast once." The following is operator-adopted
authoring guidance; it neither selects an extraction algorithm nor asserts that a
consumer implements one. All categories still need selection, visibility and
[temporal correspondence](temporal-stroke-coherence.md#persistent-feature-variable-articulation).

| Feature or group | Attachment / update distinction | What it does not establish |
|---|---|---|
| Occluding contours; suggestive contours; apparent ridges | Follow the corresponding view-dependent feature as view or shape changes; its surface location may migrate. | Re-extraction alone is not coherence. An ordinary geometric ridge is not an apparent ridge. |
| Geometric ridges/valleys, actual creases, material seams and open surface boundaries such as a hem | Follow the relevant surface/part and its deformation; update visibility and any geometry-dependent definition. | Surface-bound does not mean fixed in world space, permanently visible or artistically necessary. A physical hem is not an occluding-contour generator. |
| Contact and overlap | Preserve the relationship between participating forms and their current depth order. | Attachment to one object alone does not establish contact with another or a physical intersection. |
| Hatching, stipple, tone bands and texture groups | Bind their region, direction, thinning, protected paper and permitted response to view/scale/light. | Brightness or material identity alone does not choose the drawing. These groups can construct form or boundaries, not merely decorate lines. |
| Terminators and cast-shadow boundaries | Depend on illumination and surface geometry; cast shadows also depend on caster/receiver relationships. | They are not fixed material seams or automatically the technical highlight-line families. |
| Suggestive/principal highlights | Use the declared view-defined geometric family; identify light-direction variants separately. | A bright strip, pale paper passage or light shaft is not proof of that predicate. |
| Cross-contours, demarcating cues, facial features and hair | State the actual chosen curve/group and its form, part, region or view relationship. If using a named mathematical detector, state its predicate separately. | A subject label or a short interior tick does not identify its mathematical family or mandate fixed attachment. |

The distinctions between [apparent ridges](https://people.csail.mit.edu/tjudd/apparentridges.html)
and ordinary ridges, and between [geometric highlight
families](https://gfx.cs.princeton.edu/pubs/DeCarlo_2007_HLF/highlights_npar07.pdf)
and lighting boundaries, come from those research definitions. The table's
authoring obligations are a synthesis, not claims of AAHub artist intent.

Ray-casting may establish a surface attachment. It does not select a useful fold,
invent unseen anatomy, choose neighboring glyphs, or preserve an opening by itself.
Conversely, valid object-attached marks are not inherently bad. Compare construction
and native glyph articulation together rather than approving geometry in isolation.

## Annotation evidence and transfer boundaries

For Shallot, the operator-declared portable evidence owner is
[`evidence/ascii-authoring/`](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/README.md)
in that repository. Its `coverage.json`, exact verdict records, encoded source pages
and reference font remove the archive-checkout dependency for inspecting these labels.
Use repository-relative paths from that owner in a Shallot handoff; the archive paths
below document origin, not an additional required checkout. The initial coverage rows
are reference-page scopes, not completed runtime-subject admissions.

Source: [swipe decisions and labelled regions](/Users/r/Projects/ascii-art-archive/collections/aahub-analyses/aahub-swipe-audit-20261008/decisions.md),
backed by sibling `verdicts.jsonl`. Here **T** = page
`9636c2401facd04b90778f4bfea720c3` (terrain/trees/grass), **V** =
`af2d0567b491b61bd90183e58b2bb1bf` (vegetables/rice). `#N` is the audit's
`index`, not an assumed `resN`; `rN` is the one-based rectangle in that record.
Retain the record's text hash and crop coordinates when transferring a passage.
Annotation rasters used Saitamaar 16 px, **18 px rows**, 8 px padding; do not silently
substitute a project's 17 px row pitch when locating a crop.
The historical three-page pin had no written annotations on other-plants page
`7a9ec10846347e9f3860befc2d7b0ffc`; the current Shallot package does:12 written
records there, plus41 sea/island and2 explosion records beyond the historical
T/V index. The [current supplement](annotation-transfer-index.md#current-packaged-record-supplement-2026-10-23)
accounts for all162 written records /223 texts at its recorded verdict hash.
These are source-note locators, not claims of exhaustive visual review. Bare
decisions still cannot supply an unrecorded operator explanation. Project coverage belongs
in the [runtime contract's subject ledger](runtime-realization-contract.md#subject-coverage-and-evidence-package).
The [annotation transfer index](annotation-transfer-index.md) addresses every written
record in this pinned audit, including terse, repeated and qualified decisions.
It is a source-reading index, not a claim that every record supplies a distinct rule
or that any runtime subject is implemented or accepted.

| Repeated note meaning | Specific anchors | Operational consequence |
|---|---|---|
| Glyph ink closely hugs bulges and gradual curves | T #56 r2, #63 r2–3, #64 r1, #84 r1, #142 note | Fit the local turn and neighbouring ink, not a subject-to-character lookup. |
| Few exact lines explain volume and attachment | T #7 r2, #14 r4–6, #65 r2, #81 r2–3 | Preserve branch entry, concavity/convexity and cylinder cues, not only the outside boundary. |
| Roots ground the tree; underside views matter | T #15 r2, #16 r1 (negative), #17 r4, #33 r2, #36 r1, #49 r1 | Construct support and view-dependent overlap; do not stamp generic roots or a frontal crown. |
| Kana are useful geometric strokes, not decoration | T #48 r1–2, #50 r2, #52 r3, #116 r4 | Compare kana ink/joins with other admitted candidates; no unconditional kana requirement or admission bypass. |
| Structure can be excellent while its dots are wrong | T #12 note, #61 r1, #64 r1, #139–140 r1; V #48 note | Split retain/reject decisions within a passage. No whole-image approval inheritance. |
| Dots work through purpose and surrounding contrast | T #8 r1, #23 r1, #67 r1, #126 r2, #148 note; V #36 note | Test distribution and removal in the whole composition, not a blanket dot ban. |
| Falling leaves/fruit and tiny creatures are readable accents | T #5 note, #7 r3, #15 r1, #17 r2, #110 r2–3 | Preserve isolation, scale and placement; animation requires a separate trajectory plan. |
| Grass is patches, intervals and depth rhythm | T #3 note, #7 r1, #23 r2, #36 r2, #76 r2, #77 r2, #81 r1 | Compose envelopes/gaps and near-to-far changes before stems. |
| Close grass approval excludes neighbouring tonal fill | T #92 note and rectangles; V #28–29 notes | Transfer the specified grass construction, not the entire tonal treatment. |
| Multi-scale depiction changes the vocabulary | T #14 r1–2, #23 r2, #94 r1; V #17, #21, #42 notes | Author related LOD constructions; notes are exemplars, not measured transition evidence. |
| Looking up / receding perspective changes depiction | T #53 r1, #68 r1, #81 r1, #90 note, #165 note | Reassess foreshortening, underside, junctions and field compression in the intended shot. |
| Landscape lines and empty masses organize the scene | T #73 note, #97 r1, #103 r1, #116 r3–5, #135 note | Keep horizon/mountain/cloud/field relationships and object interruptions readable together. |
| Sky speckles form a directed sunset gradient, unlike rejected cloud dots | T #73 note | In this composition, density lessens toward the lower sky; preserve the sky/cloud boundary and contrast, not uniform noise or cloud-interior fill. |
| Approval can belong to another project | T #33 r1, #40 r5, #41 r1, #47 r2, #116 r2 | Preserve “Lateletter / not Shallot” qualifications; do not transfer them as Shallot requirements. |
| Dense lines can fail just as dots do | T #9–10 notes, #27 r1, #44 r2, #176 note | Remove or re-author undirected interior hatching; a legal stroke alphabet does not make tonal fill structural. |
| Too much structure can compete with bushiness | T #17 r3; #9 note, #27 r1, #75 r1, #77 r1 | Preserve the approved jagged envelope or inner curve without importing the rejected density or excessive branch network. |
| Night speckles and star contrast have their own read | T #14 r7, #25 r1, #36 r1 | Preserve separated accents and contextual contrast; do not substitute the sunset gradient or infer twinkling. |
| Terrain edges and open spaces can carry depth without dense fill | T #149, #154, #174, #176 notes; #179–181 paired regions; #188 r1/r6 | Compare rim/face/opening relationships separately from rejected repeated interior fields; the paired-region interpretation below is inference, not a longer operator quotation. |

For every reference actually used, record **region → retain → reject → intended
transfer**. A crop can contain both good contour and bad dots. Read its top-level
note as well as rectangle labels: T #92 qualifies its unlabelled rectangles.
An unlabelled rectangle or terse “good” with no clarifying context does not justify
inventing a specific doctrine; inspect the source region and label interpretation
as inference. A bare yes/no is not a detailed explanation. Untouched subject pages
do not supply operator-authored rules, even if related subjects appear on T or V.

Keep **scope and readiness** separate from approval: T #53 r1 and #164 praise
perspective/scenery while qualifying density or feasibility; record them as aspirational
references with an explicitly proposed attainable transfer, not silently lowered targets.
T #63 r1 requests attention to an existing resemblance: locate and preserve the actual
matching treatment if found; the note alone does not prove today's implementation is good.
T #50 r1 points to a prior Y9-2 target; resolve that target rather than inventing a new
approval. T #44 r3 names a wheel use, and #61 r1 includes a Halloween use: neither is
blanket approval for a tree or the entire current scene. Other-project exclusions remain.

T #67 r1 names a **grass-growing effect**, but its source is a still: preserve the
emergence/growth read and blank-surround contrast. Animation is a possible transfer,
not supplied timing or proof that growth was requested as a runtime behavior.
T #115 r1 identifies an **explosion** region. It can inform that static shape; it cannot
approve an explosion lifecycle, the untouched explosion page, or existing effect code.

Tutorial precedents are distinct: P1 09:25–09:53 (ink altitude and joint shape),
25:59–30:55 (material-dependent permutations and curve experiments), 34:31–35:45
and 42:00–42:54 (emptiness constructs curves), 36:56–40:16 (connection versus
overlap), 48:21–48:45 (rim dots describe one turning material); P2 18:31–23:45
(orientation, pattern preservation and contact). Local timestamped transcripts:
[P1](/Users/r/Projects/asciicker-Y9-2/articles/2026-09-07-stone-story-video-transcripts-media/o5v-NS9o4yc/o5v-NS9o4yc-transcript-timestamped.txt),
[P2](/Users/r/Projects/asciicker-Y9-2/articles/2026-09-07-stone-story-video-transcripts-media/h6a2BKPHPqA/h6a2BKPHPqA-transcript-timestamped.txt).
They support the foundation, not attribution of the operator's landscape doctrine
to Standard Combo. Studio-drawing terminology is a method vocabulary, not a Proko citation.

## Relationship map before glyphs

Use one compact record per important feature or coherent group, not paperwork per dot:

`read/gesture | role | anchors/joins | overlap/contact | turn | protected voids |
material/edge character | target view/scale | reference retain/reject`

Describe a relationship, not merely a noun: “root flares into ground,” “branch enters
underside of crown,” “rim dots turn the stone,” or “grass intervals compress toward
field edge.” Record what must connect, what must remain separate, and which visible
cue proves it. A valid vocabulary and correct bounding box do not establish that read.

Realize the map with candidate sequences under SKILL.md 4.4. Compare ink endpoints,
tangent, turn, gaps and weight across the run **and adjacent rows**. Glyph advance
is not ink width. Boundary-port or raster-error scores may diagnose mismatches;
they cannot decide which lines deserve depiction or replace the whole-shot comparison.

## Subject examples

These are starting questions, not mandatory templates. Select only relationships
that are relevant and visible at the intended size, angle and pose.

| Subject | Candidate identity-bearing structure | Failure to challenge |
|---|---|---|
| Tree | Crown envelope or gesture, trunk, principal branch junctions | A crown outline without a supporting trunk; many twigs but no branching read |
| Statue | Pose/gesture, figure silhouette, meaningful folds, pedestal junction | A closed boundary with no pose or an apparently floating figure |
| Streetlight | Pole, arm, lamp head and their connection | Isolated head and pole with the arm erased |
| Bench | Seat direction, supporting legs, back | Surface hatching survives while support disappears |
| Fence | Rails and enough posts to establish the rhythm | Arbitrary posts sampled out until rails appear detached |
| Sign | Sign shape and supporting post or mounting | Correct lettering silhouette but missing support |
| Building | Mass boundary, roofline, major openings or identifying signage | Every brick edge competes with the entrance and roof |
| Stairs | Outer boundaries and a readable step rhythm | Fine texture remains but the ascent or treads vanish |
| Road | Visible boundaries/curbs and identifying markings | Uniform texture replaces road direction or a junction |
| Person | Gesture, head/body/limb relationships, needed contacts | Intact silhouette with a lost hand contact or merged limbs |

An opening can be represented by negative space. A crown or smoke boundary can
be carried by the edge of a density field, without a closed contour stroke.
Do not duplicate such a boundary merely to satisfy an outline-first recipe.

Tone and texture can also support a boundary without a separately drawn outline.
Dot/colon bands may articulate a surface turn, fold, rim or lighting transition; not
every such strip is a mathematical valley. Sparse, open-ended interior marks can be
useful, but neither a 2–4-glyph maximum nor a rule that bands must never close follows
from the examples. Conversely, a local closed band is not automatically the right
construction: compare its full context and intended role.

Joins are contextual, not properties of isolated codepoints. A glyph such as `人`,
`レ`, `从` or `Y` may contribute to a local join or shared construction when its whole
ink shape and neighboring rows support that reading. Sequences such as `|レi` across
receding pew rows or a shared `Y` in `Y＾Y＾Y` can help construct relationships; the
cap/lobe sequence `⌒ヽ` alone is not a junction. These are examples, not a global glyph
whitelist or a mandate to use any one glyph.

The pew and cap examples are raw-text-validated leads in the [bounded native-combination
catalog](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/source/native-combinations-20261016.json),
not operator approval. The mathematical-term corrections are documented in the
[bounded 2026-10-22 Shallot re-audit](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/README.md),
not as a new runtime acceptance result.

### Split-stroke ownership

Operator-adopted rule: **different parts of one intact glyph may belong perceptually
to different forms.** One part may articulate a curve while another contributes to
a form behind it. Do not impose a one-object-per-glyph ban or split the glyph's ink
into independently rendered pieces to satisfy that ban. Judge the whole native-font
passage, including adjacent rows, protected paper and foreground/background order.

Distinguish this from a physical junction: perceptual sharing does not mean the
forms are attached. Preserve a successful split-stroke construction; repair it only
when it creates an unintended connection, destroys the curve or rear form, or reverses
the intended depth. Compare an intact and a separated alternative before removal.
Do not reveal hidden background ink through a foreground occluder. The source pairs
below support contextual comparison; none is labelled as a specific split-stroke
witness without an identified glyph/region and a supported reading.
Concrete source-bound examples have been recovered below; do not repeat the
blanket claim that no AAHub split-stroke example is identified. The operator's
original October15 curved-edge/tree-behind comparison is preserved in the source
message, but that message does not name its tree glyph/row. Do not falsely call
either smoke example that particular tree occurrence. A binding must identify
paired PNG/TXT, row, glyph occurrence, assigned parts and surrounding separation
cues, rather than a generic `Y` or a character's shape alone.

#### Recovered source-bound split-stroke examples — 2026-11-03

These original AAHub occurrences were already recorded as `agent_reading` in
the morphology catalog. Root independently re-opened the original text, native
crops and grids. The assignments below describe visible construction, not
original-artist testimony, a new operator annotation or runtime acceptance.
Both are from [爆発・煙](https://aahub.org/mlt/a60392576bd5eefca3ed22d55606b85f).
The [canonical recovery record](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/loop.json)
and [crop/advance/ink manifest](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/manifest.json)
bind the original bytes, font, exact regions and native ink coordinates.

| Original occurrence | Paired evidence | What the intact glyph does in context |
|---|---|---|
| `aa[72]` / legacy `resK-72`, row3 scalar16, `ハ` U+30CF, pen146px | [TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S72.txt), [native crop](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S72-crop.png), [grid](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S72-grid.png), [full context](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S72-context.png) | Left stroke follows the SMALL round's right flank into `_,`; right stroke follows the LARGE round's shoulder from `.` toward lower `l`/`\|`. Two native10pixel components, paper between them, two independently traceable curves. This is multi-form ownership, not proof of measured separate physical depths. |
| `aa[153]` / legacy `resK-153`, row4 scalar7, `て` U+3066, pen87px | [TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S153.txt), [native crop](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S153-crop.png), [grid](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S153-grid.png), [full context](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/main-review/288-studio-joint-native-repair/cp-reference-regions/S153-context.png) | Bar continues the upper-left `／⌒` cap; the hook turns beneath it toward the neighboring `_` → `￣）` lobe. Distinct exits and the paper pocket support a front-cap/tucked-lobe overlap reading. ALL30pixels are one8-connected component: the bar/entry and hook/tail are separate contiguous SPANS, not separate disconnected glyph components. |

Metrics: Saitamaar16px/17px rows,pad8,threshold128; scalar columns are zero-based,
rows one-based. S72 crop bounds `[108,25,172,93)`, glyph cell
`[154,42,170,59)`; S153 crop `[46,59,145,110)`, glyph cell
`[95,59,109,76)`. Context images retain the whole original drawings. These are
new native source-text comparisons, not recovered artist screenshots. Blue grid
lines mark actual variable advances, green lines width-bearing whitespace.
The original TXT files are byte-equal to the resolved legacy archive sources.
Neither assignment permits cutting, separately painting or moving glyph pieces.

### Four important AA construction patterns

These are source-bound **observations and adopted comparison checks**, not new
corpus measurements or artist-intent claims. Each witness below links its native
PNG and original TXT directly; open both, rather than treating the source ID as
inspection. The tree and church links use retained Shallot evidence copies; the
Madonna pair uses its existing cache alias and the hand uses the legacy archive.
AAHub source indices and legacy identifiers are not interchangeable. Row numbers
are one-based TXT rows, with the full surrounding drawing retained for comparison.
These are local absolute links, not bundled assets or guarantees of portability.

| Pattern | Concrete witness | Authoring check / misreading to avoid |
|---|---|---|
| **Texture-supported boundary** | Tree T#7 `9636c240-7` ([PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.png), [TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.txt)), rows 1–5: `ヾ`, `;`, `ゞ`, quotes and gaps terminate against sky; no separately traced continuous crown outline. Rows 5–11 relate that envelope to branch/trunk/root marks. | Compare the texture's occupied envelope, gaps and support before adding an outline or stripping “texture.” This is an image/occupancy boundary, not automatically a material seam on one surface. |
| **Dots as form articulation** | Madonna S#424 `61c3c2f5-424` ([PNG](/Users/r/Projects/trueff-shallot/.cache/qual/aahub/61c3c2f5-424.png), [TXT](/Users/r/Projects/trueff-shallot/.cache/qual/aahub/61c3c2f5-424.txt)), rows 9–24: veil boundaries, `::`/`.` strips, `川`, `!ﾘ` and open paper. Tree T#7 ([PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.png), [TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.txt)), rows 6–10: `\|i;, \|`, `Il;: \|` beside a trunk edge. Church C#99 ([PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-99.png), [TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-99.txt)), rows 1–8: column punctuation bands including `\|;;::;:\|`; rows 46–50: opposing pew constructions. | Preserve the band's purpose, orientation, thinning, adjacent strokes and paper. A dotted passage may convey a fold/turn/rim; it is not proven to be a mathematical valley and need not be replaced with directional hatching or a single solid line. |
| **Sparse interior cues** | Hand `resK-154` ([PNG](/Users/r/Projects/ascii-art-archive/collections/aahub/te-ude-03/resK-154.png), [TXT](/Users/r/Projects/ascii-art-archive/collections/aahub/te-ude-03/resK-154.txt)), rows 3/6/7: `ー`, `ｰ-`, `-‐` within finger forms; rows 9–13 include webbing and thumb/palm relationships. | Check whether a short cue explains a joint/turn while surrounding paper keeps volumes separate. Do not rename every tick a suggestive contour, set a universal run length, or erase every longer/closed interior construction. |
| **Cooperating joins and caps** | Hand ([PNG](/Users/r/Projects/ascii-art-archive/collections/aahub/te-ude-03/resK-154.png), [TXT](/Users/r/Projects/ascii-art-archive/collections/aahub/te-ude-03/resK-154.txt)), rows 4/7 `/⌒ヽ`, rows 11–13 `l〉`, `人`, `ヽノ`; tree T#7 ([PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.png), [TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.txt)), row 11 `从 ゝ,,`; church C#99 ([PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-99.png), [TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-99.txt)), rows 46/48/50 `\|レi` opposite `iヽ!\|`. | Fit the complete local relationship, including neighboring rows and the void between forms. A cap is not a contact junction; a branch-shaped glyph does not prove two surfaces intersect. These glyphs can articulate relationships a one-line typist misses, but this is a limitation of that typist, not of SDF as a representation. |

Church C#126 `2f0353dc-126`
([PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-126.png),
[TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-126.txt)),
rows 16–28, also contrasts colon/dot tone thinning with a broad open diagonal
paper passage, read as light in this comparison rather than supplied as an
operator region label. Its construction is a lighting/negative-space analogy,
not evidence of DeCarlo principal highlights. Do not force every example into
one of the research curve families merely to complete a taxonomy table.

### Worked multi-row constructions

These exact TXT excerpts retain their original spacing. Markdown's code-block
font is **not** a native-font preview: open the paired PNG and inspect the complete
TXT in the specified source metrics. The interpretations below are comparison
guidance, not new operator labels, tested variants or motion acceptance. A
counterexample describes a deliberate test mutation, not an already-rendered result.

#### Hand: webbing and thumb/palm opening

[Native PNG](/Users/r/Projects/ascii-art-archive/collections/aahub/te-ude-03/resK-154.png)
and [original TXT](/Users/r/Projects/ascii-art-archive/collections/aahub/te-ude-03/resK-154.txt),
rows 10–13:

```text
　　　　　　 　 /⌒ヽl 　‐　＼　　|, 　　 .　. 　　 　　l　 　 〉-‐　　l
　　　　　 　　 l〉 　 ）ヽ、　 　ヽノ 　　　　　　　　 　ヽ、　|　　 　 |
　　 　　　　　/　　人　ヽ、　　　　　 　　　　 　　 　 　ヽノ 　 　　|
　 　 　 　 　 l 　　 　ヽ、＼, 　　　　　　　　　.　／　ノ/　　　　　 l
```

- **Contribution:** `/⌒ヽ`, `l〉`, `人`, `ヽノ` and diagonal continuations
  cooperate across rows; the cap alone is not the whole hand construction.
- **Protected paper:** preserve finger-web recesses and the thumb/palm opening
  in the full drawing; do not treat all inter-stroke space as available packing area.
- **Conditional variation:** refit cap/return/diagonal combinations as pose and view
  change while retaining the relevant finger, web and palm relationships. The source
  supplies one drawing, not approved front/oblique/side spellings.
- **Counterexample:** bridge an intended web opening with a continuous stroke, or
  remove the thumb return. Compare whether fingers merge or the thumb loses its read.
  A legal glyph sequence or lower fit error cannot excuse that failure.

#### Veil: strokes, dot strips and open paper

[Native PNG](/Users/r/Projects/trueff-shallot/.cache/qual/aahub/61c3c2f5-424.png)
and [original TXT](/Users/r/Projects/trueff-shallot/.cache/qual/aahub/61c3c2f5-424.txt),
rows 16–19; compare rows 9–24 for the wider veil context:

```text
　　　　　　 .／ .:　.::　　　:　,'.: ゝ、｀ｰ - イ / .:　|　 :::　 :.:.　　　 ヽ
　　　　　　/　.:　 .::　:. 　 :: l:i　::　ﾄ､: : : ... ｲ　::.　!　 :::.　::　　　 　 ﾍ
　　 　 　 /　.:　 .::　 .:　　:: l:l . :: ﾉ:. ヽ イ.:人　:..｜　::::　:　　　　　　',
　 　 　 ./　.:　 .::　　:: 　 ::: |:l　::（::::.　　.::　　ヽ :. l 　 ::: .:　 :　　 : .　 ｌ
```

- **Contribution:** colon/dot strips, longer strokes and neighboring paper jointly
  articulate the veil passage; no single punctuation string is a universal fold.
- **Protected paper:** retain the lighter intervals between bands and nearby strokes.
  Judge the full figure, not a cropped density swatch.
- **Conditional variation:** allow the bands to bend, thin or change spelling with the
  selected fold and view, preserving their organization and surrounding light intervals.
- **Counterexample:** remove every colon/dot as "filler," or fill all inter-band paper.
  Compare which fold/light relationships are lost; neither zero tone nor more tone is
  the target. The source does not prove a mathematical valley or highlight detector.

#### Tree: texture boundary, branch entry and root contact

[Native PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.png)
and [original TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-remake-20261015/sources/tree-007.txt),
rows 4–7, followed separately by rows 10–13 (rows 8–9 are omitted here, not joined):

```text
; "i "; ;ヾ; ;ヾ; ;ﾒヾ　　　　　　　　　ﾞ　　　　　　　　⊂⊃
ii;, メｿ　ヾ; ;ゞ　"　　　ﾞ
|i;, |ｿ　　 ""　　　　　　　　　　　　　　　　　　　　　　　ﾞ
Il;: |
```

```text
IＩ;; |
从 ゝ,,
""""
　　　''""" ""''"""''　　''""""""''　　''""" """"''
```

- **Contribution:** `ヾ`, `;`, `ゞ` and gaps construct the crown's occupied envelope;
  `メｿ`, trunk-side punctuation and `从 ゝ,,` connect the study to support/root cues.
- **Protected paper:** retain crown notches, branch-entry gaps and patchy ground
  intervals. Do not automatically add a continuous crown outline.
- **Conditional variation:** adapt the crown envelope and texture groups to the
  selected view/scale while preserving required support and root/ground relationships.
  Reusing this exact silhouette at every angle is not a demonstrated solution.
- **Counterexample:** outline every texture edge, fill the crown gaps, or remove the
  root passage while leaving the crown intact. Compare the altered read; generic
  density, glyph counts and an intact outer silhouette cannot decide success.

## Selection and removal procedure

1. Name the intended read: subject, pose/action, characteristic feature, material
   distinctions and required contacts in this shot.
2. Block the mass. Select the few lines or groups that carry those relationships.
   Protect the relevant negative spaces as well as the marks.
3. Realize that selection with the target font's glyphs and legal spacing.
   Font advance is placement distance, not evidence of visible ink coverage.
   Return to selection when the available glyphs cannot express a chosen cue.
4. Create a reduced candidate by removing one dispensable stroke or coherent
   group. Compare both at the intended viewing size and normal reading speed.
5. Keep the reduction only if identity, pose, topology, support/contact, material
   separation, depth, intentional focus and requested expression/style survive. Recheck the complete
   candidate before the next removal; do not batch individually safe deletions.
6. Compare in the actual shot, including overlap and background. Avoid phantom
   connections; do not reveal a hidden structural mark through an occluder.
7. For moving work, inspect the transition as well as the stills. Preserve valid
   attachment to the same feature while allowing legitimate view/pose change.

The goal is the least description that preserves the intended read, not a
mathematically minimal stroke count. A detail earns its place if it supplies
required expression or style even when the object remains generically recognizable
without it. “The silhouette survives” and “the glyphs are technically legal” are
insufficient acceptance tests.

## Rounded constructions beyond one circle spelling

For reusable articulation alternatives, also inspect the
[role-organized component catalogs](aahub-reference-index.md#role-organized-component-libraries),
not only finished-picture categories or frequency-ranked pairs/triples.
The lines/shapes catalog has an explicit circle/sphere section and a separate
curved/bent/branching-line section. The small-eye catalog preserves complete
1–6-row constructions; the pattern catalog supplies whole repeat/transition
arrangements. Match the depicted role, native footprint, neighboring marks,
paper, tone and attachment—not a familiar character substring alone.
Source organization aids lookup but does not decide importance, original
authorship or runtime candidate selection. Indexed entries are not blanket
approval; row-height groups are not proved temporal/LOD correspondences.

`CIRCLES-PROFILE-20261026` records the operator's updated `circle` My MLT,
personally opened on 2026-10-26: 51 saved entries, 45 distinct drawings and six
duplicate saves. All entries match complete original AAHub text; two drawings
also occur on a second archived category page. Exact source/region bindings,
unchanged source TXT, export bytes and separately labelled new Saitamaar
comparison rasters are in the [viewer evidence registry](/Users/r/Projects/unicode-glyph-morphology-explorer/assets/glyphs/contextual/profile_circle_evidence.v1.json).
The profile remains a private draft; the public original category pages are
routed through the [reference index](aahub-reference-index.md#operator-circle-profile-update-2026-10-26).
Profile position, original `aa[index]` and a glyph fragment are three different
locators. No new operator rectangle labels, original authorship or whole-page
approval are inferred from list membership.

In the following table, arrows indicate successive original text rows, **not**
a spacing-preserving transcription. Consult the full TXT and native-font view.

| Construction | Verified example / distinction |
|---|---|
| Compact round, with different returns | Profile03: `γ⌒ヽ` → `乂__ノ`; 04: `γ⌒ヽ` → `弋＿ノ`; 25: `γ⌒ヽ` → `ゝ._ ノ`. These are not interchangeable codepoint spellings. |
| Taller round and flattened neighbors | Profile08, original church57 rows9–14: `γ⌒ヽ` → `{　　　}` → `乂__乂`; separately `(__)` and `γ⌒ヽ` → `乂__ソ`. Its other side uses `ｘ=ミ` → `/　　',` → `λ＿,ﾉ`. |
| Domed cap versus complete circle | Profile05: `γ⌒ヽ` → `{＿＿}` is a cap on a flat base. Do not demand a rounded bottom. |
| Nested framed medallion | Profile07: `Ｙ⌒Ｙ` → `乂_ン` inside a larger frame. Profile19 includes `γ⌒ヽ` → `乂__:ノ` on a vaulted surface. |
| Stacked small and larger rounded forms | Profile13: `(　)` above `/⌒Ｙ` → `乂__ﾉ`. Keep attachment and the neighboring arch. The halfwidth `ﾉ` is not `ノ` or `ソ`. |
| Thick turning arch band | Profile11: `ｲ二㌃゜`, `ｲﾆア゜`, `/ﾆｱ`, `/ﾆ'′` cooperate with `寸ム`, `寸ﾊ`, `∨i,`, `Ⅵｉ`. Profile10 recedes through repeated arch bands; profile23 adds carved crown lobes. Thickness belongs to these architectural forms, not every round subject. |
| Nested rings of rounded cells | Profile15 stained glass: an outer dotted rim, inner ring, rounded cells and protected spaces. `／￣￣＼` and `＼＿＿＿,／` participate across neighboring cells/rows. |
| Broad perspective ellipse / vessel rim | Profile28 altar: changing thick elliptical rim and enclosed plane. Profile37 vessels: `{｀¨¨¨¨´}` and `乂;;;,,　 ノ`; profile41 cylinder ends change orientation. Preserve inner/outer rim, side wall and contact, not just a cap. |
| Chained scallops and shared returns | Profile31: `γ⌒Ｙ⌒ﾝ´｀ヽ`, `γ⌒ｿ`, `乂＿__メ`. Several lobes construct one outline, rather than independent circular stamps. Profile32 nests paired `Ｙ⌒Ｙ` / `人__人` within a larger return. |
| Long, lost-and-found round envelope | Profile33 carries a large rounded body through changing shoulders, flanks and lower turns with deliberate gaps. Profile49 uses long body/ear/neck arcs. A smooth read does not require a continuous closed string. |
| Overlapping fruit rounds | Profile34 clustered fruit; profile39 cherries; profile50 berries: `_{x : . 　. :､}`, `ヽ._,_._,ソ⌒>` and changed returns. Preserve overlap order, stems/attachments, individual paper and bounded side tone. |
| Nested eye / iris / pupil / highlight | Profile35 and43–46: thin and thick eye rims, internal rounds, dark marks, paper and highlights have distinct roles. Profile46's `〃⌒Y` → `乂__ノ` is a small feature inside a much larger curved envelope. |
| Curvature carried by texture | Profile47–48 dog heads use turning `ﾐ`, `シ`, `彡`/related fur marks at the boundary. The mouth's `乂＿_乂` is a different feature; do not confuse the two. |
| Crescent or broken/occluded round | Profile22 preserves outer convex and inner concave boundaries plus bounded tone. Profile16 and40 preserve interrupted architecture/round openings. Do not repair intended concavity, missing masonry or occlusion by forcing closure. |

These extend, rather than replace, the eight supplied crops, paired-lobe
`（(⌒Y⌒)）` example, shallow `jI斗-─--ミ` cap, cup's elliptical rim and
surface-following `彡` → `彳`/`ジ` returns, and other previously bound references.
The list is not an exhaustive AAHub vocabulary. Local readings are interpretations
of inspected stills, not inferred geometric detector predicates or proof of the
original production tool.

**Transfer:** construct the particular rounded feature and its context first.
Choose cooperating marks for cap, shoulder, flank, return, rim thickness,
overlap, enclosed paper and applicable tone. Do not make one sequence a circle
recognizer, force every curve closed, erase required tone or normalize away
fullwidth/halfwidth distinctions. Static variants alone do not prove temporal
insertion; apply the independent temporal reference and approved GIF/glyph
records when implementing construction-preserving scale refinement.

## Recovered AA tools: capability is not construction or attribution

`WINDOWS-AA-20261025` is an operator-requested transfer from a pinned static
source/table audit, not a tutorial quotation, corpus-frequency result or proof
of which editor made an artwork. Full evidence, hashes, exact code locations and
limits are in [the canonical source audit](/Users/r/Projects/unicode-glyph-morphology-explorer/docs/code-provenance.md#source-code-and-exact-combination-audit-2026-10-25)
and its [machine-readable manifest](/Users/r/Projects/unicode-glyph-morphology-explorer/assets/glyphs/contextual/windows_aa_code_audit.v1.json).
These local evidence links are not bundled tools or an instruction to execute them.

### What the recovered mechanisms establish

| Mechanism | Supported finding | Not established |
|---|---|---|
| Orinrin reusable MLT/AST blocks | Complete stored multi-row text is selected and passed into actual layer/text placement using native advances and row spans. Palette group24 contains rounded mouth-like constructions; group22 has related turn fragments. | Image/geometry recognition, automatic selection of a complete arch, original artwork attribution, or safe compliance with another project's collision/spacing laws. |
| Orinrin brush | Repeats a chosen string to a width, using whole characters; the inspected routine can overshoot. The brush vocabulary includes punctuation and directional marks. | Selection of changing directions around a surface; it receives no surface, tangent, image or density field. |
| AA Judgment | Local image-patch scoring, native-width advancement, substitutions and direct tone/blank output. Forty multi-character builder mappings exist; only39 have labels reachable from the fixed matching alphabet. | Forty complete artistic presets, whole-converter/font parity, or a recovered multi-row/temporal construction owner. |
| ASCII Justice | Fixed8×16 cells,93ASCII candidates, local RGB contrast-edge processing, mask fit and density/tone selection. | The Japanese proportional-font vocabulary of the supplied arch/cup, complete converter parity or original artist workflow. |

The pinned converter output-alphabet audit includes substitutions and direct
tone/blank branches, not just the internal matcher alphabet or short combination
list. Each of the nine supplied complete examples contains required characters
outside both inspected builds' emitted vocabularies. This excludes those EXACT
native text constructions as sole untouched automatic output of those builds.
It does not exclude visual approximations, another build, conversion followed
by editing or a different tool. Character availability is necessary, not proof
that an arrangement is reachable. Absence of a named circle recognizer does not
prove that local image matches cannot collectively describe a circle.

### Transfer the drawing relationships, not a production story

Exact [crop/source bindings](/Users/r/Projects/unicode-glyph-morphology-explorer/assets/glyphs/contextual/operator_reference_sources.v1.json)
and [original passages](/Users/r/Projects/unicode-glyph-morphology-explorer/assets/glyphs/contextual/operator-constructions/)
keep screenshot evidence separate from original text and tool provenance:

- Operator crop 03 is church aa[121] rows2–3: `γ⌒ヽ'´` cap over a `{　}` brace
  enclosure around open paper (rebound 2026-10-27, explorer `3f5b6a1`; it was
  previously misbound to Assisi aa[36]). Separately, Assisi church036 (aa[36])
  rows7–8 shows a changing `γ⌒ヽ` cap and `乂__ノ` lower return cooperating with
  their enclosed paper and surrounding architecture; that is an observation of
  the Assisi text, not of crop 03. Neither cap is a complete construction or a
  universal fixed spelling for every circle.
- Basement church073rows7–17: shallow crown, changing sloped/steeper band marks,
  central pillar and flanking open regions cooperate. The band's thickness is
  not permission to add multiple outlines to a plain sphere.
- Church105/106/107rows6–7 share the paired-lobe motif; the supplied crop does
  not uniquely identify one full-artwork variant. Preserve that uncertainty.
- [Cup original TXT](/Users/r/Projects/unicode-glyph-morphology-explorer/assets/glyphs/contextual/aramaki-cup-plate-176.txt),
  rows5–14, ties rim, sparse-to-denser punctuation, `彡` sides and `彳`/`ジ`
  returns to one form; rows15–21 provide plate/context. Density alone does not
  select those directions or boundaries. Its exact original native PNG is not
  packaged; another plate variant or a newly rendered reconstruction is not it.

Keep three workflow categories distinct: manual native-text composition/reuse
over an underlay; automatic local conversion; and hybrid raster construction or
conversion followed by native-text revision. AA Judgment help documents drawing
raster lines and then converting them. A [practitioner's walkthrough](https://ccblassty.blog.fc2.com/blog-entry-6.html)
documents placing/revising text over an image, choosing an identity-bearing
landmark and constructing an outline before its interior—not independent row
completion. Neither identifies the makers/workflows of these particular sources.
The walkthrough's18dot rows and old tools' masks are not the consuming project's
font, spacing or runtime contract. Transfer the method, not those constants.

For manual work, compare complete native passages, neighboring rows and paper,
and disclose computed assistance. For runtime work, the admission, relationship
and temporal obligations remain with the current realizer: an image scorer or
library can supply candidates, not acceptance. Static palettes/brushes supply no
evidence for construction-preserving scale refinement in animation. Do not
attribute the confirmed church-interior behavior to any recovered Windows tool.
Recovered mask galleries and artificial edge plates are diagnostics, not artwork
or artist-workflow demonstrations; do not revive the five explicitly rejected
synthetic assets from the source audit as successful art evidence.

## Vegetation and landscape construction

For the operator's patchy vegetation target, plan patch envelopes and empty intervals
before individual stems. Use the near/middle/far bands that the shot actually contains:
near patches may expose tufts, lean and crossings; middle patches compress them into
compound gestures; distant fields may read through edge rhythm and sparse accents.
These are alternatives to compare, not three mandatory layers or a fixed glyph recipe.

Vary neighbouring silhouettes, lean, width, height and internal spacing **in response
to the intended composition**, not just a random seed. Rocks, roots, flowers, paths and
terrain changes interrupt or redirect patches. Reusable clumps supply vocabulary;
they do not decide placement or repetition intervals. Procedural methods must reproduce
these relationships and pass the same comparison; determinism alone is not authored rhythm.

For trees, compare root flare/ground contact, trunk turn, branch entry, canopy gaps and
underside exposure. Two or three fitted form lines can explain a cylinder without
filling it; that is an example, not a required line count. Keep falling leaves/fruit
distinct from generic speckle. Static references do not specify their animation tempo.

**Bushy does not mean internally filled.** Compare the envelope's bulges, notches,
jagged edge rhythm and selected inward curves with a reduced internal branch network.
Retain the construction that keeps the bushy mass and support readable without turning
every leaf or branch into an equally strong line. T #17 r3 explicitly qualifies its
texture praise with “too structural”; #75 praises an inner curve while rejecting dots.
Do not copy those crops' density to obtain their approved edge character.

Review horizon, mountain, cloud and field lines together with foreground interruptions.
An empty cloud interior can contrast against an organized sky field; deleting all dots
can destroy that relationship just as indiscriminate fill can. Upward and receding
views require changed foreshortening, overlap and spacing, not merely scaled motifs.

**T #73's specific transfer:** retain the distant composition and cloud outlines;
reject the cloud dots; retain sky speckles whose density decreases toward the bottom,
giving the sunset/sky-gradient read. Compare upper and lower sky within the intended
sky region, excluding cloud interiors, at actual size: the directional change and
cloud/sky separation must remain legible. A uniform, reversed or boundary-spilling
field is not that approved treatment. Direction comes from the note; the boundary
and contrast checks operationalize its sky-versus-cloud distinction. This is a regional
reference choice, not a universal sky recipe or permission for screen-color-derived
density ramps. A project that forbids its mechanism must leave transfer unresolved
or propose an explicitly reviewed alternative, not silently import it.

**Night sky is a separate transfer:** T #14 r7 and #25 r1 approve night speckles;
#36 r1 approves star contrast in an underside-branch passage. As an operational
interpretation, compare isolated accents, varied ink weight/spacing and the surrounding
blank sky or foliage, so stars remain distinct rather than becoming uniform grain.
Do not impose #73's downward gradient on night scenes. Declare sky ownership, visibility
behind foreground forms and stable placement; any twinkle, drift or day/night transition
needs its own temporal plan. These notes supply no numerical density or brightness law.

## Ground forms: desert, cracks and craters

T #149 praises minimalism in a desert piece; #154/#157 approve contour/scenery but
reject dots. T #174 praises crack glyphs, and #176 rejects dense inner glyphs while
praising structural lines. These are grounds for selecting terrain form, not permission
for repeated strata at seeded distances. Nor are all indices in this range rock labels.

The labelled crop text supports the following **interpretation**, not an invented
operator explanation: #179 r1 retains broken edges/face strokes beside open ground,
while r2 rejects a repeated `三` mass; #180 r2 and #181 r2 retain edge/face passages,
while their r1 regions reject extensive punctuation fill. #188 r1 rejects repeated
colon/semicolon fill; r6 approves an edge passage that itself includes some tone.
Thus the contrast is selected form versus dominating fill, not “ban every colon.”
#188 r2–5 are unlabelled and remain uninterpreted. #193's “GREAT” approves a crater
exemplar without explaining which feature to transfer. This text/label reading is not
a target-font raster comparison or a completed ground-art design.

For a proposed transfer, map the ground plane, rim/lip, visible wall or face, branches
of a fissure, contact and open interior that actually carry depth in the shot. Compare
a selected edge/face construction against its filled version at target size. Preserve
opening width, perspective and contact; reject filler that overwhelms those cues.
Do not invent cracks absent from the chosen subject, treat every geological line as
required, or derive a procedural spacing rule from a terse regional approval.

## Scale reduction and counterexamples

Retain identity structure before characteristic structure, material indication
and optional detail. Classify by contribution, not by primitive type. Pine-like
foliage texture, hair or a tonal boundary can carry identity; when it does,
preserve or re-express that cue before a dispensable outline segment.

A possible tree sequence is crown subdivisions + branches + trunk → crown
envelope + principal branches + trunk → crown gesture + trunk. This is an
illustration, not a measured AAHub series. If the smaller version loses species,
pose or a required branch junction, revise it rather than asserting that fewer
strokes must be better. Re-authoring, substitution or regrouping may be necessary;
a smaller drawing need not be a subset of the larger drawing's marks.
If no representation at that size preserves the required read, report the size
as unresolved instead of deleting the requirement or claiming successful reduction.

For adjacent LODs, map **gesture, principal shape events, support/contact, required
junctions, protected negative shapes and relationship to neighbours**. The literal
glyphs may differ. Compare both actual-size stills and their transition; do not call
a threshold crossing an animation keyframe merely to excuse a pop.

Structural LOD may need re-construction, not subset deletion. For an explicitly
requested material/tone layer, nested marks can retain surviving identities while
adding/removing lower-priority marks. This is a coherence strategy, not permission
for generic shading, alpha blending or replacing structural lines with tone. The
[temporal reference](temporal-stroke-coherence.md) owns transition and phase checks.

Challenge both directions:

- **Over-description:** extra technically competent strokes obscure the pose or
  compete with characteristic features; a simpler candidate reads equally or better.
- **Under-description:** erasing an internal line removes support, expression,
  an opening or a part relationship although the outer boundary remains.
- **Wrong priority:** reducing a textured crown to an empty oval loses its read.
- **False continuity:** joining two marks simplifies the picture but connects
  separate objects or opposite sides of an opening.
- **Temporal instability:** each scale drawing reads alone, but switching between
  them arbitrarily relocates or respells unchanged features.

## Review receipt

For a claimed authoring result, identify the compared candidates, target font and
metrics, size/shot, retained relationships, rejected reduction and reason. State
whether actual-size and motion previews were inspected. If they were not, label
the structural selection a proposal. This is an authoring check, not permission
to launch a consuming renderer or a substitute for its runtime acceptance.

Include the used note IDs/regions with retain/reject decisions, the relationship
map, any disputed in-place glyph alternatives, and the mark-group removal result.
Keep this receipt in the task's existing canonical owner. Do not claim a skill
amendment or source implementation demonstrates the requested visual result.
