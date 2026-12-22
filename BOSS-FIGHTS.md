# Tokenmaxxing? Ten MutinyBIM boss fights

Got time left on your AI subscription? Give a strong agent one boss fight, turn the reasoning up, come back in about an hour. The win is a small proof or precise blocker, not a giant diff.

**Snapshot:** review 22 Dec 2026; [upstream pin](https://github.com/permitzip/mutinybim/tree/42feefa96bed6b9e8d177113ba55c62a29d77298); register e846fa98, 581 rows; claims synced 22 Dec 16:36 UTC. The twenty selected ideas have no recorded claim or firm link in that snapshot. Related PR/issue checks were bounded; availability can change. Check the row and current GitHub issues, branches and PRs before starting; route evidence to an existing owner instead of duplicating work.

**Start:** use a disposable checkout at the pinned SHA or latest main after checking differences. Use Node 22 and existing dependencies; if setup is missing, report that blocker. Synthetic/public models only. Keep changes narrow; stop at the stated fence. No deployment, live model mutation, new dependencies or engineering signoff.

**Return:** SHA, exact command or precise blocker, expected vs actual, positive and negative controls, and a small patch or fixture. Follow upstream CONTRIBUTING and certify your own commits. Not all proposed tests have been run; do not report them as passed. One strong hour; if blocked, leave a smallest reproducer.

## IDEA-596 · Mechanical — The cord that only goes tight halfway

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-596) · [Pivot/leaf entry point](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-openings/src/rules/swing.ts#L43)

**Fight.** Use one authored pivot/leaf frame from `doorSweeps`; build a planar `node --test` fixture with fixed anchor (0, −2) m and unit leaf tip (cos θ, sin θ) m, θ=0…180°. A declared cord is 2.5 m long.

**Win.** Both endpoints 2.236 m, first length limit ≈18.210°, peak 3 m at 90°. A 3.1 m control clears length only; missing anchor/length = Not proven.

**Fence.** One analytic slice. No actual flexible-body, bend, strain, obstacle, installation or travel certification.

## IDEA-452 · Electrical — Cut the return wire

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-452) · [DC port fixture](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-electrical/__tests__/dc-port.test.ts) · [Existing assumed-return arithmetic](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-electrical/src/fire-alarm/power.ts#L189-L192)

**Fight.** One synthetic 24 V, fixed 0.4 A load and declared separate outgoing/return routes plus an unrouted decoy. Start from DC-port tests and existing DC calculation (which implies twice one-way distance).

**Win.** 12+8 m at 0.05 Ω/m gives 23.60 V; return alone becomes 18 m → 23.40 V. Remove return → Not proven; no zero-length or cached answer. Save/reload if the native read path represents both conductors.

**Fence.** Non-fire-alarm diagnostic, no new conductor schema, sizing or installation claim. If explicit separate route IDs lack a supported seam, return native gap + test-only reader.

## IDEA-592 · Plumbing — Catch the impossible sump

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-592) · [Existing sump proxy](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-plumbing/src/library/plumbing-parts-detail.ts#L891-L925)

**Fight.** One offline `capacity.test.mjs`: explicitly closed 500×500×400 mm synthetic inner cavity, declared inventory and traceable geometry IDs. Run `node --test capacity.test.mjs`.

**Win.** 100 L geometric bound: 90 L within; 120 L over by 20 L. Open/absent interior = Not assessed, never substitute external bounding box. Real library sump metadata and solid proxy are an unknown control.

**Fence.** Read-only diagnostic; no vessel operating capacity, pump sizing, hydraulic or installation claim. No lint/schema/UI or external-shell shortcut.

## IDEA-23 · Fire protection — Pipe is drawn. Are the heads evidenced?

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-23) · [Station 9 pipe-only report](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/benchmarks/station-9/heavy/chain/steps/07-sprinklers-b.ts#L351-L370) · [Existing discussion](https://github.com/permitzip/mutinybim/issues/43)

**Fight.** Use public Station 9 report as evidence of a pipe-only candidate, not as an actual coverage claim. Make one offline `window-curtain-control.test.mjs` for synthetic explicitly authored glazing face/head positions and arbitrary declared intervals; run `node --test window-curtain-control.test.mjs`.

**Win.** Complete stated interval inventory reports geometric coverage; remove one yields gap; wrong side/solid panel doesn't count; missing declared basis or pipe-only = Not assessed. Reversed/translated host invariant.

**Fence.** Pure synthetic geometry, no actual sprinkler spacing, listing, system performance or code compliance. Native Station 9 heads are not established; attach evidence to the existing #43 epic if useful, no competing add-on.

## IDEA-244 · Structural — The stair and the steel

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-244) · [Stair example](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-script/examples/stair-arrival.ts) · [Beam end fixture](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-first-party/src/seed/showcase-beam-end-stretch.ts)

**Fight.** Model a synthetic stair and two explicitly named straight stringer datum lines. Compare authored endpoints to declared stair-relative support positions; use the existing stair example and beam-end fixture as entry points.

**Win.** Report signed endpoint deltas; aligned = 0, one displaced 25 mm = mismatch, reversed endpoint ordering unchanged, missing member or support datum = Not checked. Return fixture and repeat command.

**Fence.** Geometry only, no invented bearing adequacy, connection or stair-code decision. #976 upper exit/slab and #1265 member overlap are adjacent, not this specific pair.

## IDEA-598 · Civil — Earthwork with error bars

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-598) · [Existing grading command](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-civil/src/grading-command.ts#L100-L150) · [TIN tests](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-civil/__tests__/c5v-landxml-cutfill.test.ts)

**Fight.** Run three native `civil.surface_cut_fill` calculations using the existing TIN test harness: selected 10 × 10 m patch, nominal 1 m separation, each complete plane independently ±50 mm. `npx --no-install jest --runInBand --runTestsByPath packages/bim-pack-civil/__tests__/c5v-landxml-cutfill.test.ts`.

**Win.** Independent deterministic bounds 90 / 100 / 110 m³; around zero, keep separate cut and fill magnitudes 0–10 m³ (no net cancellation). Remove a face and withhold whole-site bound; missing uncertainty isn't zero.

**Fence.** No new terrain engine, statistics claim or quantity signoff. #2083 duplicate-face refusal and #2084 contours already landed.

## IDEA-514 · Architecture — The crowded drawing that admits it

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-514) · [Native mark path](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-kernel/src/drawing/runs.ts#L1876-L1903)

**Fight.** Force one crowded native plan-mark cluster through `drawPartSymbol`/`placePartMark`, using `markFits`. Start `npx --no-install jest --runInBand --runTestsByPath packages/bim-kernel/__tests__/plan-mark-damper-diffuser.test.ts`. Current source can omit a mark when placement fails.

**Win.** Unplaceable mark produces a named unresolved ID and a picture; try a small view-scoped callout only if room. Sparse marks unchanged; all candidates rejected fails visibly; reorder stable.

**Fence.** Don't rebuild sheet annotations. A useful diagnostic beats an untested layout engine; do not claim all historical stacking is still present.

## IDEA-502 · Construction and trades — The model writes the build book

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-502) · [Script playback](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-script/src/kit-schedule.ts#L106-L112) · [Progress implementation](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-kernel/src/construction/planned-progress.ts#L74-L92) · [Existing visibility issue](https://github.com/permitzip/mutinybim/issues/1314)

**Fight.** Use existing read-only `schedule.playback` / `plannedProgressAt`. One synthetic stand, three stable part IDs, explicit dated stages; pin one model and build three planned frame receipts. Start `npx --no-install jest --runInBand --runTestsByPath packages/bim-kernel/__tests__/planned-progress-at.test.ts`.

**Win.** Frames show completed counts 0→1→3, stable IDs, current-stage highlight. Undated/missing stage or incomplete read stays unresolved, same-day ordering uses explicit together/unknown policy. Deterministic frame JSON is sufficient if view seam unavailable.

**Fence.** No saving visibility overrides, no new schema, no actual installation claim; #1314 existing hidden-ID bug stays separate.

## IDEA-375 · Real estate and owners — The specification that cites itself

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-375) · [Section schema](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-kernel/src/blocks/table-spec.ts#L114-L132) · [Existing spec sheet case](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-kernel/__tests__/wave8-spec-sheet-835.test.ts)

**Fight.** One synthetic issued spec/TOC and three authored references. Start `SpecSheetTableSpec.sections` and the existing spec-sheet fixture: `npx --no-install jest --runInBand --runTestsByPath packages/bim-kernel/__tests__/wave8-spec-sheet-835.test.ts`.

**Win.** One found, one missing only against complete inventory, normalized duplicate 08 71 00 / 087100 retains both citation anchors. Partial/stale TOC = Not assessed, never fabricated absence.

**Fence.** Report-only. No OCR, document ontology or real PDF alteration. #835 spec table is a rendering seam, not this census.

## IDEA-520 · Software and agents — One lazy panel can't blank the editor

**BOSS FIGHT** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-520) · [Lazy loader seam](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-editor/src/client-only.tsx#L30-L63)

**Fight.** One synthetic failing lazy loader in the existing `clientOnly` path. Start with `npx --no-install jest --runInBand --runTestsByPath packages/bim-editor/__tests__/wave3-editor-chunk-and-schedules.test.tsx`; isolate a local fallback and Retry with a fresh lazy instance.

**Win.** Keep sibling dirty text untouched when the panel rejects; successful retry restores that panel; persistent rejection remains in the panel. Existing stale-chunk toast/reload behavior stays unchanged.

**Fence.** No global error-boundary rewrite, cache purge, or deployment. If native harness cannot isolate loader, return exact blocker.
