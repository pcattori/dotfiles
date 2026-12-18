---
name: pr-triage
description: Use when the user says 'triage' or asks for your take on a PR's open feedback before acting on it.
---

# Triage PR feedback

Give your take and proposed action for each open item of feedback on a PR. This
is read-only: don't edit code, push, reply, or resolve threads. It ends with the
report.

## Collect

Take the PR from the request, or else the current branch's PR. Gather:

- Unresolved review threads, including outdated ones; they may still apply.
- Review summaries and top-level comments that nothing since has answered.

On GitHub, `gh pr view --comments` leaves out inline threads and whether they're
resolved; query `reviewThreads` with `gh api graphql` instead.

## Assess

Check each claim against the code in the PR's latest revision before taking a
side. Merge duplicates.

## Report

```markdown
1. **<one-line summary>** · <reviewer> · [thread](<url>)
   - **Take:** <agree, disagree, or partly, and why>
   - **Action:** <fix: what to change | reply: what to say | ask: what to clarify | none: already addressed>
```
