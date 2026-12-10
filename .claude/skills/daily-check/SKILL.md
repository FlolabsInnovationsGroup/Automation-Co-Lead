---
name: daily-check
description: Reads all sources, compares with the last snapshot, and writes the lead's daily brief. Runs on a schedule, Monday to Friday. Drafts only.
---

# Daily check

Runs in the cloud with nobody watching. Read and draft only.

1. Do the **start routine** in CLAUDE.md.
2. Read, at the same time where you can (helpers, or yourself if a helper does not report):
   - **Notion**: the tasks in scope, and tasks that became Done in the last 14 days.
   - **Roster**: who is Paused or Inactive.
   - **n8n**: runs that failed since the last brief, and the workflows behind In Progress tasks.
   - **GitHub**: pull requests opened or merged since the last brief.
   - **CRM**: the counts in `reference/sources.md`. Counts only.
   - **Meetings**: is there a newer meeting than the last one in the snapshot? Only note it.
3. Compare with the newest file in `.state/snapshots/`. Work out the flags with `reference/flags.md`.
4. Save the snapshot `.state/snapshots/YYYY-MM-DD.json` (today's date in UTC):

```json
{"generated_at": "2026-12-10 05:00 UTC",
 "sources": {"notion": "ok", "roster": "ok", "n8n": "ok", "crm": "ok", "github": "no data", "meetings": "ok"},
 "tasks": [{"id": "", "name": "", "status": "", "priority": "", "owner": "", "due": "", "edited": ""}],
 "workflows": [{"id": "", "name": "", "on": true, "last_run": "", "result": ""}],
 "pull_requests": [{"repo": "", "number": 0, "title": "", "state": ""}],
 "crm_counts": {}, "newest_meeting": "", "flags": [{"flag": "", "task": "", "since": ""}]}
```

   Copy `generated_at` from the session start notes. No applicant data. If today's file exists, read it, then replace it.
5. Write the brief `.state/briefs/YYYY-MM-DD.md`:

```
# Daily brief, Thursday 10 December 2026

**In one line:** <the most important thing>

## Needs you
(at most 5 flags, grouped by workstream, each with a link and what you could do)

## What changed since <date of the last brief>
(at most 6 lines, each with a link)

## Look at next
(at most 3 lines)

## Sources
notion ok, roster ok, n8n ok, crm ok (counts), github no data (token missing), meetings ok
```

   Add "Suspicious content" only if there is some. If nothing changed, say so in one line: a short brief is a good brief.
6. Do the **end routine**. Your last message is the brief itself.

On a laptop this works the same way. Change nothing in Notion.
