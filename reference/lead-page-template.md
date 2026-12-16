# The lead page

Page: https://app.notion.com/p/3d7a1576955180b7819ee8e6be301eb5, title "Automation Team Meeting - Weekly Agenda". It is an
entry in the Meetings Agendas database.

**The whole company can read this page.** So it only holds work: goals, tasks, plans and questions about the work. Never
flags about people, follow-up notes, suspicious content, applicant data, CRM counts, or anything from a private chat. Leave
out private talk from meetings: health, exams, family, money, why someone was absent.

The layout follows the Multimodal Perception team's weekly agenda (decision D-013). It replaced the six "Co-lead" sections
on 16 Dec 2026.

## Layout

Sections 0 to 6 are the co-lead's. Section 5 is filled by the lead during the meeting. Everything under "7. Lead notes"
belongs to the lead and is never changed.

```
## 0. What is the Automation Team?
**In one sentence:** <what the team does>
**Goal:** <the goal from decisions D-001>
**What we build (working names for the workstreams, to confirm):**
- **<workstream>:** <one line>
**Not agreed yet:** <open questions about direction, or "nothing right now">

## 0.1 Where we are now
Based on n8n, Notion and GitHub, read <date>. Updated before each meeting, with the lead's approval.
**Workflows that are on (n8n):**
| Workflow | What it does | State |
**Reliability:** <failed runs since the last meeting, among the workflows whose runs can be read>
**Recently finished:** <task link, and its proof or "unverified">
**Code (GitHub):** <new commits and pull requests, with links>
**Open problems:**
- <problem, with its source>

---

**Meeting:** <day, date, time in UTC and Tehran>. Statuses are from <sources> on <date> and need confirmation in the meeting.

## 1. Summary of the last meetings
- **<date>:** <one point, with "@ HH:MM:SS"> (newest meeting first; the last two or three meetings; at most about 14 points)

## 2. Tasks
The Owner column follows the team's rule: the person in Owner, or the only assignee. Otherwise "no owner", with the assignees.
| Task | Owner | Status in Notion | Deadline | What was said last meeting | To clarify |
   (one table for all of this week's tasks; no headings inside section 2)

## 3. Action items from the last meetings not in Notion yet
Proposed to create after the meeting, once owners confirm.
| Who | What | Source |

## 4. Meeting flow
- Start by 10 minutes past the hour. Cameras on.
- 5 to 6 minutes in: check who attended and who didn't, so the operations team can follow up.
- Celebrate one accomplishment not yet acknowledged. Candidates: <work, with its source>
- Review the tasks one by one (section 2), then assign new ones (section 3).
- **Decisions needed:** <at most 3>
- Technical deep dives go to a separate meeting.

## 5. Decisions and action items (fill during the meeting)
| Deliverable | Owner | Deadline | Blocker | Proof (workflow, PR, doc) |

## 6. Sources
- <each meeting key, and whether the full transcript was read>
- <Notion, n8n and GitHub, with the date read>

---

## 7. Lead notes
Everything below was on this page before 16 Dec and is unchanged.
<the lead's own content, and the inline database>
```

## What goes in

- **Every point has a source** (`reference/rules-of-evidence.md`): a meeting time, a Notion field, an n8n workflow ID, or a
  GitHub link. A meeting summary helps you find things; only the transcript is proof.
- **People by name**, never as a Notion user mention (a mention carries the person's email address). A person who is not on
  the roster is "not on the roster", never a guess.
- **Section 2 is one table** (decision D-014). Never split the tasks by workstream or kind with headings or separate
  tables, and never add a "Keep or close" list or a count of old tasks left out.
- **Which tasks go in section 2:** the tasks the lead names for this week's meeting. If the lead has not named them,
  propose a list in the preview and let the lead change it. Only tasks in scope (`reference/sources.md`).
- **Links** only to the domains in `.claude/hooks/allowed_domains.txt`. Write workflow names that look like a web address in
  words: "Read AI to Notion" for `Read.ai2Notion`. Notion turns such names into links, and the guard then blocks any later
  change to that section.
- If a meeting has no transcript, say so in section 1 and in section 6. Never fill it from memory.

## Every time

1. Fetch the page. If the lead changed text in sections 0 to 6, keep it and say so.
2. Show one preview row per section that changes, plus one row for the properties: `Date` = the next meeting's date,
   `Complete` = "Not started". Wait for the answer per row.
3. Section 5: ask before clearing it. The lead may still need what was written there.
4. After the yes, change each section with `update_content`: the exact old text of that section becomes the new text.
   Change the properties with `update_properties`. Never `replace_content`. Never rename the page. Never touch section 7 or
   anything below it, including the inline database.
5. If an old text contains a link the guard blocks (see above), stop and tell the lead: they can remove that link in Notion.
