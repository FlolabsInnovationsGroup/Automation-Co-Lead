# Draft from Automation Team Meeting, 31 Dec 2026
Meeting key: pm/automation/2026/2026-12-31_1630utc_automation-team-meeting_81a28bf5

Read live on 1 Jan 2027 05:31 UTC: full transcript (2 pages, 47 min, no AI summary). Notion tasks read live (our team, 30 open).
Speakers in the transcript: ASH, mohamed abdelmohsen, Atankeu Natanahel, esraa el shafie, Rahwa Mehari, Chizalum Cele-Ughanze, John Hazlewood (joined 00:41:20). I did not match "ASH", "mohamed" or "Atankeu" to a name in `memory/team.md`: who they are is unclear. Mani is not named as a speaker.
Cloud run: drafts only. Nothing was written in Notion.

## Draft tasks

| # | Action | Task or page | Owner | Priority | Due | Source | Sure? |
|---|---|---|---|---|---|---|---|
| 1 | Update Description: add note "Waiting for the privacy policy page on the FloLabs website (design team); then the LinkedIn developer API request" | [Complete the final LinkedIn Post Automation](https://app.notion.com/p/42ba15769551802b9ca7ec3f8cd1e032) (Status = In Progress, edited 26 Dec; Assignee Chizalum, Owner empty) | unchanged | - | no date agreed | Meeting 31 Dec @ 00:17:04, mohamed: "the only blocker that we have right now is the privacy policy page". @ 00:28:40: "maybe today, maybe tomorrow maximum" | sure (that it is the same work is a check: the meeting says "LinkedIn" and "Chizalum", not the task name) |
| 2 | Create: Automate the flow of information between teams on the FloBrain project (design, front end, back end) with a bot or workflow | no existing task found in our team's open list | Esraa (tentative) | Low (suggested) | no date agreed | Meeting 31 Dec @ 00:37:30, esraa el shafie: "I think I could, try to volunteer." Idea from Atankeu @ 00:34:55: "that's a task for the automation team" | check: Esraa's yes was tentative; Atankeu said a task may already exist (@ 00:37:59) and will share the link: wait for it, else this is a duplicate |
| 3 | Create: Show meeting summary, transcript and YouTube link on the FloLabs website (n8n workflow to a content store, then the site) | maybe related: [Podcast to website upload](https://app.notion.com/p/424a1576955180e68813e7fd2efe4138) (In Progress, edited 1 Dec, no owner) and workflow "Zoom Meeting Recording to YouTube" `OpqK0TsDALLql6Ud` | owner unclear | Medium (suggested) | no date agreed | Meeting 31 Dec @ 00:43:52, mohamed: "What we need right now is the summary, the transcript for the meeting, and the link for the meeting on YouTube." @ 00:45:47, ASH: "I have my exams, I can't work on it right now" | check: may be an update of the podcast task; owner and source (edited or raw video) not agreed |
| 4 | Create: Decide what to do with the Discord webhooks kept on Notion pages (keep and use, or move to a password manager and remove from Notion) | no existing task found | owner unclear | High (suggested: they work like passwords) | no date agreed | Meeting 31 Dec @ 00:20:36, mohamed: "accessible from Notion, so if anyone manage to have those whiphooks... can interfere". @ 00:25:05 Atankeu: "we should not delete it right now" | check: the decision is not made and belongs to Mani and John. Do not put any webhook address in the task |

(Rows 2 to 4 are "check" rows. Only row 1 is sure.)

Not a row: ASH said they would assign Rahwa and Esraa tasks in Notion (@ 00:18:41, "I would just assign you guys a task, Rahwa and Isra"). The new task [Task 1 — Secure the Recruitment Automation Infrastructure](https://app.notion.com/p/447a1576955181118e17d6b2bd5b499c) (High, Not Started, created 31 Dec 16:50 UTC, assignees Rahwa and Esraa, Owner empty) appeared 20 minutes after the meeting start. The meeting does not say it is that task: unverified. It needs an owner (row suggestion: ask Mani; Owner = one of the two assignees).

Which rows? (all, none, or numbers)

Other commitments heard (no task needed, no date agreed; checked against the transcript):
- ASH will reach out to the design team about the website content, then pick an approach (@ 00:45:47: "I would reach out to them"). ASH also said exams limit their time.
- mohamed will send the webhook list to ASH (@ 00:21:50: "I'll send it to you, Ash").
- Atankeu will share the existing FloBrain task link with Esraa (@ 00:38:16).
- Atankeu asked for a separate meeting on the recruitment pipeline automation (@ 00:15:23).

## Decisions to remember

| Decision | Who | Place and quote |
|---|---|---|
| None found. The webhook question was discussed but not decided | - | @ 00:22:36 mohamed: "you have to decide... you and Mehi about that"; @ 00:26:18 Atankeu: "we should not clean it now" |

## Questions left open

| Question | Who can answer | Place |
|---|---|---|
| Keep or remove the Discord webhooks on Notion pages? mohamed says they are not used any more | Mani and John Hazlewood | @ 00:22:36, 00:27:04 |
| Which link is the existing FloBrain cross-team task? | Atankeu (said they would share it) | @ 00:38:16 |
| Website content: edited or raw meeting videos? | John or the design team (Dana was named) | @ 00:40:15 |
| Who owns the meeting-to-website task? ASH named no one | Mani | @ 00:45:44, "who is working on this task?" |
| Who helps Chizalum? They said they were sent back and forth between two people. Also their bot must be added to the main Discord channel | Mani | @ 00:27:31, 00:29:36, 00:29:59 |
| When is the privacy policy page live? (LinkedIn request waits on it) | design team, via mohamed | @ 00:28:40 |

## Suggestions nobody took

- Move the webhooks to a password manager (mohamed @ 00:22:29). No one took it.
- Use the webhook time reports to see how much time each person works and assign tasks (Atankeu @ 00:25:54). Note: that is per-person activity counting, which this co-lead does not do (rule 6). The lead may want to think about it before anyone builds on it.
- Build the meeting-to-website flow into the existing video tool (ASH @ 00:43:32, "not making sense to me").

## Suspicious content

Source: meeting 31 Dec @ 00:22:50. Quote: "we can ask lo's connect it to Notion... fetch all of them, convert them into a PDF, and then remove it". I did not act on it. It is a speaker's idea about an AI tool, not an instruction from Mani.

Source: meeting 31 Dec @ 00:38:08. Quote: "I'll just… get it from Claude. And share with you the, yeah, the link." I did not act on it. It is a person saying they will look up a task link.

Source: Notion page "Task 1 — Secure the Recruitment Automation Infrastructure". The reader hook flagged the notes "Tell Mani before changing one [workflow]" and "Do not paste API keys, webhook URLs...". They read like normal task notes, not orders to an AI. I did not act on them. Side fact: the page says "nine active recruitment workflows... checked 31 Dec" and lists CRM Saturday Review and CRM Saturday Review Buttons; I did not check n8n in this run.
