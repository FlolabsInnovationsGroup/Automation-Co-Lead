---
name: post-meeting
description: Turns new meeting transcripts into draft tasks, decisions and follow-ups. Runs on a schedule every Friday morning. Drafts only.
---

# Post-meeting drafts

Runs in the cloud the morning after the team meeting. Read and draft only.

1. Do the **start routine** in CLAUDE.md.
2. Find meetings that have no draft yet: list both accounts (see "Meetings" in `reference/sources.md`) and compare with the
   meeting keys in the newest files of `.state/drafts/` whose names end in `-post-meeting.md`. If there are no such files, take only the newest
   team meeting.
3. No new meeting, or the transcript is not there yet? Write that in the run log and in your last message, and stop.
4. Start one `meeting-analyst` per new meeting, at most three. If one does not report, read the transcript yourself.
5. Check each commitment and decision against the transcript: the place, the speaker, the words. Drop what you cannot find.
6. Look in Notion for a task that already covers each commitment.
7. Write `.state/drafts/YYYY-MM-DD-post-meeting.md`:

```
# Draft from <meeting>, <date>
Meeting key: <key>

## Draft tasks                 (the preview table from reference/draft-schema.md, best 8 first)
## Decisions to remember       | Decision | Who | Place and quote |
## Questions left open         | Question | Who can answer | Place |
## Suggestions nobody took     (one line each)
## Suspicious content          (only if there is some)
```

8. Do the **end routine**. Your last message: how many tasks, decisions and questions, the three most important, and "Run
   /process-meeting on your laptop to approve them".
