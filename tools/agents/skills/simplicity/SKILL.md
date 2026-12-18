---
name: simplicity
description: Use when the user says 'simplicity', asks why something can't be simpler, wants a plan, design, or change pared down, or reviews one for complexity it doesn't need.
---

# Simplicity

Aim every plan, design, and change at the smallest thing that solves the core
case. This applies to what gets built as much as to how.

## Stop where returns diminish

Picture features rising with complexity along a logarithmic growth curve. The
first features cost only a little complexity, then each one after costs more.
Aim for the knee of that curve, where it starts to flatten, and be skeptical
of keeping features past it in scope.

Radical simplicity goes further and questions features before the knee too.
Reserve it for when the user asks.

## Hold to the appetite

The appetite is how much complexity the work is worth. When none is stated,
assume the smallest that handles the core case.

Raise it only when you learn the core case itself is harder than expected. A
hard edge case is a reason to cut the case, not to grow the appetite.

## Ask "why can't we just…?"

Before evaluating the solution, start from the core cases and known
constraints. Use the pitch if there is one. What do you expect to be
straightforward? What would be hard in any viable implementation? Where the
solution is more complex than you expected, name a simpler alternative and ask
what rules it out. Keep the extra complexity only if you can name the
requirement or constraint it serves. Hypotheticals don't count.

## Fail loudly outside the appetite

Make cases outside the appetite fail loudly with their own error instead of
supporting them halfway. In a project with a spec, record them as limits.

## Use fewer moving parts

Fewer concepts, options, and moving parts make a change easier to review, test,
and undo. Offer one way to do each thing. Avoid small one-time-use helpers, and
wait for a second case to exist before generalizing.

## Simplicity in code

Before reading the code, run any static analysis tools available for its
language that surface structural bloat (such as complexity, dead code,
duplication, or dependency checks).

- **Subtract before you add:** remove dead code, redundant checks, and unused
  options first, then build on the smaller base.

- **Skip overdefensive checks:** don't re-validate invariants already asserted
  upstream, or guard paths that already produce acceptable errors downstream.

- **Make the change easy, then make the easy change:** refactor the code a new
  requirement touches until the requirement fits as if it had been there from
  the start, then add it. Redesign, don't bolt it on. Carry the
  change through types, docs, and tests.

- **Leave unrelated code alone:** refactor freely where the requirement lands,
  but make no drive-by refactors, renames, or reformatting elsewhere.

- **You aren't gonna need it (YAGNI):** add no parsers, options, or interfaces
  for cases that don't exist yet, like a plug-in interface with one
  implementation.

- **Cut low-value tests:** drop tests that duplicate coverage or add
  maintenance cost without meaningfully protecting behavior.

- **Don't turn measures into targets (Goodhart's law):** complexity scores and
  reports of unused or duplicated code show where to look, not necessarily what
  to fix. Judge what they flag on its merits. Like test coverage, past the knee
  they cost more to lower than they gain.

## Flag only unneeded complexity

When reviewing a change, look for simplifications that result in net less code
or fewer moving parts. For each finding, name the simpler alternative and what
it gives up. Leave complexity that serves a stated requirement alone, and skip
style. There may be nothing worth cutting; if so, say so instead of inventing
churn.
