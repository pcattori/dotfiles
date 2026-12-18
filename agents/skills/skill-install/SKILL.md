---
name: skill-install
description: Use when installing, updating, or removing agent skills.
---

# Install a skill

Install skills with the `skills` CLI into `~/.agents/skills/` only. Each agent's
own skills folder, like `~/.claude/skills`, is symlinked to it separately, so
never let the CLI link skills into agent folders.

## Commands

Run every command in global scope with telemetry off:

```sh
# See what a source offers
DISABLE_TELEMETRY=1 npx skills add <source> --list

# Install
DISABLE_TELEMETRY=1 npx skills add <source> --skill <name> -g -a universal -y

# List, update, remove
DISABLE_TELEMETRY=1 npx skills ls -g
DISABLE_TELEMETRY=1 npx skills update -g -y
DISABLE_TELEMETRY=1 npx skills remove -g <name> -y
```

`-a universal` copies the skill into `~/.agents/skills/<name>` and links
nothing. Never pass another agent, `--agent '*'`, or `--all`: the CLI would
link into each agent's folder, and `~/.claude/skills` already points at
`~/.agents/skills`.

## Before installing

- **Name clashes:** `add` silently replaces an existing
  `~/.agents/skills/<name>` folder. If that folder exists and isn't in
  `~/.agents/.skill-lock.json`, ask before installing over it, or install under
  another name with `--rename <new-name>`.
- **Untrusted content:** skills run with full agent permissions. Read a
  third-party skill's `SKILL.md` and scripts, and flag anything that runs
  commands or sends data elsewhere before installing.

The request authorizes the skills it names. Ask before removing or updating
skills it doesn't name.
