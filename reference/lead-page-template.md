# The lead page

Page: https://app.notion.com/p/3d7a1576955180b7819ee8e6be301eb5

**The whole company can read this page.** So it only holds work: goals, tasks, plans and questions about the work. Never
flags about people, follow-up notes, suspicious content, applicant data or anything from a private chat.

## Layout

The co-lead writes only inside the six sections whose heading starts with "Co-lead". Everything under "Lead notes" belongs
to the lead and is never changed.

```
# Co-lead 1: Where we are
Updated 10 December 2026.
Goal: <one line>
<2 or 3 lines: what moved since last week, with links>

# Co-lead 2: This week
- <at most 5 tasks, each with a link and its owner>

# Co-lead 3: Next meeting
- <at most 6 agenda points, one line each>

# Co-lead 4: Waiting for a decision
- <question, and who can answer it>

# Co-lead 5: Blocked
- <task link, and what it waits for>

# Co-lead 6: Finished since the last meeting
- <task link and its proof. "unverified" if there is none>

---
# Lead notes
<everything that was on the page before, unchanged>
```

An empty section says "Nothing right now."

## First time (only once)

If the page has no heading "Co-lead 1", fetch it, then show the lead the six new sections in a preview table, plus one row
"Add the heading Lead notes above today's content". After the yes, insert everything with `insert_content` at the start of
the page. The old content then sits under "Lead notes", unchanged.

## Every other time

1. Fetch the page. If the lead changed something inside a Co-lead section, keep it and say so.
2. One preview row per section that changed.
3. After the yes, change each section with `update_content`: the exact old text of that section becomes the new text.
   Never `replace_content`. Never touch the text under "Lead notes", the page title, the page's properties or the table
   inside the page.
