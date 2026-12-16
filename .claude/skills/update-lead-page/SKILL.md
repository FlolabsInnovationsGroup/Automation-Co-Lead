---
name: update-lead-page
description: Updates the lead's Notion page, the team's weekly meeting agenda, with the current state of the team, after the lead approves. Laptop only.
argument-hint: "[section number, or all]"
---

# Update the lead page

Laptop only. The whole company can read this page.

1. Read `reference/lead-page-template.md` and follow it exactly.
2. Fetch the page. Fetch the live task list, and read n8n and GitHub as in the daily check. Use the newest
   `.state/drafts/*-lead-page.md` and `.state/briefs/*-weekly.md` if they are at most three days old.
3. For section 1, use the newest post-meeting drafts. For a meeting without one, give its transcript to `meeting-analyst`,
   then check the quotes you use with `find_in_transcript`.
4. Prepare the sections the lead asked for (or all of 0 to 6). Check every line: is it about work, is it true today, may
   everyone read it?
5. Show a preview table: one row per section, with the new text under it, and one row for the properties. Wait for the
   answer per row.
6. Write the approved sections, one at a time. Report each with a link.
7. Do the **end routine**.
