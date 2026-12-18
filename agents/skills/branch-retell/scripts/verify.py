#!/usr/bin/env python3
"""Check that NEW retells ORIGINAL from BASE.

Checks that NEW has the same files as ORIGINAL, that BASE..NEW is linear, that
every commit passes TEST, and that no MARKER added since BASE is left at NEW.
For each commit that adds one, runs TEST again with it replaced by UNMARKED and
shows how it fails.

Runs in a scratch worktree, so the caller's checkout is untouched. Prints one
line per check and exits 1 if any fails.

Usage: verify.py BASE ORIGINAL NEW --test CMD [--setup CMD]
                 [--marker TEXT --unmarked TEXT]
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile

HUNK = re.compile(r"@@ -\S+ \+(\d+)")
TAIL = 15


def git(*args: str, cwd: str | None = None) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout


def succeeds(*args: str) -> bool:
    return (
        subprocess.run(["git", *args], check=False, capture_output=True).returncode == 0
    )


def sh(cmd: str, cwd: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd, check=False, shell=True, cwd=cwd, capture_output=True, text=True
    )


def added_markers(marker: str, old: str, new: str) -> dict[str, list[int]]:
    """Line numbers in NEW, by file, of lines that add a marker since OLD."""
    added: dict[str, list[int]] = {}
    path, line = None, 0
    for text in git(
        "diff", "-U0", "--no-color", "--no-ext-diff", old, new
    ).splitlines():
        if text.startswith("+++ "):
            path = text[6:] if text.startswith("+++ b/") else None
        elif hunk := HUNK.match(text):
            line = int(hunk[1])
        elif text.startswith("+"):
            if path and marker in text:
                added.setdefault(path, []).append(line)
            line += 1
    return added


def unmark(
    worktree: str, added: dict[str, list[int]], marker: str, unmarked: str
) -> None:
    for path, numbers in added.items():
        file = os.path.join(worktree, path)
        with open(file, encoding="utf-8") as f:
            lines = f.readlines()
        for n in numbers:
            lines[n - 1] = lines[n - 1].replace(marker, unmarked, 1)
        with open(file, "w", encoding="utf-8") as f:
            f.writelines(lines)


def tail(result: subprocess.CompletedProcess[str]) -> str:
    lines = (result.stdout + result.stderr).rstrip().splitlines()[-TAIL:]
    return "\n".join(f"       │ {line}" for line in lines)


def report(ok: bool, message: str, detail: str = "") -> bool:
    print(f"{'ok' if ok else 'FAIL':4} {message}")
    if detail:
        print(detail)
    return ok


def check_commit(sha: str, worktree: str, args: Args) -> bool:
    label = f"{sha[:7]}  {git('log', '-1', '--format=%s', sha).strip()}"
    _ = git("checkout", "-q", "--detach", sha, cwd=worktree)
    _ = git("clean", "-fdq", cwd=worktree)
    if args.setup and (result := sh(args.setup, worktree)).returncode != 0:
        return report(False, f"{label}: setup failed", tail(result))
    if (result := sh(args.test, worktree)).returncode != 0:
        return report(False, f"{label}: tests fail", tail(result))
    marker = args.marker
    if not marker or not (added := added_markers(marker, f"{sha}^", sha)):
        return report(True, label)

    unmark(worktree, added, marker, args.unmarked)
    result = sh(args.test, worktree)
    _ = git("checkout", "-q", "--", ".", cwd=worktree)
    return report(True, f"{label}  (red)", "     without the marker:\n" + tail(result))


class Args(argparse.Namespace):
    base: str = ""
    original: str = ""
    new: str = ""
    test: str = ""
    setup: str | None = None
    marker: str | None = None
    unmarked: str = ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    _ = parser.add_argument("base")
    _ = parser.add_argument("original")
    _ = parser.add_argument("new")
    _ = parser.add_argument("--test", required=True, help="command that must pass")
    _ = parser.add_argument("--setup", help="command to run before TEST at each commit")
    _ = parser.add_argument("--marker", help="text that marks a test expected to fail")
    _ = parser.add_argument(
        "--unmarked", default="", help="what MARKER becomes in green"
    )
    args = parser.parse_args(namespace=Args())

    base, original, new = (
        git("rev-parse", "--verify", f"{ref}^{{commit}}").strip()
        for ref in (args.base, args.original, args.new)
    )
    ok = report(
        succeeds("diff", "--quiet", original, new), "same files as the original"
    )
    commits = git("rev-list", "--reverse", f"{base}..{new}").split()
    linear = (
        bool(commits)
        and succeeds("merge-base", "--is-ancestor", base, new)
        and not git("rev-list", "--merges", f"{base}..{new}").strip()
    )
    if not report(linear, "linear history from the base"):
        return 1

    worktree = tempfile.mkdtemp(prefix="retell-")
    _ = git("worktree", "add", "-q", "--detach", worktree, base)
    try:
        for sha in commits:
            ok &= check_commit(sha, worktree, args)
    finally:
        _ = git("worktree", "remove", "--force", worktree)

    if args.marker:
        left = added_markers(args.marker, base, new)
        places = ", ".join(f"{p}:{n}" for p, ns in left.items() for n in ns)
        ok &= report(not left, "no markers left" + (f": {places}" if places else ""))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
