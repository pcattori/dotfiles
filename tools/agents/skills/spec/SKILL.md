---
name: spec
description: Use when the user says 'spec', before any edit to spec/*.md, when refining domain terminology, developing or reviewing a behavioral specification, deciding on a limit or tripwire, changing terminology or behavior while prototyping, or implementing against an existing spec.
---

# Spec

Actively refine the domain's language and behavior as you design, prototype, and
implement. Record terms in `spec/glossary.md`, capabilities, rules, and examples
in `spec/behavior.md`, and temporary limits in `spec/limits.md`. The spec
describes the project, not the work in progress: leave out anything that won't
still be true once that work merges.

- **Term:** a domain concept with a canonical name and precise meaning.
- **Capability:** a coherent thing a caller can accomplish.
- **Rule:** a guarantee or constraint within a capability.
- **Example:** concrete preconditions, an action, and its expected outcome.
- **Limit:** a deliberate, temporary gap between the intended contract and what's
  built.
- **Tripwire:** a caller-visible limit that fails loudly with its own error,
  instead of half-handling the case.

## Agree on meaning before editing

Ask before introducing or changing meaning the user hasn't agreed to. Don't
infer agreement from terminology the user happens to use, from code, or from
approval to implement. Typos, formatting, and link fixes that preserve meaning
don't need separate approval.

During implementation, treat the agreed spec as the baseline. If you need to
depart from it, explain the mismatch, why the departure is needed, and what
would change. Ask before changing the spec or implementing the departure. Use
the [review format](#review-proposed-changes) when proposing exact edits.

If you can't ask the user, as a subagent or delegate, don't edit the spec.
Return proposed edits in the [review format](#review-proposed-changes) using
Markdown diffs so they can be presented to the user.

## Record decisions during design

Read the existing spec at the start of design. Use it to challenge assumptions
and identify terms or rules worth recording. Don't prefill the glossary from a
repo scan.

Record settled decisions promptly. For glossary entries, agree on both the name
and meaning. Don't ask again to approve the exact wording or add unstated
defaults, edge cases, or guarantees. Leave open choices in chat. In the same
reply, [show what you recorded](#show-recorded-changes) before asking the next
open question.

## Keep the spec current

Before acting on prototype or
implementation feedback, check the relevant glossary entries and behavior rules.
Surface proposed spec changes in the same turn: is “Surprises” a canonical
rename or just a screen label? Call out behavior changes separately. Leave
styling, copy, and prototype shortcuts out unless they change the contract.

You can try an unsettled change in a prototype, but flag the mismatch and
resolve it before implementing the affected behavior for real.

## Refine the model

- **Clarify terminology**

  Flag conflicts with the glossary immediately and propose precise terms when
  language is vague or overloaded. For example: “The glossary distinguishes
  Customer from User. Which do you mean by ‘account’?”

- **Discuss concrete scenarios**

  When domain relationships are being discussed, stress-test them with specific
  scenarios. Invent edge cases that force the user to be precise about the
  boundaries between concepts. For example: "Can part of an order line's quantity
  be cancelled? If so, is cancellation a state of the line, or do we need a
  distinct Cancellation concept?"

- **Cross-reference with code**

  When the user states how something works, check whether the code agrees. Surface
  contradictions: "Your code cancels entire Orders, but you just said partial
  cancellation is possible. Which is right?" Resolve the intended contract with
  the user; current behavior is evidence, not automatically the authority.

- **Apply approved renames throughout the spec**

  An approved canonical rename applies throughout the spec. Search for the old
  term and update every reference to that concept except intentional `_Avoid_`
  entries; ask separately only if meaning or behavior changes.

## Show recorded changes

Show each recorded edit as a diff, following [Diffs](references/diff.md). This
reports an edit already made, not a request for approval.

## Review proposed changes

Show proposed edits together as diffs, following [Diffs](references/diff.md),
so the user can approve them by number.

Add **Why** after the diffs, by edit number, only for an existing behavior edit
that needs a sentence of context. Keep labels and **Why** out of the proposed
file text. Put requirements in the proposed rule or example, not in **Why**.

## Write the spec

Use `spec/` at the package root in a multi-package monorepo, or the repository
root otherwise. Read any existing spec before proposing changes. Create each
file only when there's an agreed decision to record.

### Glossary

In `spec/glossary.md`, define context-specific concepts in one or two sentences.
Choose one canonical name and list competing names under `_Avoid_`.

Entries should capture the agreed **domain schema**: the attributes and
relationships that define a concept, including which are required or optional
when that's been decided. Use domain terms, not database or language types.
Put rules about what users can do and how the app responds in Behavior.

```markdown
# Glossary

**Event**: A gift-giving occasion with a required name and date, an optional
description, and a guest list that distinguishes invited guests from those
who've accepted.
_Avoid_: Gathering
```

### Behavior

In `spec/behavior.md`, give each capability a heading named for a caller goal,
not an implementation component. Order capabilities from the simplest useful
behavior to richer cases and interactions as prerequisites allow.

Give each independent rule its own bold bullet, with supporting examples
indented beneath it. Start with a simple example, then boundaries. Keep
rejections beside the rules they enforce.

```markdown
# Behavior

## Place an order

- **Placing an order requires at least one order line.**

  Placing an order with no lines fails with an empty-order error.
```

### Limits

In `spec/limits.md`, record each decision to defer or stub something for now.
Behavior describes the contract you intend to keep. Limits describe where the
current build deliberately falls short of it. A restriction you never expect to
lift is a behavior rule, not a limit.

Give each limit its own bold bullet. Make caller-visible limits tripwires, with
an example showing the error, as you would for a rule. Internal stubs need none.
When a clear condition lifts the limit, end with an `_Until:_` line naming it.
Otherwise, leave it out.

```markdown
# Limits

- **Only card payments are supported.**

  Placing an order paid by invoice fails with an unsupported-payment-method
  error.

  _Until:_ invoicing is available.

- **Tax calculation is stubbed.**

  Every order is taxed at 0%.

  _Until:_ the tax service is integrated.
```

When a limit lifts, remove its entry and propose the behavior rules that replace
it.

## Implementation

When implementing against a spec, read [Implement the spec](references/implement.md)
for how the glossary maps to domain types and schemas, how behavior and limits
map to tests, and where bug fixes go.
