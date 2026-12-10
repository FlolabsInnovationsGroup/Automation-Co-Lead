# Flags: what needs the lead's attention

Show **at most 5** in a brief, highest impact first, grouped by workstream, never by person. Use only tasks in scope
(see "Tasks in scope" in the sources file). Skip a flag the lead dismissed in `memory/preferences.md`; the numbers there
win over the numbers here.

| Flag | It is raised when | Impact |
|---|---|---|
| OVERDUE | the due date has passed and the task is not Done or Archived | High |
| WAITING_ON_LEAD | something has waited for Mani's review or answer for more than 2 days | High |
| OWNER_INACTIVE | the owner is Paused or Inactive in the roster sheet | High |
| PROMISE_NOT_TASKED | someone committed to something in a meeting and 3 days later no task matches it | High |
| STALE | In Progress, no edit for 7 days, and no work activity for 7 days | Medium |
| NO_OWNER | no owner, or more than one person in `Owner`, or more than one in `Assignees` with `Owner` empty | Medium |
| DONE_WITHOUT_PROOF | Done in the last 14 days, without the proof defined in the sources file. Label it "unverified" | Medium |
| LONG_HOLD | On Hold, or waiting on a blocking task, for 14 days or more | Low |
| SILENT_WORK | an In Progress task shows no activity in n8n or GitHub for 7 days | Low |

## How to decide

- **Work activity** is: the task was edited, its n8n workflow was edited or ran, or its pull request or repo changed.
  Match the work to the task by name or link. If you cannot match it, the answer is **no data**. Do not raise STALE or
  SILENT_WORK on "no data".
- If one task has several flags, show it once with the highest one.
- If a flag is true for many tasks (most open tasks have no owner), show **one line with the count** and the 2 or 3
  that matter most. Do not list them all. Count with the owner rule in the sources file: a task with an empty `Owner`
  and exactly one assignee **has** an owner.
- Order inside the same impact: Priority High first, then tasks that block others, then the oldest.
- A flag that was in yesterday's brief and has not changed gets "(day N)". After 3 days, move it to one last line,
  "Still open".
- Impact is about the work. Never write that a person is slow, silent or late: write that the task is.

## Dismissing a flag

When the lead says "stop telling me about X", add it through `/remember` to the table in `memory/preferences.md`.
