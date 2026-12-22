# MutinyBIM ideas

A browsable register of ideas for [MutinyBIM](https://github.com/permitzip/mutinybim), judged by what modelling a real fire hall (Station 9) and a made-up one (Station 0) showed. Filter by discipline channel, size, status and whether someone has taken it; each idea has a small first step.

Browse it: https://5hyycjb77y.github.io/mutinybim-ideas/

Link one idea with `#idea-<number>`, ideas without a known claim or reviewed route with `#free`, starter-sized ideas with `#starter`, physical security with `#physical-security`, or a channel such as `#electrical`.

## Picking up an idea

1. Open the idea and press **Claim this idea**. That opens an issue here titled `Claim IDEA-123`. A claim with no PR lapses after 14 days without activity.
2. Write **IDEA-123** in your upstream PR description. The page finds PRs, issues and fork branches named `mike-123` on its own, so the claim issue is optional once a PR is open.

Each idea row shows what was found on GitHub: *in PR*, *built, queued*, *claimed*, *landed* or *starter issue*. A landed PR means something merged that mentions the idea, not that the idea is finished. Reviewed entries show separate **Implementation**, **Assignment** and **Next step** fields. Review and claims dates are separate; no claim seen does not guarantee availability.

Use [Repo links](https://5hyycjb77y.github.io/mutinybim-ideas/#repo-links) or [Colab notebooks](https://5hyycjb77y.github.io/mutinybim-ideas/#colab) to browse the curated source links. Each expanded idea shows what its pinned references cover. Keep these in `repo-links.js`, separate from the generated register, implementation notes, and claims. A related source or prototype does not mean the idea shipped.

Pick a lane: [First-PR board — ten small wins](STARTER-BOARD.md) or [Tokenmaxxing? Ten boss fights](BOSS-FIGHTS.md). Both cover all ten disciplines with pinned source links, a runnable first step and explicit controls. The boards are also available as [starter-board](https://5hyycjb77y.github.io/mutinybim-ideas/starter-board.html) and [boss-fights](https://5hyycjb77y.github.io/mutinybim-ideas/boss-fights.html) pages. Claims are a snapshot, not a reservation: check upstream before starting.

This repo holds the built page and a small review overlay (`editorial.js`). Keep editorial updates in the overlay so the generated idea data and claim history stay intact. It is regenerated from the register and pushed when the register changes, so please don't send pull requests against `index.html`; open an issue or bring ideas to the upstream repo's discussions instead.
