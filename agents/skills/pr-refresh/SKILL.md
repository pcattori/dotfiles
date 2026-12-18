---
name: pr-refresh
description: Bring an open PR up to date with its target branch. Use when asked to refresh, rebase, or modernize a PR, or resolve its merge conflicts.
---

# Refresh a PR

Update the idea, not just the branch. Check that the PR still belongs, rebase
it, and retell its commits when no other human has reviewed them yet.

## Authority

The request authorizes rebasing the PR's source branch onto the latest target
branch, retelling pushed commits when no other human has reviewed, commented, or
pushed to it, and pushing with `--force-with-lease` against the recorded
pre-rebase head SHA only.

- **Never merge:** follow
  [pr-tend's no-merging rules](../pr-tend/SKILL.md#no-merging).
- **Stay on the branch:** never close, retarget, or post unasked PR comments.
- **Use a disposable worktree** if the active checkout is dirty or in use.

## Check intent and drift

Before rebasing, fetch the target branch and PR head, record the pre-rebase head
SHA, and read the PR's goal, reviews, comments, and full diff (`gh` for GitHub,
`glab` for GitLab).

Inspect target-branch commits and relevant merged or open PRs since divergence
for conceptual conflicts:

- Did another change already solve or replace the problem?
- Did APIs, types, schemas, or ownership boundaries change?
- Was the touched code deleted, moved, or intentionally simplified?
- Would landing this restore old behavior or create two ways to do the same
  thing?

## Decide

Choose a disposition before rewriting or pushing:

- **Refresh:** goal and shape still fit. Continue to
  [Rebase, retell, and push](#rebase-retell-and-push).
- **Rework:** goal still holds, but a mechanical rebase keeps the wrong design.
  Explain the smallest rewrite and stop unless rework was asked.
- **Close:** superseded, obsolete, or not worth the cost. Cite concrete evidence
  and stop.

## Rebase, retell, and push

1. **Rebase and inspect:** rebase onto the fetched target branch, resolving
   conflicts to preserve intent and newer invariants (reassess if a conflict
   exposes an architecture clash). Inspect `git range-diff` against the
   pre-rebase commits and the final diff against the new target branch.
2. **Retell if unreviewed:** if no other human has commented, reviewed, or
   pushed commits (bots, CI, and the author's own replies don't count) and the
   history has fixup or review-response commits, load
   [branch-retell](../branch-retell/SKILL.md) with the fetched target branch as
   `BASE` and the rebased tip as `ORIGINAL`. Skip if the history is already
   clean or the caller asked to rebase only.
3. **Run checks:** run focused local checks for the affected code and any
   conflict resolutions.
4. **Push safely:** push with `--force-with-lease=<branch>:<pre-rebase-sha>`.

## Report

Lead with `Refresh`, `Rework`, or `Close` and the reason. Include the PR link,
pre-rebase and new head SHAs, meaningful target-branch drift, whether commits
were retold (or why not), check results, and any remaining decisions or
unverified gaps.
