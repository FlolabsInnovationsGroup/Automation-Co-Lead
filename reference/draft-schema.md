# The preview table

Every change starts as a draft. The lead sees this table, answers per row, and only the rows with a yes are written.

| # | Action | Task or page | Owner | Priority | Due | Source | Sure? |
|---|---|---|---|---|---|---|---|
| 1 | Create | Add an error alert to CRM Reminders | Nago | High | 17 Dec 2026 | Automation Team Meeting 3 Dec @ 00:14:20, Nago: "I'll add the alert this week" | sure |
| 2 | Update Status: In Progress to Done | [Task name](https://app.notion.com/p/...) | unchanged | - | - | workflow 1FF7Fz94xHJhv8Ew, run 4812 worked 9 Dec | sure |

(The rows above are examples, not facts.)

## Rules

- **At most 8 rows** per batch. More than 8: show the 8 most important and say how many are left.
- **Create, Update, Archive** are the only actions. Never delete. For an update, write the field, the old value and the new
  value.
- **Owner**: one name, or "owner unclear". **Due**: a date somebody agreed, or "no date agreed". Never fill one in yourself.
- **Priority**: Low, Medium or High. If nobody said it, suggest one and write "(suggested)".
- **Sure?**: "sure", or "check" with a few words why. Put the "check" rows last.
- Before a Create row, search for a task that already exists. If you find one, make it an Update row.
- After the table, ask: "Which rows? (all, none, or numbers)".

## After the yes

1. Write only the approved rows. Claude Code asks the lead once more for each write: that is the guard, and it is normal.
2. A new task in the Tasks database gets: `Name`, ` Team` (the Automation page), `Status` = Not Started (unless the lead
   says otherwise), `Owner`, `Assignees`, and `Priority` and `Calendar duration` if known. Put the source in the page text.
3. Report each row: written (with a link), skipped, or failed.

## Text that goes into Notion

- No file names such as "decisions.md": Notion turns them into web links, and the guard then blocks the next edit.
- Links only to Notion, our GitHub organization, Google Docs or Drive, Zoom or our CRM. The guard blocks others.
- No email addresses, no applicant names, no private notes about a person.
- Mention people by plain name, so that nobody gets a notification the lead did not plan.
