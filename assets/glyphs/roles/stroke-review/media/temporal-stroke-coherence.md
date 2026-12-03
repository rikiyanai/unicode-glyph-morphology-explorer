# Temporal stroke coherence

Read for animation, moving cameras, procedural text-art realization, or diagnosing
shimmer/crawl. SKILL.md sections 4.6 and 10 own the compact invariants. This reference
supplies ownership, change conditions, diagnostic tests and evidence requirements.
Apply SKILL.md's [executor repair contract](../SKILL.md#executor-repair-contract)
when using these diagnostics to change an implementation or authored animation.
For runtime feature admission, travelling fields and material-color checks, also use
the [runtime realization contract](runtime-realization-contract.md); its feature record
extends the compact correspondence record here rather than creating a second owner.

Contents: authority; three stability layers; defect vocabulary; persistent ownership;
phase/change rules; frame construction/repair; native-glyph checkpoint;
playback tests and receipt.

## Authority and scope

`TEMPORAL-20261009` is an operator-requested operational synthesis, not a measured
runtime result or a claim that one tracker solves every case. Tutorial precedents:
P2 20:18 (preserve pattern), 22:10–23:45 (contact through frames), 24:50–25:20
(information/AA adjustment), 34:17–35:09 (occlusion and neighbouring form); P1
01:00:33–01:00:58 (partial playback, jitter and pattern checks). Exact local
transcript links are in [the structural reference](structural-line-selection.md#annotation-evidence-and-transfer-boundaries).

FL4512 provides a design precedent, not visual acceptance:
[paper, “From cell topology to feature topology”](/Users/r/Projects/asciicker-Y9-2/docs/agent/glyph-rendering-paper/2026-07-07-fl4512-first-rough-draft.tex)
separates tracked chains from glyph presentation (inspected lines 3376–3387,
3413–3426). Its [rejected semantic spike](/Users/r/Projects/asciicker-Y9-2/docs/agent/glyph-rendering-paper/2026-07-17-fl4512-fl4547-semantic-skeletal-glyph-spike-spec.md)
explicitly distinguishes persistent path samples from moving-cell ownership
(“Two-wall interpretation”). Do not import its proposed mechanisms as proven fixes.
For research detail, the FL4512 corpus skill's [temporal chapter](../../fl4512-rendering-npr-rendering-techniques/chapters/ch05-temporal-coherence-trilemma.md)
routes the flatness/motion/continuity literature; its [hatching chapter](../../fl4512-rendering-npr-rendering-techniques/chapters/ch07-hatching-pen-and-ink-and-tone.md)
routes nested tone/resolution marks. These are secondary research guides, not authoring
permission for their blending, fading, texture mapping or unstable-feature deletion.

The consuming project's layout, projection, required subjects, motion and acceptance
contract wins. Do not weaken it by invoking a general NPR trade-off. If a requirement
cannot yet be met, preserve it and report the limitation. Still artwork and note labels
cannot establish a motion algorithm or accepted playback.

## Three separate stability problems

| Layer | Decision | Diagnostic |
|---|---|---|
| Spatial text-art AA | Which partial glyphs and empty advances describe the intended line? | Compare the corner/curve, joins and negative shapes at actual size. |
| Glyph rasterization | How does fixed text produce pixel coverage at its actual scale and placement? | Hold text and style fixed; inspect subpixel translation, scale, atlas/filtering and paint. |
| Temporal construction | Which feature persists, how does it move, and when may its articulation change? | Follow feature/sample IDs, phase, anchors, visibility and codepoint changes through playback. |

All can contribute to shimmer; unstable codepoint selection is not the only cause.
Stable IDs do not prove stable pixels, and a smooth still does not prove temporal
coherence. Raster filtering cannot repair wrong structure or correspondence. Do not
prescribe blur/TAA/ghosting or glyph deformation where the output contract forbids it.
Temporal anti-aliasing (TAA), if used by the renderer, belongs to raster sampling and
history accumulation here; it is not a synonym for persistent feature ownership.

Use **temporal instability** as the umbrella; record symptoms before assigning causes:

| Symptom | Working diagnostic meaning |
|---|---|
| Shimmer / flicker | Unintended sparkling or variation in ink weight, contrast or visibility; inspect both raster and construction. |
| Glyph flip | Alternating spellings of a feature without a sufficient geometric/articulation reason. |
| Phase crawl | Sequence/AA pattern walks along a line independently of the represented feature. |
| Texture swimming / glyph crawl | Surface marks drift relative to their intended attachment. |
| Sliding / sticking | Marks move incorrectly relative to their owner, or remain screen-fixed while it moves (shower-door effect). |
| Popping / topology pop | Sudden unexplained appearance/loss of a mark, run, contact or connection. |
| Gap crawl | A separating gap moves independently of the occluding relationship. |
| Line boil / dither boiling | Contour variation / regenerated texture across frames; not an intentional style unless explicitly authored as such. |
| Correspondence failure | Surviving depicted features cannot be matched across frames; an underlying failure, not a synonym for every visible symptom. |

## Persistent feature, variable articulation

Keep the record small, per important feature or group:

`feature ID | owner/attachment rule | depictive role | base path + stable samples |
anchors/incidence | protected gaps | material | view/LOD articulation |
phase mapping | allowed events + transition policy`

For hand-authored frames this can be a correspondence sheet; a runtime may encode it.
The **base path** represents the selected feature; glyph sequences articulate it.
Cells, row packing, glyph count and visible membership are destinations, not identity.
Preserve the feature's identity across keyframes/LODs; those select representations,
not unrelated replacements. Newly revealed portions join existing correspondence.

Choose attachment by depictive function:

- Structural contact/crease marks follow their owning part and valid relationships.
- View-dependent silhouettes/form lines follow the corresponding projected feature;
  they are not necessarily painted onto one fixed surface point. Legitimate silhouette
  migration under camera rotation is not automatically texture swimming.
- Surface texture follows its surface/part coordinates and declared distribution.
- Leaves, spray or other independent particles follow their trajectories and lifecycle
  events, not a newly seeded scatter in every frame.
- UI follows screen registration. Do not apply that rule to world marks.

Judge **motion coherence** (correct attachment/motion), **temporal continuity** (no
unexplained abrupt changes) and **graphic flatness** (the intended on-page mark scale
and character) separately. State their required behavior for each layer; choosing one
priority does not silently waive the project's other requirements.

## Construction-preserving scale refinement

Operator-confirmed reference relationship, 2026-10-23; an application of
**persistent feature identity, variable articulation**, not a new tutorial term
or a claim about the GIF producer's algorithm. The operator explicitly confirmed
the boxed **church INTERIOR walkthroughs**, not the exterior church approach.

As projected size increases, the viewer should read the same construction
growing: window apex/jamb/sill relationships, panel corners and the diamond's
turns remain related while connecting runs acquire more intact native glyphs.
Here “inner glyphs” means intervening marks between structural anchors, not
necessarily shading inside an outline. Decreasing scale uses related coarser
articulation without losing the required read. An anchor moves with its projected
feature; neither its screen coordinate nor its particular codepoint is immutable.

For a procedural renderer, this implies responsibilities rather than one pipeline:

1. Carry selected feature/span identity, anchor/incidence relationships, protected
   negative shapes and related scale alternatives independently of glyph count.
2. Project the current construction and evaluate current visibility. Preserve
   corresponding relationships, not a frozen screen-space drawing.
3. Map still-valid articulation and phase to the corresponding spans. Extend,
   contract or refit locally where projected form/scale requires it, considering
   neighboring rows, joins and paper together. Do not restart every span from a
   newly normalized visible length or globally respell an unchanged construction.
4. Preserve native masks, advances and the consuming project's placement policy;
   change the construction's span and articulation, not glyph aspect/size or
   arbitrary inter-glyph gaps that break intended continuation.
5. Publish the cooperating construction consistently to raster and text/export.
   Raster filtering/TAA cannot supply missing feature correspondence. An SDF or
   other underdrawing can carry geometric fit, but an anonymous field alone does
   not provide the selected anchor/relationship/phase ownership described here.

This is not a universal fixed-string rule: a small `∧` may need a related
multi-glyph apex construction at larger scale. Nor does the reference establish
strictly nested insertion, an immutable world sample for every glyph, zero crawl
everywhere, or a fractal-dithering implementation. “Fractal dithering” is only the
operator's analogy for coherent refinement rather than wholesale reseeding.

Exact source-bound witnesses in the consuming Shallot repository:

- [Sparse interior, boxed GIF](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-glyph-expansion-20261023/church-interior-sparse-red-box.gif)
  and [richer interior, boxed GIF](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-glyph-expansion-20261023/church-interior-rich-red-box.gif).
  Early upper box: three pointed sanctuary windows; lower box: bordered altar
  front and emerging diamond. Compare encoded f048/072/095/112 at
  4.31/6.23/8.07/9.43 seconds, including the whole scene and native-size details.
- Original glyph records:
  `evidence/ascii-authoring/church-interior-no-overlap-20261012/frames.json`
  and `church-interior-depth-window-light-20261013/frames.json`, selected records
  copied verbatim in [the annotation receipt](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-glyph-expansion-20261023/interior-annotation-receipt.json).
  Encoded f000–112 map to source samples0–112; f113–152 map to120–159.
  Encoded112 holds original112–119. Both GIFs retain153frames and14630ms.
- Static AAHub C#101 [PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-101.png)/[TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-101.txt),
  rows1–24: vault/column/return relationships; C#104 [PNG](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-104.png)/[TXT](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/church-graveyard-walk-pan-20261015/sources/reference-104.txt),
  rows2–5 and15–21: pointed upper construction and framed altar panel.
  These stills inform construction, not temporal behavior or per-glyph animation.

The operator confirmed the witness and desired relationship; this does not
certify every reference defect or the consuming runtime. Agent inspection was
ordered PNGs plus original glyph records, not normal-speed playback. Keep
runtime-specific implementation maps and unresolved proof in the project's
[canonical evidence owner](/Users/r/Projects/trueff-shallot/evidence/ascii-authoring/README.md#operator-correction-interior-walkthrough-not-exterior--2026-10-23),
not as universal architecture mandates in this skill.

## Phase and change rules

Parameterize along persistent feature correspondence, not the current visible interval.
Normalized arc length is a coordinate, **not a stable sample ID**. Recomputing it over
a clipped, extended or differently sampled path can redistribute every surviving mark.
Keep stable sample/anchor correspondence and an explicit mapping to the current path;
preserve phase on surviving spans. On split/merge/trim/extend, map predecessor spans
to successors and repair the changed neighbourhood without rephasing unrelated spans.
For a genuinely travelling wave or growing stroke, author phase velocity/direction and
lifecycle explicitly; its motion is not an instability to suppress.

| Change | Permitted response | Not justified |
|---|---|---|
| Unchanged shape translates | Transport its existing articulation under the declared placement policy. | Respelling from cell crossings or moving the pattern within an intact run. |
| Pose/view changes projected form | Refit corresponding sequences, preserving valid contacts and phase. | Locking wrong glyphs, or rebuilding unrelated features. |
| Visibility changes | Occlude/reveal the affected portion; retain the surviving feature's identity. | Rekeying the full run because membership changed; suppressing required visible portions. |
| Genuine topology event | Apply an explicit local correspondence/event mapping. | Inferring topology change solely from a cell collision or ordering change. |
| LOD/articulation boundary | Use a declared transition between related representations. | Calling an arbitrary threshold an authored animation keyframe. |
| Material/tone changes | If permitted, use nested marks so surviving marks retain correspondence. | Reseeding the field or importing forbidden fading/density ramps. |

**Floating/intact-run mode:** transport the run as a unit. Translation with unchanged
projected shape, scale and visibility must not change its internal glyph choices,
advances, order or AA phase. Keep projected
attachment/parallax correct; do not resolve collisions by hiding whole required runs.
Suppressing a smaller span solely to remove overlap is the same false fix. Apply the
[visibility/collision distinction](runtime-realization-contract.md#visibility-is-not-layout-collision).
Internal articulation stays fixed under unchanged projected form; the run itself must
still move with its feature. “Nothing moves” is not a valid camera-motion test.

**Strict row-text mode:** glyphs and spacing must remain legal text under the project's
placement/keyframe policy. Do not borrow floating offsets implicitly, freeze the camera,
or declare lattice-induced churn acceptable. A representability conflict is an unresolved
constraint to report, not authorization to cheat either motion or text output.

Where the consuming project explicitly permits **exact-text keyframes with positioned
intact-run in-betweens**, use that declared hybrid policy, not a stricter per-frame
row-snap invented by this skill. Label exports honestly. Stopping input is not an
articulation event and must not cause snapback; visibility membership alone is not an
authored keyframe. Keep this policy distinct from floating-at-rest placement.

## Frame construction and repair order

1. Carry forward the feature and sample correspondence under actual scene/part motion.
2. Update projected paths and genuine view/topology events; establish visibility and
   contact/occlusion gaps from the current relationship, not previous screen occupancy.
3. Map surviving articulation/phase to those paths. Keep valid incumbents; refit where
   pose, view, visibility or the authored animation requires it, considering neighbours.
4. Realize legal rows/runs and material paint under the consuming project's contract.
   Expose layout conflicts; do not silently delete, duplicate or ghost structure.
5. Compare the transition in context, then check fixed-articulation raster stability.

Repair ownership/correspondence first, then phase/events, then constrained articulation,
then raster/paint problems. This is a diagnostic order, not a mandated engine pipeline.
Hysteresis may reduce trivial candidate flips only while the incumbent remains within
the declared fit tolerance and satisfies connections, contacts, gaps and attachment.
It must yield when invalid and must not delay real visibility or freeze motion. Record
the tolerance and why a replacement occurred; no universal numeric threshold is supplied.

## Native-glyph checkpoint before a longer batch

For construction repairs, iterate **native glyph passages in relevant key views
→ short transition → longer batch**. Choose views/events that challenge the
specific relationship; front/oblique/side are useful examples, not mandatory
poses for every subject. Inspect actual-size PNG with the corresponding original
TXT/glyph records, not only projected curves or a construction overlay.

First compare contributing marks, neighboring rows, contacts and protected paper.
Then test a short relevant translation, rotation, occlusion or scale transition;
include lighting when it controls the construction. Preserve useful neighboring
passages. Extend the batch after these checks support the intended read, rather
than generating every construction frame before trying native glyphs.

Construction-only frames are a diagnostic, not glyph-art approval. This checkpoint
does not prescribe a renderer pipeline, require manual typing of procedural runtime
frames, or establish that a particular project's consumer is connected. If playback
is unavailable, follow the project's authorized pre-edit frame-sequence exception
and label that evidence honestly; final normal-speed motion acceptance stays pending.

## Playback tests and acceptance receipt

Use the actual target font, row pitch, size, paint, presentation mode and shot. Inspect
normal-speed playback and frame-stepping; aligned comparisons supplement, not replace,
unregistered playback. Test camera and object motion independently, then together.

| Test | Required observation |
|---|---|
| Static camera, static subject | No unexplained spelling, ink-weight, paint or visibility changes. |
| Slow translation and reversal across placement boundaries | Correct transport; no internal run crawl, flip or whole-run suppression. |
| Camera rotation/perspective motion | Legitimate projected-feature changes with correspondence; no unrelated rekeying or screen sticking. |
| Object/part motion and contact | Intended arcs/spacing and volume read persist; contacts and gaps track the correct parts. |
| Partial occlusion then reveal | Surviving span retains phase/identity; gaps follow the occluder; revealed content does not reset unrelated marks. |
| Path extension/trim or real junction event | Local change, not redistribution of the whole sequence. |
| Zoom through each LOD boundary, both directions | Related constructions preserve required read; no threshold chatter or arbitrary phase reset. |
| Required dynamic layer with camera still | Water/waves/particles actually advance at intended tempo; stability was not bought by stopping them. |
| Fixed glyph sequence translated at target raster scale | Any remaining shimmer is diagnosed independently of codepoint selection. |

Evidence must identify build/artifact, feature IDs where available, clip and frame/time
ranges, expected events, actual defects, and which tests were not run. For a replacement,
record predecessor/successor, cause and affected span; for retention, verify the feature
is still correctly attached. Churn statistics alone cannot pass: zero churn can mean
frozen motion, and a legitimate rotating curve can require glyph changes.

Retain failed clips and distinguish **proposed**, **implemented**, **observed** and
**operator-accepted**. A clean still, build success, source restoration or this skill
update proves none of the later states. Store receipts in the consuming task's canonical
owner. These checks do not authorize launching a renderer or bypassing reviewer ownership.
