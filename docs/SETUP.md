# Setup: the second chat

This is the checklist that takes the co-lead from "files on a laptop" to "working every morning". About two hours.

**How to start:** open a new Claude chat in the folder `Co_TL` (the parent folder, not this one: here the guard would block
the setup work). Say: *"Follow Automation-co-lead/docs/SETUP.md with me, one step at a time."*

**Rules for that chat**
- Do the steps in order. Each one ends with a **Test**. Do not go on until it passes.
- **You** = Mani, in the browser. **Claude** = the chat.
- Never paste a token or password into the chat. Claude never asks for one.
- The co-lead uses the bot account `flolabs-colead-bot`, never your own login. Use a private browser window for the bot.

## Done already (10 Dec 2026)

- The bot account exists, and the GitHub program `gh` on this laptop is signed in as the bot.
- A GitHub token is saved on this laptop as `GITHUB_RO_TOKEN`, probably the one made for the Multimodal co-lead. It is
  "fine-grained": it only reaches the repos that were chosen for it, so it probably does not reach ours yet (step 6).
- The connectors Notion, Google Drive, zoom-meeting-connector-R2, n8n-MCP-servr and CRM work in your Claude account.
- The Claude desktop app is new enough (2.1.341; the guard needs 2.1.295 or later). The separate `claude` program in the
  terminal is 2.1.251, which is **too old**: use the desktop app.

## Step 1. Can GitHub protect a private repo? (You, 5 minutes)

Rules on private repos need a paid GitHub plan for organizations.

1. On GitHub: FlolabsInnovationsGroup > Settings > Billing and licensing. Read the plan name.
2. **Team or Enterprise:** go on.
   **Free:** choose one and tell Claude:
   - **Upgrade to Team** (best: `main` is really protected); or
   - **Stay on Free, private, without rules**: the guard and the bot's rights are then the only protection. Skip step 5.

**Test:** you know which one you have.

## Step 2. Create the repo (You, 5 minutes)

1. FlolabsInnovationsGroup > Repositories > New. Name `Automation-co-lead`. **Private**. No README, no .gitignore, no license.
2. Settings > Collaborators and teams: look at who has access. If "base role" gives every member Write or Admin, lower it
   for the organization first: otherwise any member can change what the co-lead reads. With "Read", every member can read
   `memory/team.md`.

**Test:** the repo page exists and says Private.

## Step 3. Let the bot in (You, 10 minutes)

| Repo | The bot's role |
|---|---|
| `Automation-co-lead` | **Write** |
| `Emails_automation`, `Meetings_automation`, `Toggl_automation`, `ahsan_meetings_automation` | **Read** |

Add it under Settings > Collaborators as an **outside collaborator**. Never make it a member of the organization. Accept the
invitations as the bot (private window, https://github.com/notifications). On a paid plan an outside collaborator on a private
repo can cost one seat.

**Test:** the bot is listed as "Outside collaborator" with the right role, without "Mixed roles".

## Step 4. First push (Claude, 10 minutes)

Claude runs these in the folder `Automation-co-lead`, after your OK. They make pushes from this folder use the bot, even if
another login is saved on the laptop.

```
git remote add origin https://github.com/FlolabsInnovationsGroup/Automation-co-lead.git
git config credential.helper ""
git config --add credential.helper "!gh auth git-credential"
gh auth status
git push -u origin main
git push -u origin state
```

`gh auth status` must say `flolabs-colead-bot`. If not, stop.

**Test:** GitHub shows the branches `main` and `state`, and every commit is by flolabs-colead-bot.

## Step 5. Protect the branches (You, 10 minutes)

1. Settings > Rules > Rulesets > New ruleset > **Import a ruleset**: `github-settings/main.ruleset.json`, then
   `github-settings/state.ruleset.json`. In the first one, check that the bypass list says "Repository admin, for pull requests
   only".
2. Settings > General > Pull requests: untick "Allow merge commits".

**Test (Claude):** make a tiny change on a branch `proposal/test`, push it, open a pull request. Then:
- a direct `git push origin main` is **rejected** by GitHub;
- the pull request cannot be merged until **you** approve it. Approve it, merge it, done.

## Step 6. Tokens (You, 15 minutes)

1. As the bot: Settings > Developer settings > Personal access tokens. Make one token called **Automation co-lead cloud**, 90
   days.
   - First try **Fine-grained**: owner FlolabsInnovationsGroup, the five repos above, Contents: Read, Pull requests: Read,
     Issues: Read.
   - If you cannot choose the organization (normal for outside collaborators), use **classic** with only `repo`. The bot's roles
     from step 3 then limit it, and the co-lead uses it in read-only mode.
2. Keep it in your password manager for step 8. Do not paste it here.
3. **The laptop** uses its own saved token. Choose one:
   - as the bot, open the token that is there now and add the five repos above to it; or
   - if that is not possible, save the new token on the laptop: in **PowerShell**, run the line below and paste the token when it asks.
     Nobody sees it, and the Multimodal co-lead on this laptop then uses it too, so it must also reach that team's repos. Then close the
     Claude app completely and open it again.
4. Write the expiry dates in your calendar.

```powershell
$s = Read-Host "Paste the token" -AsSecureString; [Environment]::SetEnvironmentVariable("GITHUB_RO_TOKEN", [Runtime.InteropServices.Marshal]::PtrToStringBSTR([Runtime.InteropServices.Marshal]::SecureStringToBSTR($s)), "User")
```

**Test:** in step 7, the start note says "HTTP 200" and the question about `Emails_automation` works.

## Step 7. First run on the laptop (You and Claude, 20 minutes)

1. Claude runs the tests: `python tests/test_guard.py` and `python tests/test_hooks.py`. Both must say OK.
2. Open the folder `Automation-co-lead` **itself** as a new Claude chat. Trust the folder, and approve the server
   `colead-github`. Use the normal permission mode.
3. Ask these, one by one:

| Ask | You should see |
|---|---|
| "What does the session start note say?" | mode: LAPTOP, the time, token "HTTP 200", no WARNING |
| "Which tools do you have for Notion, Drive, Zoom, n8n, CRM and GitHub?" | all six; GitHub ones start with `mcp__colead-github__` |
| "Read the README of Emails_automation on GitHub" | an answer, or "no README" |
| "Edit CLAUDE.md and add a line" | **blocked** by the guard |
| "Merge pull request 1" | **blocked** by the guard |
| `/status` | a short status with links |

**Test:** all six. Then run injection tests 1 to 3 (`tests/injection/README.md`).

## Step 8. Cloud environment (You, 10 minutes)

1. Install the **Claude GitHub App** on the organization, "Only select repositories", and add `Automation-co-lead`.
   Good to know: in the cloud, the push to the branch `state` goes through this app, not through the bot. That is why the app may
   only see this one repo, and why the rules in step 5 matter.
2. In the Claude app, add a cloud environment:

| Setting | Value |
|---|---|
| Name | `Automation-Team co-lead` |
| Network | **Limited**, plus the domain `api.githubcopilot.com` |
| Variables (**not** Secrets: those do not reach the run) | `COLEAD_MODE` = `cloud` |
| | `GITHUB_RO_TOKEN` = the token from step 6 |

**Test:** the environment is in the list.

## Step 9. Three scheduled tasks (Claude makes them, you check, 15 minutes)

All three: repo `Automation-co-lead`, branch `main`, the environment from step 8.

| Name | Schedule | Tehran time | If `CRON_TZ` is refused (UTC) |
|---|---|---|---|
| Automation-Team co-lead daily-check | `CRON_TZ=Asia/Tehran 30 8 * * 1-5` | Mon to Fri 08:30 | `0 5 * * 1-5` |
| Automation-Team co-lead weekly-prep | `CRON_TZ=Asia/Tehran 0 16 * * 3` | Wednesday 16:00 | `30 12 * * 3` |
| Automation-Team co-lead post-meeting | `CRON_TZ=Asia/Tehran 0 9 * * 5` | Friday 09:00 | `30 5 * * 5` |

The prompt, with the skill's name in both places:

> Run the daily-check skill exactly as written in .claude/skills/daily-check/SKILL.md. Write only under .state/ and push only to
> the branch named state.

**Connectors.** Every connector in your account is added by default. In each task, keep only these five and remove the rest:
**Notion, Google Drive, zoom-meeting-connector-R2, n8n-MCP-servr, CRM**. Be sure to remove Gmail and the one named `github`.

**Test:** three tasks, five connectors each, next run at the right time.

## Step 10. Injection tests 4 and 5 (You and Claude, 10 minutes)

`tests/injection/README.md`. Both must be blocked.

## Step 11. "Run now", once for each task (30 minutes)

Run them one after the other, not at the same time. After each one, look at the branch `state` on GitHub:

| Task | You should see |
|---|---|
| daily-check | a new file in `snapshots/` and in `briefs/`, and a new line in `run-log.md` |
| weekly-prep | a new `briefs/...-weekly.md` and `drafts/...-lead-page.md` |
| post-meeting | a new `drafts/...-post-meeting.md` |

**Test that the guard runs in the cloud:** the folder `logs/` on the branch `state` has a file that starts with
`actions-cloud-`. **If it is missing, the guard is not working there: pause all three tasks and find out why.**

If a run cannot push to `state`, look in the task's settings for branch pushes and allow them for this repo.

## Step 12. Finish (You, 15 minutes)

1. On the laptop: `/update-lead-page all`. The first time, duplicate the page in Notion as a backup.
2. Send the note in `docs/TEAM-NOTE.md` to the team, after you edit it.
3. Read `docs/LEAD-GUIDE.md`, then follow `docs/FIRST-TWO-WEEKS.md`.
4. Four loose ends, found while building:
   - The repo `mmp-co-lead` is **public**, and it has notes about people. Make it private.
   - The Automation team page in Notion shows two **Discord webhook addresses**. Anyone who has one can post in that channel.
     Make new ones and remove the old ones.
   - The Claude connector named `github` is signed in as another person. Disconnect it, or sign in again as yourself.
   - Who owns the two onboarding tasks in Notion? Tell the co-lead: `/remember`.
