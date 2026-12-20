# Tokenmaxxing? Ten MutinyBIM boss fights

Got time left on your AI subscription? Give a strong agent **one boss fight**, turn up reasoning, and come back in about an hour. “Make no mistakes” means show your evidence, not claim certainty. A tight reproducer or a proved gap counts as a win.

**Start here:** Pin [upstream main](https://github.com/permitzip/mutinybim) before touching anything. Use synthetic or already-public models. Check the linked issue or PR for active work; don't open a competing lane. For **DESIGN FIRST**, return a fixture and a decision note, not an implementation. Work in scratch by default. No push, deployment, new dependency or new solver is part of the challenge.

**Return:** Pinned SHA, one runnable command or a precise blocker, expected vs actual, one negative control, and the narrowest next action. Keep unknowns visible. Scope the PR before adding more code.

**First pick:** IDEA-298 for a geometry boss fight. For a live upstream lane, help [the existing overhead-door draft #1405](https://github.com/permitzip/mutinybim/pull/1405) prove the high-lift headroom case without making a curved-track claim.

## IDEA-298 · The door writes its own spec

**GO · bounded prototype** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-298) · [#883](https://github.com/permitzip/mutinybim/pull/883)

**Fight.** Use one native fixed-axis leaf, one adjustable jamb, and one named obstruction. Sweep pivot setback and leaf width across a small deterministic grid. Call the first-contact checker from upstream PR #883 instead of writing a new solver.

**Win.** Deliver a feasibility map with Clear, Blocked, and Not checked distinct. Independently verify one pair that straddles the boundary and show the obstacle and contact bracket. Delete its usable body or a required datum and show why the map won't certify that case.

**Fence.** No five-door product spec, compound hinges, or compliance claims. A sampled grid is not proof between design points.

## IDEA-33 · The fan that follows its curb

**GO · native fixture; avoid overlapping PRs** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-33) · [#1480](https://github.com/permitzip/mutinybim/pull/1480) · [#1590](https://github.com/permitzip/mutinybim/pull/1590) · [#1707](https://github.com/permitzip/mutinybim/pull/1707)

**Fight.** Author one curb, its fan, and a control fan on a different host. Move only the first curb by a declared offset. Use the existing native host/placement path; if the model cannot express the relation, show the smallest gap.

**Win.** Report before/after IDs and transforms. The first fan follows exactly, the control does not move, and save/reopen preserves the relationship. Remove the curb and show a named missing host rather than silently falling back to a level.

**Fence.** No linked-roof height fix or automatic rehosting. PR #1707 already addresses the linked seat warning.

## IDEA-53 · The wash bay that drains

**DESIGN FIRST · one-bay evidence** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-53) · [#822](https://github.com/permitzip/mutinybim/issues/822)

**Fight.** Put a trench drain and a declared outlet in a synthetic wash bay. Compare a simple hand-calculated 1% fall with the smallest native model you can express. Put the proposed ownership of fall, depression, and outlet in the existing design discussion.

**Win.** Return a section, two expected elevations and a trace from drain to outlet. Reverse the fall and disconnect the outlet in separate controls; don't let either read as good.

**Fence.** No new stored fields before the design decision, no flow or capacity claim, and no interceptor sizing.

## IDEA-194 · Who owns the space above the ceiling?

**GO · one reservation** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-194) · [#1337](https://github.com/permitzip/mutinybim/pull/1337)

**Fight.** Add a named cable-service envelope above one ceiling beside a duct. Move only the envelope across the ceiling zone boundary and include a second, unrelated reservation as a control.

**Win.** Report a before/after section and a witness naming both volumes. Show that the touched ceiling answer changes and the control does not. Delete the envelope geometry and withhold the result.

**Fence.** Not a new cross-trade rules engine. Don't reuse a dedicated-panel-space result as proof for this case.

## IDEA-244 · The stair and the steel

**GO · geometry fixture** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-244)

**Fight.** Build a synthetic stair with two explicitly identified stringers. Compare declared stringer endpoints to the intended support line in one shared frame. Move one end a known distance outside a stated tolerance.

**Win.** Name the stringer, end, direction, and distance. Rotate the complete assembly and keep the verdict. Remove a support reference and show Not checked, not a snap to the origin.

**Fence.** No stair code determination, connection design, or structural capacity claim.

## IDEA-264 · Four points or it didn't align

**GO · registration receipt** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-264) · [#1558](https://github.com/permitzip/mutinybim/pull/1558)

**Fight.** Use four corresponding, well-spaced control points on a plan and its model. Fit the smallest justified alignment; keep one correction path that catches a bad control point or scale mismatch.

**Win.** Return original units, fit assumptions, per-point residuals and the maximum. Move one control point independently and show a visibly worse residual; don't silently drop it. Test the same alignment on one independently held point.

**Fence.** Reuse PDF linking/calibration. No new parser or claim that an alignment meets a survey tolerance.

## IDEA-285 · The finish schedule from one source

**DESIGN FIRST · one room and one control** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-285) · [#1499](https://github.com/permitzip/mutinybim/pull/1499) · [#904](https://github.com/permitzip/mutinybim/issues/904)

**Fight.** Reuse project-local material records for one room finish. Compare a proposed room-owned value against a neighbouring control room; demonstrate the schedule and intended IFC mapping from that one source.

**Win.** Change the first room's finish only. Its row changes after save/reopen; the neighbouring row and gross slab/thermal boundary stay put. If native ownership or IFC mapping isn't there, identify the missing seam instead of inventing finish slabs.

**Fence.** No second materials catalogue, partition-face rollout, or new storage without settling #904.

## IDEA-393 · The skylight that knows its shaft

**DESIGN FIRST · read the roof** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-393) · [#822](https://github.com/permitzip/mutinybim/issues/822) · [#1685](https://github.com/permitzip/mutinybim/pull/1685)

**Fight.** At fixed skylight and ceiling reference points, read roof surfaces for one opening position on three declared pitches. Cross-check the depth from a hand section.

**Win.** Report the three source elevations and depths. Move to an ambiguous or missing roof surface and show what cannot be chosen. Make a roof cut an explicit follow-on only if upstream ownership is agreed.

**Fence.** Don't claim a native skylight or IFC round trip from a depth report. #1685 concerns unfilled wall and slab openings.

## IDEA-426 · A correction is not demolition

**GO · lineage evidence** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-426) · [#1694](https://github.com/permitzip/mutinybim/pull/1694)

**Fight.** Use one existing wall in a synthetic house. Compare an in-place survey correction with a renovation that retires the old wall and introduces a linked replacement. Try the same review after save/reopen.

**Win.** Return a before/after ledger. The correction retains identity and creates no demolition. Renovation names both identities and the intended link, or returns a precise gap if native storage can't record it.

**Fence.** No new generic event store and no confusing better diff labels with persistent lineage.

## IDEA-9 · The generator deduct alternate

**GO · decision delta** · [Register row](https://5hyycjb77y.github.io/mutinybim-ideas/#idea-9) · [#1531](https://github.com/permitzip/mutinybim/pull/1531) · [#1678](https://github.com/permitzip/mutinybim/pull/1678)

**Fight.** Model one synthetic base scope with one generator and declared standby loads. Compare base versus one deduct alternate, leaving the normal supply and one unrelated scope item unchanged.

**Win.** List what leaves standby, what remains served and which records underpin the diff. Add a missing source control that says Not checked rather than zero. Return one repeatable report from the same declared revision pair.

**Fence.** No estimator, automatic bid pricing, or claim that the electrical system is suitable for installation.
