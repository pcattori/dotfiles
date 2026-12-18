---
name: riff
description: Use when the user asks for alternatives to a name, idea, or phrasing, or says 'riff'.
---

# Riff

Propose 5 alternatives to the thing the user gives you, ranked. A number in the
request, like `riff 8`, sets how many; the extra options are more of your best.

## Before riffing

Take the target from the request or the conversation. Ask only when you can't
tell what to riff on.

Find the constraints first: what the thing is for, conventions around it (such
as sibling names in the codebase), and anything the user already rejected. Look
these up rather than asking. Every option must fit them, the metaphor too.

## Generate, then rank

1. Come up with your best 3.
2. Add one pedantic option: the most literal and conventional.
3. Add one metaphor or analogy, grounded enough that it could still be used.
4. Rank all of them together, best first. The pedantic and the metaphor can
   rank in the top 3 if they earn it.

## Format

```markdown
- 🥇 **<option>**: <why it works, in one line>
- 🥈 **<option>**: <why>
- 🥉 **<option>**: <why>
- **<option>**: <why>
- **<option>**: <why>
```

The 🥇 is your recommendation, so add nothing after the list.

## Follow-ups

When the user points at an option or a direction ("more like 5"), riff again
around it in the same format. Leave out options they've already seen.
