---
name: remember
description: Saves something to the co-lead's long-term memory, as a proposal the lead approves. Laptop only.
argument-hint: "[what to remember]"
---

# Remember

Laptop only. Memory changes are always a proposal: the lead approves each edit, then merges a pull request.

1. Decide where it goes:

| It is | File |
|---|---|
| a decision the lead confirmed | `memory/decisions.md` (next D- number) |
| about a person: nickname, ID, skill, availability | `memory/team.md` |
| the goal, the focus, where the work stands | `memory/project-state.md` |
| something that stops work | `memory/blockers.md` (next B- number) |
| how the lead likes things, a dismissed flag | `memory/preferences.md` |
| a follow-up to check later | `memory/followups.json` (next F- number) |

2. Check it: is it true, does it have a source, is it already there, is it private? Never save applicant data, health, legal or
   personal matters, passwords or email addresses. Something the lead has not confirmed is "unverified".
   A change to how the co-lead works (CLAUDE.md, `reference/`, `.claude/`) does not go here: write it in
   `.state/drafts/config-proposals.md`.
3. Show the lead the exact old and new lines. Wait for a yes.
4. Then, one command per call:
   - `git switch -c proposal/YYYY-MM-DD-memory` (if it exists already: `git switch proposal/YYYY-MM-DD-memory`)
   - make the edits with the Edit tool
   - `git add memory`
   - `git commit -m "Remember: <a few words>"`
   - `git push -u origin proposal/YYYY-MM-DD-memory`
   - `gh pr create --base main --head proposal/YYYY-MM-DD-memory --title "Remember: <a few words>" --body "<what and why>"`
   - `git switch main`
   If the start notes say LOCAL ONLY, stop after the commit and switch back to main.
5. Give the lead the link and say: "It counts once you merge it."

Also look in `.state/drafts/memory-proposals.md` for ideas from cloud runs, and offer them.
