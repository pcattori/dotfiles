---
name: retro
description: Use when the user asks for a session retro or wants to know whether their skills were used and helped.
---

# Retro

Review what would make the next session go better. Recommend changes; don't
make them.

Read the session transcript and tool results when available. Default to the
current session up to the retro request, and note any gaps in the record.

## What to check

1. **Navigation:** Where did the agent get lost or miss a related file? Suggest
   a pointer to the source of truth.
2. **Automated checks:** What mistake or concrete risk could a test, linter, or
   type check catch? Check existing commands and CI before proposing a new
   check; the right one may already exist but not run.
3. **Coding standards:** What judgment call did review miss? Clarify the
   review guidance. Enforce mechanical rules with automated checks instead.
4. **Always-loaded instructions:** What in a bulky `AGENTS.md` or equivalent
   belongs in a targeted doc, skill, or check?
5. **Tool economy:** Which repeated calls, broad searches, or oversized outputs
   could be replaced with a narrower call?
6. **No-op instructions:** What guidance can go because removing it wouldn't
   change a decision?
7. **Information access:** What evidence did the agent need but couldn't get?
   Suggest the narrowest way to make it available.
8. **Skills:** Which skills didn't help when used, and which available skills
   went unused but could have helped? Name the guidance that fell short or
   the decision it might have changed.

## Report

Rank the material findings by impact. Cite the turn or tool result, say what
happened, and recommend the smallest useful change. Mention successes only
when they show what to keep or repeat. Skip checks with nothing to report.
