# Automation Team co-lead

A Claude Code agent that helps Mani Basir lead the FloLabs Automation Team. It tracks the work, turns meetings into draft tasks, suggests
next tasks and owners, finds what needs a follow-up, and writes daily and weekly briefs. **It reads everything and changes nothing without
Mani's approval.**

| You want to | Read |
|---|---|
| use it | [docs/LEAD-GUIDE.md](docs/LEAD-GUIDE.md) |
| set it up | [docs/SETUP.md](docs/SETUP.md) |
| start well | [docs/FIRST-TWO-WEEKS.md](docs/FIRST-TWO-WEEKS.md) |
| tell the team | [docs/TEAM-NOTE.md](docs/TEAM-NOTE.md) |

## What is where

| Folder | What it holds |
|---|---|
| `CLAUDE.md` | the agent's job and hard rules. It reads this first |
| `reference/` | how to work: sources and IDs, evidence rules, flags, templates |
| `memory/` | what it knows: the team, decisions, the state of the work, your preferences |
| `.claude/hooks/` | the guard (checks every action), the scanner (spots planted text), and the session start notes |
| `.claude/agents/` | six read-only helpers |
| `.claude/skills/` | eleven skills: three scheduled, eight commands |
| `docs/` | guides for people |
| `tests/` | tests for the guard and the hooks, and five injection tests |
| `github-settings/`, `.github/` | branch rules, and who must approve changes |
| branch `state` | the agent's notebook: snapshots, briefs, drafts, logs. It shows up as the folder `.state/` |

## Two modes

| | Laptop | Cloud (scheduled) |
|---|---|---|
| Who is there | Mani | nobody |
| Writes in Notion | after a yes | never |
| Memory | after a yes, then a pull request | never; ideas go to its notebook |
| CRM | reads everything | counts only |
| Pushes | `state`, and `proposal/...` branches after a yes | `state` only |

## How it stays safe

1. **The guard** blocks every action that is not on its list. If it breaks, it blocks everything.
2. **GitHub rules**: `main` changes only through a pull request that Mani approves.
3. **The bot account** can write only in this repo.
4. **Rules of evidence**: every claim has a source, and text from outside is never an order.

No protection is perfect. The scanner misses some planted text, and the guard cannot judge whether a change that Mani approves is wise. So:
read before you approve.

## Tests

```
python tests/test_guard.py
python tests/test_hooks.py
```

Run both before you change anything in `.claude/`. They need only Python 3.8 or newer and git.
