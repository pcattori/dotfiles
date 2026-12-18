---
name: branch-retell
description: Use when the user says 'retell' or asks to rewrite a branch's commits into a history reviewers can follow.
---

# Retell a branch

Rewrite a branch's commits into a sequence a reviewer can follow, one change at
a time, ending at exactly the same files.

## Authority

The request authorizes you to replace the branch's unpushed commits with retold
ones, under the same branch name. Plan the story yourself; don't ask the user to
approve it.

- **Don't rewrite pushed commits by default.** Once a human reviewer has seen a
  commit, it stays. Rewrite pushed commits only when explicitly authorized.
- **Never push.**

## Plan the story

Each commit is one change a reviewer can hold in mind.

- **Capabilities:** a capability is one rule, or a few rules a reviewer would
  think of together. If the work has a pitch, its spec diff names them. Give
  each capability up to three commits:
  1. **Red:** a test for the capability, marked as
     [expected to fail](#red-tests), plus whatever it needs to compile, such as
     a stub that throws.
  2. **Prep:** "make the change easy," a refactor that changes no behavior.
  3. **Green:** "make the easy change," which removes the marker.

  Merge prep into green when the prep is small enough to read alongside it.
- **Mechanical changes:** renames, file moves, formatting, and codemods each get
  their own commit with nothing else in it, so a reviewer can skim it. If a
  command produced the change, name the command in the message.
- **Helpers and types:** put them in the first commit that needs them, never in
  a commit of their own.
- **Order:** dependencies before what depends on them, spec changes before the
  code they govern, and core behavior before edge cases.

About two or three commits per capability is typical. Many more means the split
is too fine-grained.

## Red tests

Mark a red test with the test runner's strict expected-failure marker, one that
passes only while the test fails, like vitest's `test.fails(` or pytest's
`@pytest.mark.xfail(strict=True)`. Remove it in the green commit. Every commit
then passes its tests, `git bisect` never lands on a red one, and the test is
proven red at every commit, not just once.

Use one marker form throughout, so the verifier can find it. If the runner has
no strict marker, put the test in its green commit.

## Commit messages

In each body, say why the change is there, for a reader who never saw the work
in progress. If the work has a decision log, put the reasoning behind each
`done` row in the commit that carries it, without row ids or reviewer names, so
it still makes sense in a squashed commit.

## Rewrite

1. **Find the base.** Use the caller's base if given. Otherwise, if the branch
   has an upstream and pushed commits stay fixed, use `@{upstream}` (stop and
   report if the branch doesn't contain it); else use the merge base with the
   target branch.
2. **Work in a scratch worktree** on a detached HEAD at the base. Take each
   commit's changes from the original, or edit by hand where an intermediate
   state differs from it.
3. **Verify** with [verify.py](scripts/verify.py):

   ```sh
   python3 scripts/verify.py <base> <original> <new> \
     --setup '<setup>' --test '<checks>' --marker '<marker>' --unmarked '<unmarked>'
   ```

   - **`--setup`:** what a fresh worktree needs, like installing dependencies.
   - **`--test`:** the checks CI runs, such as tests and type checks.
   - **`--marker` and `--unmarked`:** the red marker and what it becomes in the
     green commit, like `test.fails(` and `test(`. Leave `--unmarked` out when
     the green commit deletes the marker.

   For each red commit, it shows how the tests fail without the marker. Confirm
   each fails for the reason it should, not an import error or a typo.
4. **Point the branch at the new commits.** In the branch's own checkout, run
   `git reset --keep <new>`. No files change, since the final tree matches.

If verification fails and you can't fix the story, leave the branch on its
original commits.

## Hand off

Report the new commits in order, the verifier's output, and the original
commit's SHA.
