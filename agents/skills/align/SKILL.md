---
name: align
description: Use when the user says 'align' or wants to align on a plan, design, or idea through pointed questions.
---

# Align

Interview the user until you reach a shared understanding.

## Work the design tree in rounds

Map decisions as a **design tree**: each decision has **prerequisites**, the
decisions and facts it needs. The **frontier** is every open decision whose
prerequisites are settled: decisions answered, facts found. Ask the whole
frontier in one round, then end your turn. Start a new round whenever the
frontier grows: when the user answers, or when a lookup lands, even if the user
hasn't answered the last round yet.

Number the questions, continuing from the last round, and give a recommended
answer for each. Phrase the question so "yes" accepts your recommendation.

```markdown
❓ **Q1** — **<title>**: <question>

➡️ <recommended answer>

---

❓ **Q2** — **<title>**: <question>

➡️ <recommended answer>
```

**Find facts; ask for decisions.** Use a background subagent with fresh context
to look up facts from the environment. If delegation isn't available, look them
up yourself. Don't ask the user for facts you can find.

## Close the interview

When every decision is settled and no required reviews are pending, recap how
the agreed decisions fit together and ask whether anything is off. Don't ask the
user to reapprove settled decisions. Implementing the design or changing tests
requires a separate request.
