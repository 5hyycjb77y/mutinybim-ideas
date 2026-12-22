# First-PR board · Ten small wins

First time here? Pick one small, satisfying slice. Hand your agent the whole card and say **go**. A regression, worked example or honest red fixture is a useful first contribution.

**Snapshot:** review 22 Dec 2026; [upstream pin](https://github.com/permitzip/mutinybim/tree/42feefa96bed6b9e8d177113ba55c62a29d77298); register e846fa98, 581 rows; claims synced 22 Dec 16:36 UTC. The twenty selected ideas have no recorded claim or firm link in that snapshot. Related PR/issue checks were bounded; availability can change. Check the row and current GitHub issues, branches and PRs before starting; route evidence to an existing owner instead of duplicating work.

**Start:** use a disposable checkout at the pinned SHA or latest main after checking differences. Use Node 22 and existing dependencies; if setup is missing, report that blocker. Synthetic/public models only. Keep changes narrow; stop at the stated fence. No deployment, live model mutation, new dependencies or engineering signoff.

**Return:** SHA, exact command or precise blocker, expected vs actual, positive and negative controls, and a small patch or fixture. Follow upstream CONTRIBUTING and certify your own commits. Not all proposed tests have been run; do not report them as passed. Some evening-tagged ideas are deliberately narrowed to a starter-sized test/docs/fixture slice; the original idea's size remains unchanged.

## IDEA-512 · Mechanical — Which way is out?

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-512) · [Connector seam](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-script/src/kit-parts.ts#L1863-L1874)

**Start.** One rectangular synthetic part with a single unambiguous authored face. Start at `PartBuilder.connectorAt`; add a diagnostic/test in `npx --no-install jest --runInBand packages/bim-script/__tests__/connector-frames.test.ts`.

**Win.** Outward normal passes; inward and tangent flag; corner/free placement cannot infer a face. No automatic flip.

**Fence.** One face only; no new connector schema or installation fit. #413 was system-kind validation, not face orientation. This is a deliberately narrowed slice of an evening-sized row.

## IDEA-443 · Electrical — Connected does not mean available

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-443) · [Building fixture](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-kernel/__tests__/fixtures/electrical-building.ts#L105) · [Existing link helper](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-kernel/src/connections/links.ts#L50)

**Start.** One small fixture in `electrical-loads.test.ts`, using the existing Building electrical fixture, `linkServing` and `electricalLoadOf`. Run `npx --no-install jest --runInBand packages/bim-pack-electrical/__tests__/electrical-loads.test.ts`.

**Win.** Keep a 750 VA nameplate and connectivity distinct from explicitly declared source available/unavailable; deleting availability means Unknown and removing the link means Disconnected, never fake 0 VA.

**Fence.** Three evidence columns only. No new outage engine, source model, energized-circuit or code-compliance claim. #881 connector lint, #1046 feeder sum and #302 discovery remain separate.

## IDEA-174 · Plumbing — Same nominal pipe, different invert

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-174) · [Native invert arithmetic](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-plumbing/src/drainage/outfall.ts#L152-L170)

**Start.** Add one black-box case to the existing `SewerSite` → `outfallWalk(...).profile` tests: two registered products same nominal size, different known inner bores, equal centerlines/level. Run `npx --no-install jest --runInBand packages/bim-pack-plumbing/__tests__/p13-sewer-walk-checklist.test.ts`.

**Win.** World invert = level + local centerline Z − inner diameter/2. Both invert deltas = −Δbore/2; signed fall equal; identical product control equal. If already green, report existing behavior and stop.

**Fence.** Regression-only. No new routing, provenance schema or hydraulic/sizing/install claims; full provenance is a follow-up. This is a deliberately narrowed slice of an evening-sized row.

## IDEA-381 · Fire protection — Blame the synthetic table, not the doors

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-381) · [Current per-door path](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-openings/src/rules/rating.ts#L79-L120)

**Start.** One characterization fixture using existing `review-rating-diagnostics.test.ts`. Invent a deliberately impossible synthetic table minimum beyond the fixture's declared ceiling, against two synthetic doors. Run `npx --no-install jest --runInBand packages/bim-pack-openings/__tests__/review-rating-diagnostics.test.ts`.

**Win.** Record current per-door findings; proposed result is one basis/table finding. Attainable synthetic row is a control; genuinely low fixture still mismatches its attainable row.

**Fence.** Red fixture and exact hook only. No real rating values, code policy, rule/schema changes, or engineering interpretation; #1074 addressed order.

## IDEA-92 · Structural — Upper arrival isn't the whole stair

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-92) · [Upper-arrival fixture](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-architecture/__tests__/stair-arrival.test.ts) · [Merged upper arrival](https://github.com/permitzip/mutinybim/pull/976)

**Start.** Add one scoped control to the current upper-stair arrival fixture: one stair and its named upper slab; vary only an independent synthetic lower-support datum or remove that datum. Start `npx --no-install jest --runInBand packages/bim-pack-architecture/__tests__/stair-arrival.test.ts`.

**Win.** Upper-arrival result stays identical under unrelated lower-support change; document explicitly that lower support/riser split is Not checked. Move the upper slab 6 mm outside the existing 5 mm tolerance as the red control.

**Fence.** One test and scope note only. #976 already checks upper gap/height; do not duplicate #752 slab datum docs or add any lower solver, stair geometry, bearing or code verdict.

## IDEA-85 · Civil — Topsoil is not counted twice

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-85) · [Civil worked example](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-civil/README.md#L71-L99)

**Start.** Add one worked ledger near the Civil cut/fill README: 10 × 10 m stripped footprint, 0.2 m stripping, then 0.5 m additional subgrade. Existing check: `npx --no-install jest --runInBand packages/bim-pack-civil/__tests__/c5v-landxml-cutfill.test.ts`.

**Win.** 20 m³ topsoil, 50 m³ subgrade, 70 m³ original-to-final total. With unknown stripped area, report unknown not zero.

**Fence.** Documentation only, bank volume not loose haul or pricing; do not change #1815 overlap behavior.

## IDEA-588 · Architecture — Missing or just unread?

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-588) · [Existing sheet warnings](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-script/src/sheet-check.ts)

**Start.** Make one synthetic ten-page manifest and `sheet-index.test.mjs` in scratch. Run `node --test sheet-index.test.mjs`. The current sheet-check path is not a document index, so return the minimal fixture and result contract.

**Win.** Find A-102; an unread page that could be A-103 yields Not indexed, never Missing. Mark B-102 missing only with a complete B inventory.

**Fence.** Fixture-first, not a native indexing feature. No OCR/PDF processing, no claims about a real drawing set; #1295 concerns sheet-number rendering. This is a deliberately narrowed slice of an evening-sized row.

## IDEA-503 · Construction and trades — A 100 mm print check

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-503) · [Drawing scale label](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-kernel/src/drawing/views.ts#L4115-L4124)

**Start.** One test-only scene/export witness for an explicitly 1:1 drafted detail with a 100 mm calibration bar each way. Start `npx --no-install jest --runInBand --runTestsByPath packages/bim-kernel/__tests__/viewport-sheet-fit.test.ts`.

**Win.** Assert 100 mm in the scene and record the current SCALE: NONE label if it appears; a 1:2 control has 50 mm; diagram remains NONE.

**Fence.** No full print system rewrite, physical printer or fabrication signoff. If the scene lacks a 1:1 semantic seam, return the failure and proposed scope. This is a deliberately narrowed slice of an evening-sized row.

## IDEA-125 · Real estate and owners — A copied door didn't get inspected

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-125) · [Rating evidence test](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-openings/__tests__/rating-unannotated.test.ts#L84-L114) · [Provenance discussion](https://github.com/permitzip/mutinybim/issues/820)

**Start.** Add one copied-door case to `npx --no-install jest --runInBand --runTestsByPath packages/bim-pack-openings/__tests__/rating-unannotated.test.ts`. Use existing native clone/placement only if supported; otherwise document the missing copy seam.

**Win.** Original retains the recorded observation; copied annotation is not recorded as observed. Type evidence remains from type, not verified as-built.

**Fence.** Test-only; no new provenance schema or door/fire rating compliance. #820 remains the broader design discussion.

## IDEA-306 · Software and agents — Zero warnings isn't a clean bill

**STARTER SLICE** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-306) · [Existing tier helpers](https://github.com/permitzip/mutinybim/blob/42feefa96bed6b9e8d177113ba55c62a29d77298/packages/bim-pack-openings/src/tiers.ts#L235-L261) · [Merged tier PR](https://github.com/permitzip/mutinybim/pull/879)

**Start.** One tiny coverage-summary fixture using existing `tierOf()` / `isNotChecked()`. Add a single `packages/bim-pack-openings/__tests__/report-tier-coverage.test.ts` and run `npx --no-install jest --runInBand --runTestsByPath packages/bim-pack-openings/__tests__/report-tier-coverage.test.ts`.

**Win.** With explicit scope, zero warnings plus one real `openings.exit_not_checked` info finding must read Not assessed; an explicitly checked clean control reads No findings; cosmetic warning retains its tier.

**Fence.** Test/report-only, do not change severity, rules, acceptance or code/licensed-review semantics. Never infer completeness from empty findings. #879 already added tiers.
