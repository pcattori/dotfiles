#!/usr/bin/env python3
"""Render edits as numbered diff cards sorted by file, as HTML or Markdown.

Reads a JSON array of edits on stdin, in display order:

  [{"file": "/abs/path/spec/limits.md",
    "label": "Private key storage",
    "old": "exact old text, or empty for an addition",
    "new": "exact new text, or empty for a deletion",
    "check": "new"}]

"check" is optional: "new" requires the new text to appear in the file, for
edits already made; "old" requires the old text to appear, for proposed edits.
An empty side always passes. If any check fails, nothing is written.

Usage: diff.py [--start N] [--out FILE] [--format html|md] < edits.json

Edits are numbered S1, S2, … from --start (default 1). Each card is titled
"<Kind> › <label>", with the kind taken from the spec file name, and names
the project that holds the spec directory. Markdown output links it to the file.
Exits 1 and names each failing edit when a check fails.
"""

from __future__ import annotations

import argparse
import difflib
import html
import json
import os
import re
import subprocess
import sys
from typing import NamedTuple, cast

e = html.escape

Edit = dict[str, str]
Row = tuple[str, str]  # (" " | "-" | "+", line)


class Card(NamedTuple):
    num: str
    kind: str | None  # from the spec file name
    label: str
    rows: list[Row]
    project: str
    path: str


Seg = tuple[str, list[str], list[str]]  # ("eq" | "chg", old tokens, new tokens)

KINDS = {"glossary.md": "Glossary", "behavior.md": "Behavior", "limits.md": "Limit"}

# Words and whitespace are separate tokens; so are , . ; so "checks" and
# "checks," still match.
TOKEN = re.compile(r"\n|[^\S\n]+|[^\s,.;]+|[,.;]")

CSS = """<style>
  .patch .row { display: grid; grid-template-columns: 1.3em minmax(0, 1fr); padding: 0 10px; background: var(--code-background); font: 13px/1.65 var(--font-mono, monospace); }
  .patch .row:first-child, .patch .remove + .add { padding-top: 7px; }
  .patch .row:last-child, .patch .remove:has(+ .add) { padding-bottom: 7px; }
  .patch .row code { font: inherit; white-space: pre-wrap; overflow-wrap: anywhere; }
  .patch .add, .patch ins { --tone: var(--success); }
  .patch .remove, .patch del { --tone: var(--destructive); }
  .patch .add, .patch .remove { background: color-mix(in srgb, var(--tone) 11%, var(--code-background)); }
  .patch .sign { color: var(--tone, var(--muted-foreground, var(--foreground))); font-weight: 700; }
  .patch ins, .patch del { background: color-mix(in srgb, var(--tone) 31%, transparent); border-radius: 2px; text-decoration: none; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
  .edit { margin: 0 0 14px; border: 1px solid var(--border); border-radius: var(--radius); overflow: hidden; }
  .edit-label { display: flex; align-items: center; gap: 10px; padding: 7px 12px; background: var(--muted); border-bottom: 1px solid var(--border); font-size: 13px; font-weight: 600; }
  .kind { color: var(--muted-foreground); font-weight: 500; }
  .sep { margin: 0 6px; color: var(--muted-foreground); font-weight: 400; }
  .project { margin-inline-start: auto; font: 500 12px var(--font-mono, monospace); color: var(--muted-foreground); white-space: nowrap; }
  .num { display: inline-grid; place-items: center; min-width: 22px; height: 22px; padding: 0 6px; box-sizing: border-box; border-radius: 11px; background: var(--foreground); color: var(--background); font: 600 12px/1 var(--font-sans); }
</style>"""


def line_rows(old: str, new: str) -> list[Row]:
    """Tag each line ' ' (unchanged), '-' (removed), or '+' (added)."""
    a = old.split("\n") if old else []
    b = new.split("\n") if new else []
    rows: list[Row] = []
    matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            rows += [(" ", t) for t in a[i1:i2]]
        else:
            rows += [("-", t) for t in a[i1:i2]] + [("+", t) for t in b[j1:j2]]
    return rows


def word_sides(old: str, new: str) -> tuple[list[str], list[str]]:
    """Return HTML rows for each side, with changed words wrapped in del/ins."""
    a, b = TOKEN.findall(old), TOKEN.findall(new)
    matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
    segs: list[Seg] = [
        ("eq" if op == "equal" else "chg", a[i1:i2], b[j1:j2])
        for op, i1, i2, j1, j2 in matcher.get_opcodes()
    ]

    # Absorb tiny unchanged runs between changes so highlights aren't speckled.
    def short(toks: list[str]) -> bool:
        return "\n" not in toks and sum(len(t) for t in toks if t.strip()) <= 3

    k = 1
    while k < len(segs) - 1:
        before, mid, after = segs[k - 1], segs[k], segs[k + 1]
        if mid[0] == "eq" and before[0] == after[0] == "chg" and short(mid[1]):
            merged = (
                "chg",
                before[1] + mid[1] + after[1],
                before[2] + mid[2] + after[2],
            )
            segs[k - 1 : k + 2] = [merged]
        else:
            k += 1

    def side(idx: int, tag: str) -> list[str]:
        rows: list[str] = []
        cur = ""
        for kind, *toks in segs:
            for n, piece in enumerate("".join(toks[idx]).split("\n")):
                if n:
                    rows.append(cur)
                    cur = ""
                if kind == "chg" and piece.strip():
                    body = piece.strip()
                    lead = piece[: len(piece) - len(piece.lstrip())]
                    trail = piece[len(piece.rstrip()) :]
                    cur += f"{e(lead)}<{tag}>{e(body)}</{tag}>{e(trail)}"
                else:
                    cur += e(piece)
        rows.append(cur)
        return rows

    return side(0, "del"), side(1, "ins")


def render_rows(rows: list[Row]) -> str:
    def row(kind: str, sign: str, label: str, inner: str) -> str:
        return (
            f'<div class="row {kind}"><span class="sign" aria-label="{label}">{sign}</span>'
            f"<code>{inner or '&#8203;'}</code></div>"
        )

    out: list[str] = []
    i = 0
    while i < len(rows):
        if rows[i][0] == " ":
            out.append(row("same", " ", "Unchanged", e(rows[i][1])))
            i += 1
            continue
        j = i
        while j < len(rows) and rows[j][0] == "-":
            j += 1
        k = j
        while k < len(rows) and rows[k][0] == "+":
            k += 1
        olds = [t for _, t in rows[i:j]]
        news = [t for _, t in rows[j:k]]
        if olds and news:
            olds, news = word_sides("\n".join(olds), "\n".join(news))
        else:
            olds, news = [e(t) for t in olds], [e(t) for t in news]
        out += [row("remove", "−", "Removed", h) for h in olds]
        out += [row("add", "+", "Added", h) for h in news]
        i = k
    return "".join(out)


def project_name(path: str) -> str:
    """The directory holding the file's spec directory, relative to the repository.

    Use the repository's name when the spec directory is at its root.
    """
    project = os.path.realpath(os.path.dirname(path))
    if os.path.basename(project) == "spec":
        project = os.path.dirname(project)
    try:
        root = subprocess.run(
            ["git", "-C", project, "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return os.path.basename(project)
    root = os.path.realpath(root)
    return os.path.basename(root) if project == root else os.path.relpath(project, root)


def check(n: str, edit: Edit) -> str | None:
    side = edit.get("check")
    if side is None:
        return None
    if side not in ("old", "new"):
        return f'{n} {edit["label"]}: "check" must be "old" or "new"'
    text = edit.get(side, "").strip("\n")
    if not text:
        return None
    try:
        with open(edit["file"], encoding="utf-8") as f:
            content = f.read()
    except OSError as err:
        return f"{n} {edit['label']}: {err}"
    if text not in content:
        return f"{n} {edit['label']}: {side} text not found in {edit['file']}"
    return None


def build(edits: list[Edit], start: int) -> tuple[list[Card], list[str]]:
    """Sort edits by file in order of first appearance and number them from start."""
    by_file: dict[str, list[Edit]] = {}
    for edit in edits:
        by_file.setdefault(os.path.abspath(edit["file"]), []).append(edit)
    cards: list[Card] = []
    errors: list[str] = []
    n = start - 1
    for path, file_edits in by_file.items():
        project = project_name(path)
        kind = KINDS.get(os.path.basename(path))
        for edit in file_edits:
            n += 1
            num = f"S{n}"
            if err := check(num, edit):
                errors.append(err)
            old = edit.get("old", "").strip("\n")
            new = edit.get("new", "").strip("\n")
            rows = line_rows(old, new)
            cards.append(Card(num, kind, edit["label"], rows, project, path))
    return cards, errors


def to_html(cards: list[Card]) -> str:
    out = ['<!doctype html><html><head><meta charset="utf-8">', CSS, "</head><body>"]
    for card in cards:
        sep = '<span class="sep">›</span>'
        title = sep.join(e(part) for part in card.label.split(" › "))
        if card.kind:
            title = f'<span class="kind">{e(card.kind)}</span>{sep}{title}'
        num = f'<span class="num">{card.num}</span>'
        project = f'<span class="project">{e(card.project)}</span>'
        head = f'<div class="edit-label">{num}<span>{title}</span>{project}</div>'
        patch = f'<div class="patch">{render_rows(card.rows)}</div>'
        out.append(f'<section class="edit">{head}{patch}</section>')
    out.append("</body></html>")
    return "\n".join(out)


def to_md(cards: list[Card]) -> str:
    out: list[str] = []
    for card in cards:
        body = "\n".join(tag + line for tag, line in card.rows)
        title = f"{card.kind} › {card.label}" if card.kind else card.label
        head = f"**{card.num}** — **{title}** · [{card.project}](<{card.path}>)"
        out.append(f"{head}\n\n```diff\n{body}\n```\n")
    return "\n".join(out)


class Args(argparse.Namespace):
    start: int = 1
    out: str | None = None
    format: str = "html"


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    _ = parser.add_argument(
        "--start", type=int, default=1, help="number of the first edit (default 1)"
    )
    _ = parser.add_argument(
        "--out", help="write here and print the path, instead of stdout"
    )
    _ = parser.add_argument("--format", choices=["html", "md"], default="html")
    args = parser.parse_args(namespace=Args())

    cards, errors = build(cast("list[Edit]", json.load(sys.stdin)), args.start)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    text = to_html(cards) if args.format == "html" else to_md(cards)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            _ = f.write(text)
        print(args.out)
    else:
        _ = sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
