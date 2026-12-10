---
name: followups
description: Finds what needs a follow-up and drafts the messages for the lead to send. It never sends anything.
argument-hint: "[person or topic]"
---

# Follow-ups

The co-lead **never sends** anything and is not connected to Discord. The lead copies a draft and sends it.

1. Read `memory/followups.json`, the newest brief, and the live state of the tasks in question.
2. Follow up on: promises whose date has passed, tasks that are overdue or on hold, questions nobody answered, and items in
   `memory/followups.json` whose `check_on` date has come. At most 5, most useful first.
3. Is it already solved? Check live first. Do not nag about finished work.
4. Show for each one:

```
**1. <person>: <topic>** (why: <source link>)
> Hi <first name>, <one friendly sentence about the task>. <one clear question>. <offer of help>
```

5. Ask which ones the lead will send, and when to check again. Save that through `/remember` in `memory/followups.json`:
   `{"id": "F-001", "person": "", "about": "", "source": "", "opened": "YYYY-MM-DD", "check_on": "YYYY-MM-DD", "status": "sent by lead"}`

## How a draft sounds

Short (under 60 words), warm and specific. About the work, never about the person's effort. One question. Never "you still haven't".
Never mention that a tool tracked something. Use the Discord name from `memory/team.md`, or the first name if it is unknown.
