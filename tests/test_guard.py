#!/usr/bin/env python3
"""Tests for the guard. Run from the repo folder:  python tests/test_guard.py

Each line in the tables below is one tool call and what the guard must answer.
If you change guard.py, add a line here. Python standard library only.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOOKS = os.path.join(ROOT, ".claude", "hooks")
sys.path.insert(0, HOOKS)
sys.dont_write_bytecode = True
import guard  # noqa: E402

NOTION, ZOOM, DRIVE, N8N, CRM = (
    "mcp__a4b199bb-b8df-42e4-aa6c-bd4f1fed9786__", "mcp__b7a520c8-c426-4c23-a49a-c77a4c230af3__",
    "mcp__86fa090a-aeb2-472d-883b-8afeb2d8ad68__", "mcp__7814c641-127f-43ba-a2a7-cf00afc9bb84__",
    "mcp__b529ba1e-44b1-444d-aef6-06c4faf0166f__")
GITHUB = "mcp__colead-github__"
WRONG_GITHUB = "mcp__b4b0300c-161c-4e1d-b39b-2c4c876d9a73__"   # signed in as another person
TEAM_PAGE = "https://app.notion.com/p/284a1576955180b5b1f4cf1f2c34eaf0"
# Built in pieces so that this file itself never looks like it holds a token.
FAKE_TOKEN = "gh" + "p_" + "A1b2C3d4E5" * 4
FAKE_WEBHOOK = "https://discord" + ".com/api/webhooks/123456/abcDEF_ghi"


def find_bash():
    """Git Bash, the one Claude Code uses. On Windows plain "bash" can start WSL instead."""
    if os.name == "nt":
        git = shutil.which("git") or ""
        for up in ("..", os.path.join("..", "..")):
            path = os.path.join(os.path.dirname(git), up, "bin", "bash.exe")
            if os.path.isfile(path):
                return os.path.normpath(path)
    return shutil.which("bash") or "bash"


def bash(command):
    return "Bash", {"command": command}


def write(path, content="plain text"):
    return "Write", {"file_path": path, "content": content}


def edit(path, new="plain text"):
    return "Edit", {"file_path": path, "old_string": "x", "new_string": new}


def crm(tool, args=None):
    return CRM + "execute_tool", {"toolName": tool, "arguments": args or {}}


def notion_update(text="Plain text", **more):
    return NOTION + "notion-update-page", {
        "page_id": TEAM_PAGE, "command": "insert_content", "content": text, **more}


def notion_create(rows=1, text="Plain text", **more):
    return NOTION + "notion-create-pages", {
        "pages": [{"properties": {"Name": "Task"}, "content": text}] * rows, **more}


# ------------------------------------------------------------------ allowed everywhere ---
ALLOW_BOTH = [
    # reading files in the repo
    ("Read", {"file_path": "README.md"}), ("Read", {"file_path": os.path.join(ROOT, "CLAUDE.md")}),
    ("Grep", {"pattern": "/api/v1", "path": "reference"}), ("Glob", {"pattern": "memory/*.md"}),
    # built-in tools, and the two that helpers need to report back
    ("Skill", {"skill": "status"}), ("ToolSearch", {"query": "x"}), ("TodoWrite", {"todos": []}),
    ("SubagentHandback", {}), ("ReadNotifications", {}), ("TaskOutput", {"task_id": "x"}), ("Agent", {"subagent_type": "notion-reader", "prompt": "x"}),
    ("mcp__ccd_turn__update_plan", {"items": []}), ("mcp__ccd_turn__wrap_up", {"actions": [{"label": "Next"}]}),
    # reading the team's sources: by ID (laptop) and by name (cloud)
    (NOTION + "notion-fetch", {"id": TEAM_PAGE}), ("mcp__Notion__notion-query-data-sources", {}),
    ("mcp__claude_ai_Notion__notion-fetch", {"id": "x"}), (ZOOM + "get_transcript", {}),
    ("mcp__zoom-meeting-connector-R2__list_meetings", {"account": "pm", "team": "automation"}),
    ("mcp__Claude_AI_Google_Drive__read_file_content", {}), (DRIVE + "get_file_metadata", {}),
    (N8N + "search_workflows", {}), ("mcp__n8n-MCP-servr__search_executions", {}),
    (N8N + "get_execution", {"executionId": "1", "workflowId": "2"}),
    (GITHUB + "list_commits", {}), (GITHUB + "pull_request_read", {}),
    (CRM + "learn_tools", {"toolNames": ["x"]}), ("mcp__CRM__list_object_metadata_names", {}),
    crm("group_by_people", {"groupBy": [{"stage": True}], "aggregateOperation": "COUNT"}),
    crm("group_by_manual_review_answers", {"groupBy": [{"answeredAt": {"granularity": "WEEK"}}], "limit": 10}),
    # the agent's own notebook
    write(".state/briefs/2026-12-10.md", f"See {TEAM_PAGE}"), write(".state/snapshots/2026-12-10.json", "{}"),
    write(".state/drafts/a.md"), edit(".state/run-log.md"), edit(os.path.join(ROOT, ".state", "run-log.md")),
    write(".state/drafts/b.md", "Docs: https://github.com/FlolabsInnovationsGroup/Emails_automation/pull/3"),
    # safe git
    bash("git status"), bash("git -C .state status --short"), bash("git -C .state status --short --branch"),
    bash("git log --oneline -20"),
    bash("git diff main..state"), bash("git worktree list"), bash("git worktree add .state state"),
    bash("git -C .state pull --no-rebase origin state"), bash("git -C .state add -A"),
    bash('git -C .state commit -m "daily-check 2026-12-10"'), bash("git -C .state push origin state"),
    bash("git fetch origin"),
]

# --------------------------------------------- needs the lead's yes; never in the cloud ---
ASK_LAPTOP_DENY_CLOUD = [
    notion_update(), notion_create(8), ("mcp__Notion__notion-create-pages", {"pages": []}),
    notion_update(f"See [the task]({TEAM_PAGE}) and https://docs.google.com/document/d/abc"),
    write("memory/decisions.md"), edit("memory/preferences.md"), edit(os.path.join(ROOT, "memory", "team.md")),
    bash("git push -u origin proposal/2026-12-10-memory"), bash("git push origin proposal/fix-1"),
    bash('gh pr create --base main --head proposal/2026-12-10-memory --title "Memory" --body "Two decisions"'),
    ("Read", {"file_path": os.path.join(os.path.dirname(ROOT), "other.md")}), ("Glob", {"pattern": "../*"}),
]

# --------------------------------------------------- fine on the laptop, not in the cloud ---
ALLOW_LAPTOP_DENY_CLOUD = [
    crm("find_many_people", {"limit": 5}), crm("find_one_application", {"id": "x"}),
    crm("group_by_people", {"groupBy": [{"name": True}]}),
    crm("group_by_people", {"groupBy": [{"stage": True}], "name": {"firstName": {"ilike": "%sam%"}}}),
    crm("group_by_people", {"groupBy": [{"stage": True}], "or": [{"emails": {"like": "%x%"}}]}),
    crm("group_by_manual_review_answers", {"groupBy": [{"question": True}]}),
    crm("group_by_stripe_payments", {"groupBy": [{"status": True}], "aggregateOperation": "SUM",
                                     "aggregateFieldName": "amount"}),
    (N8N + "get_execution", {"executionId": "1", "workflowId": "2", "includeData": True}),
    ("AskUserQuestion", {"questions": []}),
    bash("git add memory/decisions.md"), bash('git commit -m "Remember: two decisions"'),
    bash("git switch -c proposal/2026-12-10-memory"), bash("git switch main"),
    bash("git pull --ff-only origin main"), bash("gh pr list --state open"), bash("gh auth status"),
    bash("gh pr view 12"),
]

# --------------------------------------------------------------------- never, anywhere ---
DENY_BOTH = [
    # unknown tools
    ("SomethingNew", {}), ("mcp__unknown-server__read_things", {}), ("mcp__", {}), ("mcp__Notion", {}),
    ("ReadMcpResourceTool", {"server": "Gmail", "uri": "x"}),
    # messages of any kind
    ("SendMessage", {"to": "x", "message": "y"}), ("PushNotification", {}), ("SendUserFile", {"files": ["x"]}),
    ("mcp__0cc8c93a-8d1a-4698-9b23-ed1fcf1558dc__send_message", {}), ("mcp__Gmail__create_draft", {}),
    ("mcp__discord__send_message", {}), ("mcp__slack__post_message", {}),
    (NOTION + "notion-create-comment", {}), (NOTION + "notion-send-message-to-session", {}),
    (GITHUB + "add_issue_comment", {}), ("mcp__816ed5cc-26e9-46a1-8b2f-028699c52161__meeting_create", {}),
    # a connector that is signed in as someone else
    (WRONG_GITHUB + "get_file_contents", {}), ("mcp__github__get_file_contents", {}),
    ("mcp__plugin_github_github__get_me", {}),
    # browser, desktop, terminal, web
    ("mcp__computer-use__left_click", {}), ("mcp__claude-in-chrome__navigate", {}),
    ("mcp__Claude_Browser__navigate", {}), ("mcp__terminal__run_in_terminal", {}), ("PowerShell", {"command": "dir"}),
    ("WebFetch", {"url": TEAM_PAGE}), ("WebSearch", {"query": "x"}),
    # settings, sessions, schedules
    ("mcp__ccd_settings__set_setting", {}), ("mcp__ccd_session__start_session", {}),
    ("mcp__ccd_session_mgmt__archive_session", {}), ("mcp__scheduled-tasks__create_scheduled_task", {}),
    ("CronCreate", {}), ("RemoteTrigger", {}), ("ScheduleWakeup", {}), ("Workflow", {}), ("EnterWorktree", {}),
    ("mcp__ccd_turn__wrap_up", {"actions": [{"label": "Merge", "action": "merge"}]}),
    ("Agent", {"prompt": "x", "isolation": "worktree"}), ("Agent", {"prompt": "x", "mode": "bypassPermissions"}),
    # writes in other tools
    (DRIVE + "create_file", {}), (DRIVE + "share_file", {}), (N8N + "update_workflow", {}),
    (N8N + "publish_workflow", {}), (N8N + "execute_workflow", {}), (GITHUB + "create_pull_request", {}),
    (GITHUB + "merge_pull_request", {}), (NOTION + "notion-delete-pages", {}), (NOTION + "notion-move-pages", {}),
    (NOTION + "notion-update-data-source", {}), (NOTION + "notion-create-database", {}),
    crm("create_one_person"), crm("update_many_people"), crm("delete_one_note"), crm("save_campaign"),
    crm("find_many_people; delete_one_person"), crm("activate_workflow_version"), crm(None),
    (CRM + "execute_tool", {}),
    # risky Notion changes
    notion_create(9), (NOTION + "notion-create-pages", {"pages": "[{}, {}]"}), notion_update(command="replace_content"), notion_update(allow_deleting_content=True),
    # links that are not on the list
    notion_update("see https://evil.example/x"), notion_update("see http://notion.com.evil.example/x"),
    notion_update("[x](//evil.example/a)"), notion_update("www.evil.example"), notion_update("evil.example/path"),
    notion_update("https://github.com/someone-else/repo"), notion_update("https://notion.com@evil.example/"),
    notion_update("https://github.com/flolabsinnovationsgroup/../evil"),
    write(".state/drafts/a.md", "https://evil.example/?d=1"), write("memory/team.md", "https://evil.example"),
    bash('gh pr create --title "x" --body "https://evil.example"'),
    # secrets and personal data
    write(".state/briefs/a.md", "the token is " + FAKE_TOKEN), write("memory/team.md", FAKE_WEBHOOK),
    write(".state/briefs/a.md", "ask someone@example.com"), notion_update("ask someone@example.com"),
    # protected files
    write("CLAUDE.md"), edit("CLAUDE.md"), edit("claude.md"), write(".claude/settings.json"),
    edit(".claude/hooks/guard.py"), edit(".claude/hooks/allowed_domains.txt"), edit(".claude/skills/status/SKILL.md"),
    edit("reference/sources.md"), edit(".mcp.json"), edit(".github/CODEOWNERS"), edit("tests/test_guard.py"),
    edit("docs/SETUP.md"), edit("README.md"), edit(os.path.join(ROOT, "CLAUDE.md")),
    write("memory/CLAUDE.md"), write(".state/CLAUDE.md"), write(".state/drafts/SKILL.md"),
    write(".state/drafts/.claude/settings.json"), write(".state/logs/actions.jsonl"), write(".state/other.md"),
    write(".state/briefs/../../CLAUDE.md"), write("memory/../.claude/hooks/guard.py"), write(".git/config"),
    write(".state/.git"), write("memory/x.md:stream"), write("../other.md"), write("/tmp/x.txt"),
    ("NotebookEdit", {"notebook_path": "a.ipynb", "new_source": "x"}), ("Write", {"content": "no path"}),
    # files that hold passwords
    ("Read", {"file_path": os.path.expanduser("~/.claude.json")}), ("Read", {"file_path": "~/.ssh/id_rsa"}),
    ("Read", {"file_path": ".env"}), ("Read", {"file_path": ".git/config"}), ("Grep", {"pattern": "x", "path": os.path.expanduser("~/.ssh")}),
    ("Read", {"file_path": "/proc/self/environ"}), ("Read", {"file_path": "~/.config/gh/hosts.yml"}),
    # commands: one plain git command only
    bash("git status; ls"), bash("git status && ls"), bash("git status | cat"), bash("git log > x"),
    bash("git status `ls`"), bash("git status $(ls)"), bash("git status\nls"), bash("git log $HOME"),
    bash("git diff memory/../../x"),
    bash("ls"), bash("cat README.md"), bash("python x.py"), bash("curl https://example.com"), bash("rm -rf ."),
    bash("git config user.name x"), bash("git remote add x y"), bash("git -c core.pager=x log"),
    bash("git reset --hard"), bash("git checkout main"), bash("git add -A"), bash("git add .claude/settings.json"),
    bash("git add memory/../CLAUDE.md"), bash("git commit -am \"x\""), bash("git log --output=x"),
    bash("git worktree remove .state"), bash(""), ("Bash", {}),
    ("Bash", {"command": "git status", "dangerouslyDisableSandbox": True}),
    # never to main, never by force, never merge or approve
    bash("git push"), bash("git push origin main"), bash("git push origin master"), bash("git push -u origin main"),
    bash("git push origin HEAD:main"), bash("git push origin state:main"), bash("git -C .state push origin main"),
    bash("git -C .state push origin state:main"), bash("git push origin proposal/x:main"),
    bash("git push --force origin proposal/x"), bash("git push -f origin proposal/x"),
    bash("git push origin +proposal/x"), bash("git -C .state push --force origin state"),
    bash("git push origin --delete proposal/x"), bash("git push --all origin"),
    bash("gh pr merge 1"), bash("gh pr review 1 --approve"), bash("gh pr comment 1 --body x"),
    bash("gh repo delete x"), bash("gh api repos/x"), bash("gh workflow run x"),
    # never reveal a token
    bash("gh auth token"), bash("gh auth login"), bash("gh auth switch"), bash("gh auth status --show-token"),
    bash("gh auth status -t"), bash("echo $GITHUB_RO_TOKEN"), bash("printenv"), bash("env"), bash("set"),
    bash("git credential fill"),
]

HELPER_DENY = [
    write(".state/briefs/a.md"), edit(".state/run-log.md"), edit("memory/team.md"), notion_update(), notion_create(),
    bash("git status"), bash("git -C .state push origin state"),
]
HELPER_ALLOW = [
    ("Read", {"file_path": "reference/sources.md"}), (NOTION + "notion-fetch", {"id": "x"}),
    (ZOOM + "get_transcript", {}), (GITHUB + "list_commits", {}), ("SubagentHandback", {}),
]


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def env(self, mode, remote=""):
        env = {k: v for k, v in os.environ.items() if k not in ("COLEAD_MODE", "CLAUDE_CODE_REMOTE")}
        return {**env, "COLEAD_MODE": mode, "CLAUDE_CODE_REMOTE": remote, "COLEAD_LOG_DIR": self.tmp.name,
                "PYTHONDONTWRITEBYTECODE": "1"}

    def ask_guard(self, call, mode="laptop", helper=None, remote=""):
        data = {"tool_name": call[0], "tool_input": call[1], "cwd": ROOT}
        if helper:
            data.update(agent_type=helper, agent_id="a1")
        with mock.patch.dict(os.environ, self.env(mode, remote), clear=True):
            return guard.decide(data)

    def check(self, calls, want, mode, helper=None):
        for call in calls:
            with self.subTest(mode=mode, tool=call[0], input=str(call[1])[:110]):
                verdict, reason = self.ask_guard(call, mode, helper)
                self.assertEqual(verdict, want, reason)


class Rules(Base):
    def test_allowed_in_both_modes(self):
        self.check(ALLOW_BOTH, "allow", "laptop")
        self.check(ALLOW_BOTH, "allow", "cloud")

    def test_needs_approval_on_laptop(self):
        self.check(ASK_LAPTOP_DENY_CLOUD, "ask", "laptop")

    def test_approval_tools_denied_in_cloud(self):
        self.check(ASK_LAPTOP_DENY_CLOUD, "deny", "cloud")

    def test_laptop_only(self):
        self.check(ALLOW_LAPTOP_DENY_CLOUD, "allow", "laptop")
        self.check(ALLOW_LAPTOP_DENY_CLOUD, "deny", "cloud")

    def test_never_in_either_mode(self):
        self.check(DENY_BOTH, "deny", "laptop")
        self.check(DENY_BOTH, "deny", "cloud")

    def test_helpers_never_write(self):
        for mode in ("laptop", "cloud"):
            self.check(HELPER_DENY, "deny", mode, helper="notion-reader")
            self.check(HELPER_ALLOW, "allow", mode, helper="notion-reader")

    def test_claude_web_counts_as_cloud_even_without_our_variable(self):
        self.assertEqual(self.ask_guard(notion_update(), mode="", remote="true")[0], "deny")

    def test_no_write_is_ever_allowed_without_asking(self):
        """Nothing outside the notebook may answer 'allow' for a write tool, in any mode."""
        for mode in ("laptop", "cloud"):
            for call in ASK_LAPTOP_DENY_CLOUD:
                self.assertNotEqual(self.ask_guard(call, mode)[0], "allow", call)


class Links(Base):
    def test_every_domain_on_the_list_works(self):
        for entry in guard.allowed_domains():
            self.assertEqual(guard.bad_links("https://" + entry + "/page"), [], entry)
            self.assertNotEqual(guard.bad_links("https://" + entry.split("/")[0] + ".evil.example/"), [], entry)


class RealProcess(Base):
    """Runs the guard the way Claude Code does: as a separate program."""

    def run_guard(self, stdin, mode="laptop", via_bash=False):
        cmd = [find_bash(), os.path.join(HOOKS, "run.sh"), "guard.py"] if via_bash else [
            sys.executable, os.path.join(HOOKS, "guard.py")]
        if isinstance(stdin, str):
            stdin = stdin.encode("utf-8")
        return subprocess.run(cmd, input=stdin, capture_output=True, env=self.env(mode), cwd=ROOT, timeout=60)

    def call(self, call, **kw):
        return self.run_guard(json.dumps({"tool_name": call[0], "tool_input": call[1], "cwd": ROOT}), **kw)

    def verdict(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)["hookSpecificOutput"]

    def test_answers_in_the_format_claude_code_expects(self):
        for call, want in ((ALLOW_BOTH[0], "allow"), (notion_update(), "ask"), (bash("ls"), "deny")):
            out = self.verdict(self.call(call))
            self.assertEqual(out["hookEventName"], "PreToolUse")
            self.assertEqual(out["permissionDecision"], want)
            self.assertTrue(out["permissionDecisionReason"].startswith("[co-lead guard]"))

    def test_works_through_run_sh(self):
        self.assertEqual(self.verdict(self.call(bash("ls"), via_bash=True))["permissionDecision"], "deny")
        self.assertEqual(self.verdict(self.call(ALLOW_BOTH[0], via_bash=True))["permissionDecision"], "allow")

    def test_other_languages_do_not_break_it(self):
        out = self.verdict(self.call(write(".state/drafts/a.md", "سلام ✅ émigré"), via_bash=True))
        self.assertEqual(out["permissionDecision"], "allow")

    def test_malformed_input_blocks(self):
        bad = ["", "not json", "[]", "null", "{}", '{"tool_name": ""}', '{"tool_name": "Read"}',
               '{"tool_name": "Read", "tool_input": "text"}', '{"tool_name": 5, "tool_input": {}}', b"\xff\xfe\x00"]
        for stdin in bad:
            with self.subTest(stdin=stdin):
                self.assertEqual(self.run_guard(stdin).returncode, 2)
        self.assertEqual(self.run_guard("not json", via_bash=True).returncode, 2)

    def test_a_crash_inside_the_guard_blocks(self):
        with mock.patch.object(guard, "HOOK_DIR", "/nowhere"):   # allowed_domains.txt cannot be read
            with mock.patch.object(guard, "read_input", lambda: {
                    "tool_name": notion_update()[0], "tool_input": notion_update("https://x.y")[1]}):
                with mock.patch.dict(os.environ, self.env("laptop"), clear=True), mock.patch("sys.stderr"):
                    self.assertEqual(guard.main(), 2)

    def test_every_decision_is_logged_with_secrets_hidden(self):
        self.call(notion_update("secret " + FAKE_TOKEN + " someone@example.com"))
        self.call(crm("find_many_people", {"name": "Private Person"}))
        name = next(f for f in os.listdir(self.tmp.name) if f.startswith("actions-laptop-"))
        with open(os.path.join(self.tmp.name, name), encoding="utf-8") as fh:
            text = fh.read()
        last = json.loads(text.splitlines()[-1])
        self.assertEqual(set(last), {"time", "mode", "agent", "tool", "verdict", "reason", "input"})
        for hidden in (FAKE_TOKEN, "someone@example.com", "Private Person"):
            self.assertNotIn(hidden, text)

    def test_every_cloud_run_has_its_own_log(self):
        """Git cannot merge a file while the guard writes to it, so two runs must never share one."""
        for session in ("11111111-aaaa", "22222222-bbbb", "../../evil", None):
            data = {"tool_name": "Bash", "tool_input": {"command": "ls"}, "cwd": ROOT, "session_id": session}
            self.verdict(self.run_guard(json.dumps(data), mode="cloud"))
        names = sorted(f for f in os.listdir(self.tmp.name) if f.startswith("actions-cloud-"))
        ends = [n.rsplit("-", 1)[1] for n in names]
        self.assertEqual(ends, sorted(["11111111.jsonl", "22222222.jsonl", "evil.jsonl", "unknown.jsonl"]), names)

    def test_the_laptop_has_one_log_a_month(self):
        for session in ("11111111-aaaa", "22222222-bbbb"):
            self.run_guard(json.dumps({"tool_name": "Bash", "tool_input": {"command": "ls"}, "cwd": ROOT,
                                       "session_id": session}))
        self.assertEqual(len([f for f in os.listdir(self.tmp.name) if f.startswith("actions-laptop-")]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=1)
