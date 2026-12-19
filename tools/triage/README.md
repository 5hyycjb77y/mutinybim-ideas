# Ideas triage pilot

## Deterministic preview

Once the workflow is on the default branch, choose **Actions → Ideas triage preview (no AI) → Run workflow**.
Read the summary and pick a small check. Confirm current activity on the linked issue before claiming it.
An empty shelf is a valid result.

The read-only job has a five-minute timeout. Only the collector gets the built-in GitHub token.
There are no model requests, Copilot secrets, scheduled runs, write actions or published files.
The summary is visible to anyone who can see the run.

Within the collector’s eight candidates, each shelf favors mentions of false passes, then
expected and actual results, then numbered steps. Newer timestamps and descending IDs
break ties. These are text clues, not verified reproductions. Up to three cards per shelf
pass through the existing validator. Only the collector supplies source links.

For an offline preview of an existing collector snapshot, use
`python3 tools/triage/deterministic.py DIRECTORY` where DIRECTORY contains the collector’s
`evidence.json`. Run the offline tests with `python3 -m unittest discover -s tools/triage -v`.

## Separate Copilot pilot

The following instructions apply only to the original AI workflow.

Manual-only. Nothing goes to GitHub Issues or the published register.
The Actions summary is advisory. It never asserts a deployment or a fresh runtime reproduction.

1. In this personal repository, add a fine-grained PAT from an eligible Copilot account as the repository Actions secret `COPILOT_GITHUB_TOKEN`, with only the Copilot Requests account read grant. Do not paste a token in a chat, issue, commit, or workflow file.
2. In GitHub Copilot billing, verify that overage is disabled if you require zero incremental spend. The workflow does not change your account budget.
3. Once the workflow is registered on the default branch, run **Ideas triage preview** from Actions, on the trusted pilot revision. It is not scheduled. Read the run summary and inspect actual inference usage before considering a schedule.
4. The source workflow is compiled with GitHub's `gh-aw` v1.4.8: `gh aw compile .github/workflows/ideas-triage-preview.md --strict`. Run tests with `python3 -m unittest discover -s tools/triage -v`.

The collector samples the recent public queue and open register claims. It excludes assigned or explicitly claimed work, follows explicit replacement and merge links, and ignores an update timestamp alone. The bounded snapshot does not prove nobody is working on a candidate; older and unlinked work needs a human check. Overlapping work known from the dry run is excluded pending review. The agent can only rank or omit supplied cards and supply a bounded explanation and next step. The validator inserts links from the allowlisted source, not from model output. Staged safe outputs confer no GitHub write permission. Turn and main-agent inference caps are both five; no automatic trigger, write token, Pages deployment, or public JSON output is configured.
