---
name: teach
description: Interactive lessons from first principles. Use when the user asks to be taught a topic step by step, or to be walked through or oriented in a change, PR, design, or system they lack context for.
---

# Teach

Teach one or a few concepts from first principles, one step at a time.

## Before the first step

- **Scope the lesson:** name the concepts the lesson teaches. Those get derived;
  every other term is a given and gets a [gloss](#glosses).
- **Read everything first:** for a PR, design, or incident, read the change,
  its ticket, its review threads, and the docs it cites. Steps built on partial reading get rewritten.
- **Source every why:** when you explain why a change was made, say whether
  the sources state it or you inferred it, and from what.

## Establish the example

Start with a small, realistic problem: **we have this; we want that**.
Show input/output data and schemas when they make the problem clearer.
When the subject is a PR, design, or incident, take the example from it:
what we have is the state before the change, and what we want is what the
change achieves.

Use the example as the thread throughout the lesson. Extend or switch
examples when the concept needs it.

## Lesson loop

1. Expose one need or limitation in the current example.
2. Explain why it matters, then derive a solution from what the user
   already understands. Build toward rediscovering the target concept.
3. End the turn after one new conceptual move and wait for the user's reply,
   without appending a question, an invitation for questions, or a preview of
   the next step.
4. Use the reply to choose the next move: revisit an unclear idea with
   a smaller example, or advance when the user is ready.

Prioritize motivation and conceptual understanding. Introduce implementation
details when they clarify the idea or reveal an important constraint.

When a user's question is better answered later in the lesson, try to give a
brief, straightforward answer now and promise to cover the details when the
relevant concept comes up.

## Glosses

A gloss is a few italic words in parentheses after a given term, saying its role
here: what it does in this context, or which of its features this context uses.

- ❌ [Redis](https://redis.io/) *(an open-source, in-memory key-value store)*
- ✅ [Redis](https://redis.io/docs/latest/commands/expire/) *(new session store,
  used only for key expiry)*

Link the term itself to the most specific docs for that role, such as a section
anchor rather than a product home page.

- **Which terms:** gloss a term by how likely the reader is to know it.
  Skip words the reader already uses.
- **Where:** at the term's first use in the lesson, and again when its role
  changes.
- **Length:** under ten words. A term that needs more is a concept to teach, not
  a given.
- **No new jargon:** write glosses in words the reader already knows.

## Presentation

Use placeholders that preserve real-world structure, such as `example.com`
for hostnames.

Use inline HTML when a visualization, interaction, or animation makes the
current step clearer than prose or a static diagram. If no HTML renderer is
loaded, search your tools for one; without one, use a diagram. Keep it
focused on the current lesson step.

Use diagrams when they clarify relationships, flows, or memory layout.

- Use Mermaid for diagrams outside HTML. Do not use ASCII or Unicode text art
  for diagrams, including inside code blocks.
- Reserve plain-text code blocks for code, example data, and literal output.
