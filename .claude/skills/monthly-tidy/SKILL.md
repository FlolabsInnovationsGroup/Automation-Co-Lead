---
name: monthly-tidy
description: Cleans up old tasks and memory with the lead, eight at a time. Use about once a month. Laptop only.
---

# Monthly tidy

Laptop only. Takes about 15 minutes. The lead can stop after any round.

## Round 1: old tasks

Open tasks not edited since 1 Aug 2026 (46 of them on 10 Dec 2026), oldest first. Show **8 at a time** in the preview table, with a
suggestion for each:
- **Archive**: no longer needed, or a copy of another task.
- **Done**: there is proof. Give it.
- **Keep**: still needed. Suggest an owner.

Wait for the answer per row. Write only the yes rows (change `Status`, never delete). Then ask: next 8, or stop?

## Round 2: memory

- `memory/blockers.md`: is it solved? Rows solved more than a month ago can go.
- `memory/followups.json`: close what is answered.
- `memory/team.md`: compare with the roster sheet. Who joined, left or paused? Who is still unknown?
- `memory/project-state.md`: is it still true? Rewrite it if it is more than a month old.
- `.state/drafts/memory-proposals.md` and `.state/drafts/config-proposals.md`: show what is waiting.

Save changes through `/remember`.

## Round 3: upkeep (tell the lead, do not do it)

- When does the bot's GitHub token expire? (See "Upkeep" in `docs/LEAD-GUIDE.md`.)
- Did any scheduled run fail this month? Look in `.state/run-log.md`.
- What did the guard block most? Look for `"deny"` in `.state/logs/`. Was it right?
