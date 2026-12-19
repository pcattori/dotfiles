---
name: pr-plan
description: Plan work as a sequence of landable PRs and reviewable commits before writing code. Use when the user says 'pr-plan', wants to break work into commits or stacked PRs ahead of time, or asks to plan reviewable increments before implementing.
---

# Plan PRs and commits

Break work into landable PRs and atomically reviewable commits before writing
code, so handoffs are small and predictable.

Before slicing, read the relevant code (and any pitch or spec diff) so
boundaries reflect how the codebase actually fits together. If the scope or
contract isn't settled yet, surface open questions first—or load `align` to
settle them before planning.

Planning ends with an agreed breakdown; implementing requires a separate
request.

## Slice into PRs and commits

- **PRs are landable chunks:** group commits into one PR, or a sequence or
  stack of PRs where each PR is coherent, passes checks, and leaves the
  codebase healthy on its own. Each PR should be worth landing even if no
  subsequent PR lands. Avoid splitting so finely that a PR lands unused or
  half-wired code without a clear reason. If an indivisible change is too
  large to review in one PR, consider smaller PRs into a shared feature branch
  that lands as a whole. State whether each PR bases on the target branch or
  stacks on an earlier PR.
- **Commits are reviewable steps:** each commit ships one incremental change a
  reviewer can hold in mind—neither trivial churn nor one mega commit. Load the
  `branch-retell` skill and follow its
  [Plan the story](../branch-retell/SKILL.md#plan-the-story) section for commit
  boundaries, ordering, and granularity.

## Present the plan

```markdown
### PR 1: <title> (base: `main`)

<One sentence on why this PR is a clean landable unit.>

1. **<commit title>** — <what changes, key files or modules, and how it's verified>
2. **<commit title>** — <what changes, key files or modules, and how it's verified>

### PR 2: <title> (base: PR 1)

<One sentence on why this PR lands separately.>

1. **<commit title>** — <what changes, key files or modules, and how it's verified>
```

- **Note real tradeoffs:** call out ordering constraints or alternative splits
  when there is a genuine choice.
- **Treat later PRs as tentative:** flag where later slices depend on earlier
  interfaces or review feedback—if an earlier PR shifts, revise the remaining
  plan before building the next PR.
- **Confirm before building:** end by asking whether the PR boundaries and
  commit order look right.
