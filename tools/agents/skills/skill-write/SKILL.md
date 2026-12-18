---
name: skill-write
description: Author and organize agent skills. Use when creating, editing, splitting, merging, or renaming a skill or its supporting files.
---

# Write a skill

A skill is read by two audiences: the agent deciding whether to load it, and a
human maintaining it. Write for both: an accurate trigger for the agent, and a
body a person can scan without their eyes glazing over.

## Skill or reference

Not everything an agent needs to know belongs in a skill:

- **Skill:** a procedural workflow or tool-backed capability you invoke
  directly, or that other workflows call, like `shape`, `simplicity`, or `spec`.
- **Reference:** horizontal knowledge, preferences, style guides, or ambient
  guardrails, such as identity, stack defaults, writing style, or org/project
  wiki notes. Keep these as plain Markdown files indexed from `AGENTS.md`; if
  you later want to invoke one directly, add a thin skill that points to the
  reference.

## Naming and layout

- **Group by prefix:** give related skills a shared prefix when there are several
  in one domain (`pr-`, `skill-`). Name each after the word you'd
  actually type to ask for it.
- **Generic first, specific on top:** keep skills generic and portable. Layer
  host- or company-specific conventions in a reference file indexed from
  `AGENTS.md`, or in a thin skill when it's a runnable procedure layered on a
  generic one like `pr-create`.
- **Own skill or reference file:** give a workflow its own skill when the user
  invokes it directly or several workflows run it; otherwise keep it as a
  reference file inside the one skill that uses it. Put a skill's supporting
  material in its `references/` directory (like `spec`), and prefer keeping
  steps in `SKILL.md`, where they're followed more reliably than in a reference
  file.
- **Files:** follow the [Agent Skills spec](https://agentskills.io/specification):
  `<name>/SKILL.md`, plus `references/` for docs the agent reads, `assets/` for
  templates and other files it uses in output, and `scripts/` for code it runs.
- **Scripts:** write standard-library Python that runs on the system `python3`
  (3.9 on macOS). Check it with `ruff` and `basedpyright` at their defaults, as the
  editor does; if a fix needs a newer Python, rewrite the code instead.

## Description

Open with what the skill does, then list the distinct cases that should load
it: `Use when <case>, <case>, or <case>.` Give each case once; synonyms for the
same case add load without adding reach. Don't summarize the body.

Name triggers in the words the user says or types, like `Use when the user says
'shape'…`, plus any activity moments where it applies on its own. Other skills
[load it by name](#loading-other-skills), not by matching its description.

## Body

- **Only what changes behavior:** cut instructions the agent would follow anyway.
- **Capabilities, not products:** name what the agent needs ("inline HTML", "the
  question tool") and what to do without it, not the product or tool that
  provides it. Products should document their own tools.
- **Rules of engagement:** a skill that acts on its own states what the
  request authorizes, when to ask, and how it ends.
- **Steps as orders:** write a step as an order tied to a moment, like "Before
  reading the code, run…", not a condition the agent can decide doesn't apply.
  Put it before any principles, or it reads as one more.

## Warm cache

Keep a short local copy of linked material only when the agent will need it
often and looking it up is expensive; then the skill acts as a warm cache for
what matters most to its task.

Spend the skill's words on what no lookup would turn up: unwritten conventions,
the reasons behind choices, and gotchas the docs don't mention.

## Loading other skills

Point to another skill by name and purpose, as in "load the `spec` skill to
record it". It works wherever the skills are installed, and costs nothing until
it's followed. When only one part of a skill is needed, name the section too,
as in "load the `spec` skill and follow its Behavior informs tests section".

## Verify

After renaming or removing a skill, search every skill for its old name and
update the references.

Check that every relative link and `#anchor` pointing into a skill you changed
still resolves by running [check-links.py](scripts/check-links.py).
