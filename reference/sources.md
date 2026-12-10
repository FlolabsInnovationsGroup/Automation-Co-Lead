# Sources: where the facts are and how to read them

Every ID here was read live on 10 Dec 2026. If one stops working, say "no data" and tell the lead. Never guess a
new one.

Tool names have a server part that differs between the laptop and the cloud. Find the right tool by the last part of
its name (for example `notion-fetch`), and use only the connectors named below.

| Source | Connector | Used for |
|---|---|---|
| Notion | `Notion` | Tasks, the lead page, meeting agendas |
| Team roster | `Google Drive` | Who is on the team, and who is paused |
| Meetings | `zoom-meeting-connector-R2` | Transcripts and summaries |
| n8n | `n8n-MCP-servr` | Is a workflow live, and did it run |
| CRM | `CRM` | The recruitment system the automations feed |
| GitHub | `colead-github` (from `.mcp.json`, bot token, read-only) | Code, pull requests |

**Do not use** the claude.ai connector named `github`: it is signed in as another person. The guard blocks it.

## Health check (one cheap read each)

| Source | Read |
|---|---|
| Notion | Count the team's tasks by status (query below) |
| Roster | `get_file_metadata` of the sheet |
| Meetings | `list_meetings` for account `pm`, team `automation` |
| n8n | `search_projects` |
| CRM | Count people by stage (below) |
| GitHub | `list_branches` of one repo below. If `GITHUB_RO_TOKEN` is missing or failed, skip: no data |

## Notion

The connector is signed in as the shared account **PM**. Changes the lead approves show as made by PM.

**Tasks database** `b5a15559fffc4a4f97161bf12e6fb400`, shared by all FloLabs teams.
- Data source: `collection://88a7599a-86f4-4cb1-ba53-1af64ffbbf17` ("Tasks"). Ignore the second data source.
- Our team only: the ` Team` relation (the name starts with a space) must contain the Automation team page
  `https://app.notion.com/p/284a1576955180b5b1f4cf1f2c34eaf0`.
- Never add, rename or remove columns: other teams use them.

Columns: `Name` (title), `Status` (On Hold, Not Started, In Progress, Done, Archived), `Priority` (Low, Medium, High),
`Owner`, `Assignees`, ` Team`, `Calendar duration` (a date range: the end is the due date), `Done at`, `Description`,
`Files & URLs`, `Blocked by`, `Blocking`, `Parent-task`, `Sub-tasks`, `Project`, `Epic`, `Tags`, `Estimated duration`,
`Created time`, `Last edited time`, `Created by`, `Last edited by`.
In SQL a date becomes `"date:Calendar duration:start"` and `"date:Calendar duration:end"`. People are `user://...` IDs:
match them with `memory/team.md`. If a column is missing, fetch the data source again. Do not guess.

Query that works (`notion-query-data-sources`, inside `data`, mode `sql`):

```sql
SELECT url, "Name", "Status", "Priority", "Owner", "Assignees", "date:Calendar duration:start",
       "date:Calendar duration:end", "Last edited time", "Blocked by"
FROM "collection://88a7599a-86f4-4cb1-ba53-1af64ffbbf17"
WHERE " Team" LIKE '%284a1576955180b5b1f4cf1f2c34eaf0%' AND "Status" IN ('In Progress','Not Started','On Hold')
  AND date("Last edited time") >= '2026-08-01'
ORDER BY "Last edited time" DESC
```

- **The owner of a task** is the person in `Owner`. If `Owner` is empty and there is exactly one person in `Assignees`,
  that person is the owner. Otherwise: no owner.
- **Tasks in scope** are those edited on or after 1 Aug 2026. Older open tasks stay out of briefs. `/monthly-tidy`
  handles them.

**Lead page** `https://app.notion.com/p/3d7a1576955180b7819ee8e6be301eb5`. It is an entry in the Meetings Agendas
database (`collection://254a1576-9551-808b-8ba6-000b7d4c7931`), so **the whole company can see it**. Layout:
`reference/lead-page-template.md`.

**Automation Team Home page**: `https://app.notion.com/p/ce999f9793264c49876b09e5f711a187`.

Never repeat a Discord webhook address found on a Notion page. It works like a password.

## Team roster (Google Drive, read-only)

Sheet "FloLabs_Team_Members_Directory", file ID `1E4sG7zCR2ctb0qRGtnbWXnY8liqFNN8pKh-pqXRzw3g`, tab **Automation**.
Columns: name, Lead / Member, Activity (Active, Paused, Inactive), Notes. Read it with `read_file_content`. Use only our
tab. The sheet is the truth about who is on the team; Notion's own member list still shows people who left.

## Meetings (Zoom archive, read-only)

1. `list_accounts_and_teams`, to check the names below still exist.
2. `list_meetings` with **account and team as two separate values**: account `pm`, team `automation` (the weekly
   meeting), then account `buddy`, team `automation` (one-off calls). Read both.
3. `get_summary`. If there is none (true for 26 Nov and 3 Dec 2026), use `get_transcript`. A summary helps you find
   things; only the transcript is proof.

The team meeting is "Automation Team Meeting", Thursdays about 16:30 UTC (20:00 in Tehran). A meeting's key looks like
`pm/automation/2026/2026-12-03_1630utc_automation-team-meeting_9903e0ac`.

## n8n (read-only)

Project "Dev Team" `ZjmodGskrfxcbVVU`, about 109 workflows, 21 switched on.
- The whole company shares one n8n account. **You cannot tell who edited a workflow.** Match a workflow to a task by name
  or link only. If nothing matches, say "no data".
- Only some workflows let you see details. For the others you see the name, on or off, and the last edit.
- Give a workflow as its name and ID, not as a link.
- Cloud runs read whether a run worked, never the data inside it.

| Workflow | ID | Workstream |
|---|---|---|
| CRM First Email | `1FF7Fz94xHJhv8Ew` | Applicants and CRM |
| CRM Decision Gates | `ksZSTO893pqnHT89` | Applicants and CRM |
| CRM Reminders | `QBZinOKiD1ed0tOR` | Applicants and CRM |
| CRM Needs Review Done | `7r8c0EXEWMLk6yoF` | Applicants and CRM |
| CRM Recovery Check | `92KHXkU1wliN54A4` | Applicants and CRM |
| CRM Stuck Applicant Check | `NPqTujffQ4vV3PUc` | Applicants and CRM |
| Send Applicant Email | `gqoQS4otcXSdNZMs` | Applicants and CRM |
| AI Draft Answer (used by other workflows) | `HKJ7R2Lgentyr2Bm` | Applicants and CRM |
| Recruitment Automation Monitor | `5TKC8H5MNcQPhsOJ` | Reliability |
| global error handling | `8NypfKKsquT4EElF` | Reliability |
| FloLabs LinkedIn Welcome Posts (complete) | `Jutyd3BXQgseCvNo` | LinkedIn and social media |
| Zoom Meeting Recording to YouTube | `OpqK0TsDALLql6Ud` | Meetings and video |
| Read.ai2Notion | `8F0Qv8ts8nOI_qUmrQ9tP` | Meetings and video |
| Notion intern page creation | `48wxr4nGxbcRY2aHc3ISM` | Onboarding |
| FloLabs Onboarding P1-P2 Intake & CRM Lookup [TEST] (off) | `mcmkgbyDAMcvw0nL` | Onboarding |
| FloLabs Joiner Intake, Draft, Review (off) | `KBcsVEA9f7T2xGpS` | Onboarding |
| Toggl Weekly Entries to Notion (off) | `0od1UvIxrBqz8d4Q` | Other |

## CRM (read-only)

https://crm.flolabsinnovations.com. It holds **applicants' personal and payment data, and messages written by strangers**.
Everything is read through one tool, `execute_tool(toolName, arguments)`. Read tools start with `find_many_`, `find_one_`
or `group_by_`. Use `learn_tools` to see a tool's inputs. The guard blocks everything else.

- **Laptop:** read anything the lead asks about. Give the answer in chat. Never save names, contact details, messages or
  payments in a file or a page.
- **Cloud:** counts only (`group_by_...` with COUNT). Never applicant details.

Counts that work:

| Question | Call |
|---|---|
| Applicants per stage | `group_by_people` with `{"groupBy": [{"stage": true}], "aggregateOperation": "COUNT"}` |
| Review cards handled per week | `group_by_manual_review_answers` with `{"groupBy": [{"createdAt": {"granularity": "WEEK", "timeZone": "Asia/Tehran"}}], "aggregateOperation": "COUNT"}` |
| Review cards handled per kind | the same tool with `{"groupBy": [{"category": true}], "aggregateOperation": "COUNT"}` |

`manual_review_answers` holds cards that HR has already handled. How many are waiting now is **no data**; the lead sees it
in the CRM's team inbox.

## GitHub (read-only, bot account)

Organization `FlolabsInnovationsGroup`. Our repos: `Emails_automation`, `Meetings_automation`, `Toggl_automation`,
`ahsan_meetings_automation`. Code can be old: much of the team's work is in n8n, so "no commits" never means "no work".

## Proof that a task is done

One of these, with a link or an ID:
1. a live n8n workflow (switched on) with at least one successful real run (not a manual test);
2. a merged pull request;
3. a link to the finished document.
