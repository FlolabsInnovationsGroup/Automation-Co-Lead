# Guide for the lead

Your co-team lead is a Claude agent that keeps track of the Automation team's work for you. It reads everything, writes drafts, and
changes nothing until you say yes.

## Your week

| When (Tehran time) | It does | You do |
|---|---|---|
| Monday to Friday, 08:30 | writes the daily brief | read it (2 minutes) |
| Wednesday, 16:00 | writes the weekly prep | read it, then `/update-lead-page` (10 minutes) |
| Thursday, 20:00 | nothing | run the team meeting |
| Friday, 09:00 | turns the meeting into draft tasks | `/process-meeting`: approve or change them (10 minutes) |
| Once a month | nothing | `/monthly-tidy` (15 minutes) |

Read a brief in the Claude app under the scheduled task, or on GitHub: branch `state`, folder `briefs`.

## Commands

Open the folder `Automation-co-lead` in the Claude app, with "worktree" switched off, and type:

| Command | What you get |
|---|---|
| `/status` | where things stand, or the state of one task |
| `/weekly-plan` | plan the week together, then write the tasks |
| `/process-meeting` | go through a meeting and approve the tasks |
| `/followups` | messages to send, written for you |
| `/suggest-tasks` | what to do next, and who could do it |
| `/update-lead-page` | bring your Notion page up to date |
| `/remember <something>` | save it for good |
| `/monthly-tidy` | clean up old tasks, eight at a time |

You can also just ask, in your own words.

## How approval works

1. It shows a table of at most 8 changes. You answer "all", "none" or "1, 3, 4".
2. Claude Code then asks you once more for each change. **Allow once** is the right answer. Do not choose "always allow".

Approved Notion changes show as made by "PM", the shared account the connector uses.

**Never use "bypass permissions" mode** in this folder. It exists to skip questions, and these questions are your control. The repo's
settings switch it off.

## What it can and cannot do

| It can | It cannot |
|---|---|
| read Notion, meetings, n8n, the CRM, the roster sheet, GitHub | send any message, anywhere |
| create and change Notion tasks, after your yes | change n8n, the CRM or Google Drive, even with your yes |
| suggest changes to its own memory | change its own rules |
| write in its notebook (`.state/`) | delete anything, push to `main` or merge |

In scheduled runs it reads only **numbers** from the CRM, never applicants' details: their messages come from strangers and could
hold a trap.

## When you see...

| You see | It means |
|---|---|
| **[co-lead guard]** blocked | the safety check stopped something. Usually right. If not, see "Changing how it works" |
| **Suspicious content** | some text tried to give the AI orders. It did not obey. Look at the source |
| **no data** | it could not read a source. Not the same as "nothing happened" |
| **unverified** | somebody says so, but there is no proof |
| **GITHUB_RO_TOKEN ... MISSING** or **HTTP 401** | the bot's token is missing or has expired. See "Upkeep" |
| no brief this morning | look at the scheduled task in the Claude app: the error is there |

## Changing how it works

- **A fact or a preference** ("the brief is too long", "Sosina is away in March"): `/remember`. It opens a pull request; it counts once
  you merge it.
- **A rule, a skill, a new website** (CLAUDE.md, `reference/`, `.claude/`): the co-lead cannot change these itself. Open a Claude chat in
  the parent folder `Co_TL` and say what you want. It makes a pull request; you approve and merge it on GitHub. Ask it to run both test
  files first. If it changes the guard, read that change with care.

To merge: open the pull request on GitHub, read "Files changed", Approve, then Squash and merge.

## Upkeep

| When | Do |
|---|---|
| Every 90 days | the bot's tokens expire. Make new ones (step 6 in `docs/SETUP.md`) and put them in the cloud environment and on the laptop |
| When someone joins or leaves | update the roster sheet, then `/remember` their names and IDs |
| When a connector is reconnected on the laptop | its ID may change, and the guard then blocks it. Ask for the new ID to be added in `guard.py` |
| Every month | `/monthly-tidy`, and look at what the guard blocked |

## Pause it or stop it

Pause: switch off the three scheduled tasks in the Claude app. Stop: also remove the bot from the repos on GitHub, and delete its tokens.
