# Decisions

Log each decision as you make it, while you still know why, so someone catching
up later can see what was decided and overturn it. The log is
`~/.work/<repo>/<slug>/decisions.jsonl`, beside the work's pitch.

Add rows with [decisions.py](../scripts/decisions.py) and never edit them; to
undo a decision, log a row that supersedes it.

## What to log

Log the decisions a reviewer might want to overturn, including suggestions you
declined and work you deferred. Rank each by what it affects, placing anything
else in the tier with the same reach:

| Priority | Affects                                   |
| -------- | ----------------------------------------- |
| P0       | the spec: terms, rules, and limits        |
| P1       | the public API and dependencies           |
| P2       | module boundaries and internal interfaces |
| P3       | internals                                 |

## Write a row

Write for someone who hasn't read the code.

| Field        | Contents                                                                                                                 |
| ------------ | ------------------------------------------------------------------------------------------------------------------------ |
| `priority`   | `P0` to `P3`                                                                                                             |
| `status`     | `accepted` if it's in the work, `declined` for a suggestion you didn't take, `deferred` for later                        |
| `raised_by`  | who raised it: `Implementer`, or the reviewer with any focus, like `Sol (simplicity)`                                    |
| `title`      | 8 words or fewer                                                                                                         |
| `summary`    | what was decided, in one or two sentences                                                                                |
| `motivation` | why                                                                                                                      |
| `proposal`   | a question that "yes" answers by keeping the decision as it is                                                           |
| `evidence`   | optional: references such as `file:line` or a test name; no commit SHAs, since the branch may be rewritten before review |
| `supersedes` | optional: the id of the row this one replaces                                                                            |

The script adds the id and timestamp, and rejects a malformed row:

```sh
python3 scripts/decisions.py ~/.work/notify/digests/decisions.jsonl <<'EOF'
{"priority": "P0", "status": "accepted", "raised_by": ["Implementer"],
 "title": "Late arrivals wait for the next digest",
 "summary": "A notification that arrives while a digest is going out waits for the next one.",
 "motivation": "It's the simplest rule that can never send a notification twice.",
 "proposal": "Keep late arrivals for the next digest?",
 "evidence": ["spec/behavior.md:41"]}
EOF
```
