---
name: weekly-prep
description: Prepares the lead for the weekly team meeting with progress, promises, an agenda and next task ideas. Runs on a schedule every Wednesday. Drafts only.
---

# Weekly prep

Runs in the cloud the day before the team meeting. Read and draft only.

1. Do the **start routine** in CLAUDE.md. Read the last seven days of briefs, and the newest post-meeting draft.
2. Read Notion, the roster, n8n, all four GitHub repos and the CRM counts, as in the daily check.
3. **Promises.** Take the commitments from the last team meeting (the newest post-meeting draft; if there is none, give the
   transcript to `meeting-analyst`). If the last meeting has no transcript yet, use the newest meeting that has one, and
   say which. For each: done with proof, in progress, no task yet, or no data.
4. **Next tasks.** Make 3 to 5 suggestions with `reference/next-tasks.md`, and owners with `reference/assignment.md`.
5. Write `.state/briefs/YYYY-MM-DD-weekly.md`:

```
# Weekly prep, for the meeting on <date>

**In one line:** <where the team stands>

## Finished this week          (with proof, or "unverified")
## Promises from the last meeting
| Who | Promised | By when | Now | Source |
## Needs you                   (at most 5 flags)
## Suggested agenda            (at most 6 points; the first is the most important)
## Suggested next tasks        (the table from reference/next-tasks.md)
## Sources
```

6. Write a fresh version of lead page sections 0.1 to 4 and 6 in `.state/drafts/YYYY-MM-DD-lead-page.md`, following
   `reference/lead-page-template.md`. The lead puts it on the page with `/update-lead-page`.
7. Do the **end routine**. Your last message is the weekly prep itself.
