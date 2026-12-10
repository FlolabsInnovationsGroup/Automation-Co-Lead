---
name: process-meeting
description: Goes through a meeting with the lead and writes the approved tasks in Notion. Laptop only.
argument-hint: "[date or meeting name]"
---

# Process a meeting

Laptop only.

1. Do the **start routine**. Find the meeting: the one the lead named, or the newest team meeting.
2. If `.state/drafts/` already has a post-meeting draft for it, use that. If not, do steps 4 to 7 of the `post-meeting` skill.
3. Before you show anything, check again that no task already covers each row.
4. Show the preview table (`reference/draft-schema.md`, at most 8 rows). Under it, short: decisions, open questions, and anything
   suspicious.
5. Wait for the answer per row. Change what the lead corrects and show those rows again.
6. Write the approved rows. Report each one with its link.
7. Offer to save the decisions (`/remember`) and to draft messages (`/followups`).
8. Do the **end routine**. In the run log, name the meeting key.
