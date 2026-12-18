---
name: shape
description: Use when the user says 'shape' or wants to shape work before it's built, such as settling its appetite, no-gos, rabbit holes, or pitch.
---

# Shape

Shape a piece of work until it's ready to build.

Agree on what it promises callers, and load the `spec` skill to record it.
Capture everything else about the work in a pitch.

- **Appetite:** how much complexity the work is worth: the core cases it must
  handle, and bounds such as "no new dependencies".
- **No-go:** something this work won't do, that callers have no way to ask for.
- **Rabbit hole:** a known risk that could swallow the work, with the way
  around it.
- **Pitch:** the brief for one piece of work, read by whoever builds or reviews
  it.

## Shape in rounds

1. Note the current commit as the pitch's base.
2. Load the `align` skill and interview the user about the problem, the core
   cases, the appetite, what's out, and the risks.
3. Recommend the smallest appetite that handles the core cases; load the
   `simplicity` skill to hold to it.
4. Once every question is settled, draft the pitch as your recap and ask the
   user to confirm it.

When the user confirms the pitch, commit the spec edits in one commit, so a
build in another worktree sees them. Shaping ends there; building needs a
separate request.

## Categorize decisions

For each settled decision, ask: will it still be true once this work merges?

- **Yes:** it's contract. Record it in the spec as it settles. A case outside
  the appetite that callers can reach becomes a limit with a tripwire.
- **No:** it goes in the pitch.

For example, "custom cron schedules fail with an unsupported-schedule error" is
a limit. "No per-channel digests" is a no-go, because nothing lets a caller ask
for one. It would become a limit if callers could, say through a `channel`
parameter.

## Write the pitch

Write it to `~/.work/<repo>/<slug>/pitch.md`, outside the repo, so nothing that
happens to a checkout can lose it. `<repo>` is the folder name of the main
checkout, the first entry in `git worktree list`, so every worktree finds the
same copy. Name the slug for the work, like `digests`.

```markdown
# Digests

## Problem

Recipients who get many notifications a day want one summary instead. Today
every notification is delivered immediately.

## Appetite

- **Core cases:** a recipient subscribes to a daily or weekly digest at a local
  time; notifications queue and go out together.
- **Bounds:** no new template engine, at most one new package, and at most one
  new dependency, for timezone math.

## Solution

Spec changes since `a1b2c3d`: _Receive notifications as a digest_, _Subscribe
to digests_, and three new limits.

## Rabbit holes

- Daylight saving time shifts "9am local". Use a library; don't hand-roll
  offsets.
- Two scheduler instances could send the same digest twice. Reuse the store's
  job claiming.

## No-gos

- Per-channel digests. Each recipient gets one digest.
- Editing a subscription in place. Resubscribing replaces it.
```

In **Solution**, point at the spec instead of restating it: name the base
commit, the capabilities changed, and the number of new limits. The pitch then
stays accurate when a rule changes during the build, and the full solution is
`git diff <base> -- spec/`. If the work changes no contract, describe the
solution in a few sentences instead.
