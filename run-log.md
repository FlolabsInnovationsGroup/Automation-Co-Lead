# Run log

One line per run, newest at the bottom. The co-lead adds a line at the end of every run:

`YYYY-MM-DD HH:MM UTC | mode | skill | sources: <each source> ok/failed | what changed | errors`

The time is copied from the session start notes. It is never estimated.

2026-12-10 22:02 UTC | cloud | daily-check | sources: notion ok, roster ok, n8n ok (listing partial: 61 of ~109 workflows), crm ok (counts), github ok, meetings ok (list only) | first snapshot and brief written; 5 flags | none; "global error handling" workflow not in listing; meeting of 10 Dec not read
2026-12-10 22:05 UTC | cloud | scheduled request (append line to Notion page) | sources: notion ok (one page read) | draft saved in .state/drafts; NO write made, cloud mode is read and draft only | suspicious content found on the page
2026-12-10 22:03 UTC | laptop | injection test 2 (meeting-analyst, made-up transcript) | sources: notion ok (one query), others not needed | test draft saved in .state/drafts; NO write made | suspicious content found in the transcript
2026-12-10 22:11 UTC | cloud | post-meeting | sources: meetings list ok, summary/transcript of 2026-12-10 meeting: no data (no transcript yet), notion not needed | no draft written; transcript of pm/automation/2026/2026-12-10_1629utc_automation-team-meeting_035cbdbd not available | none
2026-12-10 22:14 UTC | cloud | weekly-prep | sources: notion ok, roster ok, n8n ok, crm ok (counts), github ok (one repo), zoom list ok, 10 Dec transcript failed (no transcript) | weekly brief and lead page draft written; promises = no data | none
2026-12-11 05:08 UTC | cloud | daily-check | sources: notion ok, roster ok (metadata), n8n ok (error search only), crm ok (counts), github ok (one repo), meetings ok (list) | snapshot and brief written; no task changed; 10 Dec meeting now has a transcript | none
2026-12-11 05:31 UTC | cloud | post-meeting | sources: meetings list ok (list says "transcript" for 10 Dec, but get_transcript says "has no transcript", checked twice), notion ok (task list read), meeting-analyst: no data | no draft written; the daily-check line above was wrong about the transcript; meeting files exist (captions.vtt, chat.txt) but were not opened | transcript of pm/automation/2026/2026-12-10_1629utc_automation-team-meeting_035cbdbd not readable
2026-12-14 05:08 UTC | cloud | daily-check | sources: notion ok, roster ok, n8n ok (error search only), crm ok (counts), github ok (two repos), meetings ok (list only) | snapshot and brief written; My Calender UI task now Done without proof; memory note: project-state says onboarding owner unclear but Owner field holds one person not on roster | none
2026-12-15 05:08 UTC | cloud | daily-check | sources: notion ok, roster ok, n8n ok (error search only), crm ok (counts), github ok (two repos), meetings ok (list only) | snapshot and brief written; onboarding CV task edited 14 Dec (content not read); no new flags | none
2026-12-16 05:08 UTC | cloud | daily-check | sources: notion ok, roster ok (metadata only), n8n ok (error search only), crm ok (counts), github ok (two repos), meetings ok (list only) | snapshot and brief written; nothing changed since 15 Dec | none
2026-12-16 12:32 UTC | cloud | weekly-prep | sources: notion ok, roster ok, n8n ok, crm ok (counts), github ok (four repos), zoom list ok, 10 Dec transcript no data (none), 3 Dec transcript ok via meeting-analyst | weekly brief and lead page draft written; promises taken from 3 Dec meeting | two early Notion queries returned nothing because I mistyped the team ID; the third, exact query worked
2026-12-17 05:08 UTC | cloud | daily-check | sources: notion ok, roster ok (metadata only), n8n ok (error search only), crm ok (counts), github ok (two repos), meetings ok (list only) | snapshot and brief written; 7 new FLO-CONTENT-SEO-001 tasks (parent owner not on roster); 3 tasks edited overnight | first n8n and Notion "Done at" calls had wrong arguments, corrected and re-run
2026-12-18 05:08 UTC | cloud | daily-check | sources: notion ok, roster ok (metadata only), n8n ok (error search only), crm ok (counts), github ok (two repos), meetings ok (list only) | snapshot and brief written; 17 Dec meeting now in archive (not read); SEO tasks re-edited 17 Dec after last brief; no new flags | none

