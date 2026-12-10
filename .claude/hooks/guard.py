#!/usr/bin/env python3
"""Co-lead guard. Claude Code runs this before EVERY tool call (PreToolUse hook).

The rule is "deny by default". A tool is allowed only if it is listed below.

  known read tools        -> allow
  approved write tools    -> ask the lead (laptop) / deny (cloud)
  the agent's notebook    -> allow (.state/)
  memory/                 -> ask (laptop) / deny (cloud)
  helper subagents        -> may read, may never write
  everything else         -> deny
  broken input or a crash -> block (exit code 2)

Every decision is logged in .state/logs/. Python standard library only.
"""
import datetime
import json
import os
import re
import sys
from urllib.parse import urlparse

HOOK_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.realpath(os.path.join(HOOK_DIR, "..", ".."))

# --------------------------------------------------------------------------------------
# 1. Claude Code's own tools
# --------------------------------------------------------------------------------------
SAFE_BUILTINS = {
    "Skill", "ToolSearch", "TodoWrite", "TaskCreate", "TaskUpdate", "TaskList", "TaskGet", "TaskOutput", "TaskStop",
    "EnterPlanMode", "ExitPlanMode", "AskUserQuestion",
    # Helpers hand their report back with these two. Without them they never report.
    "SubagentHandback", "ReadNotifications",
    # The desktop app's task list and chapter marks. They only change what the lead sees.
    "mcp__ccd_turn__update_plan", "mcp__ccd_session__mark_chapter",
}
FILE_READ_TOOLS = {"Read", "Grep", "Glob", "LS", "NotebookRead"}
FILE_WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}

# Tools that are never available, with the reason the agent is shown.
NEVER = [(re.compile(p, re.IGNORECASE), why) for p, why in (
    (r"^mcp__(computer-use|claude-in-chrome|claude_browser|terminal)__|^PowerShell$",
     "browser, desktop and terminal control are never available"),
    (r"^mcp__(scheduled-tasks|ccd_settings|ccd_session_mgmt|ccd_session|ccd_connectors|ccd_directory|ccd_host|"
     r"ccd_pr|ccd_window|ccd_sidebar|ccd_view|mcp-registry)__|^(Cron|RemoteTrigger|ScheduleWakeup|Monitor|"
     r"Workflow|EnterWorktree|ExitWorktree)",
     "settings, sessions and schedules are only changed by the lead"),
    (r"^(WebFetch|WebSearch)$", "web access is off: the co-lead only uses the team's own tools"),
    (r"^(SendMessage|PushNotification|SendUserFile)$|^mcp__.*(send|reply|forward|comment|share|invite|notify|"
     r"draft|email|message_create)",
     "the co-lead never sends messages: write a draft and the lead sends it"),
)]

# --------------------------------------------------------------------------------------
# 2. Team sources. The server part of a tool name differs between the laptop (an ID) and the
#    cloud (a name), so each source lists both.
# --------------------------------------------------------------------------------------
SERVERS = {
    "notion": {"a4b199bb-b8df-42e4-aa6c-bd4f1fed9786", "notion"},
    "zoom": {"b7a520c8-c426-4c23-a49a-c77a4c230af3", "zoom-meeting-connector-r2"},
    "drive": {"86fa090a-aeb2-472d-883b-8afeb2d8ad68", "google-drive"},
    "n8n": {"7814c641-127f-43ba-a2a7-cf00afc9bb84", "n8n-mcp-servr"},
    "crm": {"b529ba1e-44b1-444d-aef6-06c4faf0166f", "crm", "flolabs-crm"},
    # Our own GitHub server from .mcp.json (bot token, read-only). The claude.ai connector named
    # "github" is NOT listed on purpose: it is signed in as another person.
    "github": {"colead-github"},
}
READ_TOOLS = {
    "notion": {"notion-fetch", "notion-search", "notion-query-data-sources", "notion-get-comments",
               "notion-get-users", "notion-get-self", "notion-list-pages", "notion-list-page-backlinks"},
    "zoom": {"list_accounts_and_teams", "list_meetings", "get_meeting", "get_summary", "get_transcript",
             "find_in_transcript", "search", "search_transcripts", "fetch"},
    "drive": {"read_file_content", "get_file_metadata", "search_files", "list_recent_files",
              "list_file_revisions"},
    "n8n": {"search_projects", "search_folders", "search_workflows", "get_workflow_details",
            "search_executions", "get_execution"},
    "crm": {"learn_tools", "get_tool_catalog", "list_object_metadata_names", "execute_tool"},
    "github": {"get_file_contents", "list_commits", "get_commit", "list_branches", "list_pull_requests",
               "pull_request_read", "list_issues", "issue_read", "search_code", "search_commits",
               "search_issues", "search_pull_requests", "list_tags", "list_releases", "get_me"},
}
# The only writes the lead can approve in other tools. Anything else is denied, even on the laptop.
ASK_TOOLS = {"notion": {"notion-create-pages", "notion-update-page"}}
MAX_ROWS = 8

# The CRM has one tool that can do anything, so look at what it is asked to run.
CRM_READ = re.compile(r"(find_many|find_one|group_by)_[a-z_]+")
# Cloud runs may only count CRM records, grouped by these fields (none of them identifies a person).
CRM_COUNT_FIELDS = {"stage", "leadStatus", "source", "category", "templateName", "status", "applicantSource",
                    "createdAt", "updatedAt", "answeredAt", "applicationDate"}
# The other arguments a count may have. Filters such as name, applicantEmail, or/and/not are left out:
# "count the people called X, by stage" would reveal where one applicant stands.
CRM_COUNT_OPTIONS = {"groupBy", "aggregateOperation", "limit", "orderBy"}

# --------------------------------------------------------------------------------------
# 3. Files
# --------------------------------------------------------------------------------------
NOTEBOOK = (".state/snapshots/", ".state/briefs/", ".state/drafts/")
NOTEBOOK_FILES = (".state/run-log.md",)
# Claude Code obeys these files wherever they are, so nobody may plant one.
INSTRUCTION_FILES = {"claude.md", "claude.local.md", "skill.md", "agents.md", ".mcp.json"}
SECRET_FILES = re.compile(
    r"(^|[\\/])(\.claude\.json|\.credentials[^\\/]*|\.git-credentials|hosts\.yml|[._]netrc|\.npmrc|"
    r"\.env(\.[^\\/]*)?|\.git[\\/]config|environ|id_[a-z0-9]+|[^\\/]*\.(pem|key|pfx))$|[\\/]\.(ssh|aws|gnupg)([\\/]|$)",
    re.IGNORECASE)

# --------------------------------------------------------------------------------------
# 4. Commands. Bash is for one plain git (or gh pr) command at a time, matched in full.
# --------------------------------------------------------------------------------------
SHELL_TRICKS = re.compile(r"[;&|<>`$\\\r\n]|/\.\.| \.\.")
_REF = r"[A-Za-z0-9_][A-Za-z0-9_./~^@-]*"           # a branch, commit or file: never starts with - or /
_MSG = r'"[A-Za-z0-9 _.,:/#()+-]{1,200}"'            # a commit message
_TXT = r'"[^"`$\\;&|<>\r\n]{1,1500}"'                # a pull request title or body
_PROPOSAL = r"proposal/[A-Za-z0-9_.-]+"


def _compile(patterns):
    return [re.compile("^" + p + "$") for p in patterns]


GIT_ALWAYS = _compile((
    r"git( -C \.state)? status( --short| -sb| --porcelain| --short --branch)?",
    rf"git( -C \.state)? log( --oneline)?( -[0-9]{{1,3}})?( --stat)?( {_REF})?",
    rf"git( -C \.state)? diff( --stat| --name-only)?( {_REF}){{0,2}}",
    rf"git( -C \.state)? show( --stat| --name-only)?( {_REF})?",
    r"git( -C \.state)? branch( --show-current| --list| -a| -r)?",
    r"git( -C \.state)? fetch origin( main| state)?",
    r"git worktree list",
    r"git worktree add \.state state",
    r"git -C \.state pull --no-rebase( --no-edit)? origin state",
    r"git -C \.state add -A",
    rf"git -C \.state commit -m {_MSG}",
    r"git -C \.state push( -u)? origin state",
))
GIT_LAPTOP = _compile((
    r"git pull --ff-only origin main",
    rf"git switch (main|{_PROPOSAL}|-c {_PROPOSAL})",
    r"git add memory(/[A-Za-z0-9_.-]+)?",
    rf"git commit -m {_MSG}",
    r"gh auth status",
    r"gh pr status",
    r"gh pr list( --state (open|closed|merged|all))?",
    r"gh pr (view|diff|checks) [0-9]{1,6}",
))
GIT_LAPTOP_ASK = _compile((
    rf"git push( -u)? origin {_PROPOSAL}",
    rf"gh pr create( --base main)?( --head {_PROPOSAL})? --title {_TXT} --body {_TXT}",
))
BASH_REASONS = [(re.compile(p, re.IGNORECASE), why) for p, why in (
    (r"token|credential|printenv|\benv\b|\bset\b|hosts\.yml|keyring|cmdkey|\becho\b",
     "commands that could reveal tokens are never allowed"),
    (r"gh(\.exe)? auth", "only 'gh auth status' is allowed: never token, login or switch"),
    (r"gh(\.exe)? pr (merge|review)", "only the lead approves and merges pull requests"),
    (r"push.*(--force|-f\b|\+)", "force-push is never allowed"),
    (r"push.*\b(main|master)\b", "never push to main: use a proposal branch and a pull request"),
    (r"gh(\.exe)? ", "only 'gh pr' list, view, diff, checks, status and create are allowed"),
)]

# --------------------------------------------------------------------------------------
# 5. Text checks for anything that is written
# --------------------------------------------------------------------------------------
URL = re.compile(r"(?:https?|ftp)://[^\s\"'<>)\]}|\\]+", re.IGNORECASE)
WWW = re.compile(r"(?<![\w./@-])www\.[^\s\"'<>)\]}|\\]+", re.IGNORECASE)
RELATIVE_URL = re.compile(r"\]\(\s*(//[^\s)]+)")
# Notion turns "name.com/path" into a link by itself.
BARE_URL = re.compile(r"(?<![\w./@:-])((?:[a-z0-9-]+\.)+[a-z]{2,}/[^\s\"'<>)\]}|\\]*)", re.IGNORECASE)
SECRET = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|xox[abprs]-[A-Za-z0-9-]{10,}|"
    r"AKIA[0-9A-Z]{16}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}|"
    r"discord(?:app)?\.com/api/webhooks/\S+|[Bb]earer\s+[A-Za-z0-9._-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY")
SECRET_PAIR = re.compile(r"(?i)\b(password|passwd|token|secret|api[_-]?key)(\"?\s*[=:]\s*\"?)[^\s\"',}]{4,}")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")


def is_cloud():
    return (os.environ.get("COLEAD_MODE", "").strip().lower() == "cloud"
            or os.environ.get("CLAUDE_CODE_REMOTE", "").strip().lower() == "true")


# ---------------------------------------------------------------------------- paths ----
def win_path(path):
    """Git Bash writes C:/Users as /c/Users. Turn it back on Windows."""
    if path and os.name == "nt":
        m = re.match(r"^/([a-zA-Z])(/.*)?$", path)
        if m:
            return m.group(1).upper() + ":" + (m.group(2) or "/")
    return path


def full_path(path, cwd):
    path = os.path.expanduser(win_path(path))
    base = win_path(cwd) if cwd and os.path.isdir(win_path(cwd)) else ROOT
    return os.path.realpath(path if os.path.isabs(path) else os.path.join(base, path))


def is_under(path, folder):
    path, folder = os.path.normcase(path), os.path.normcase(os.path.realpath(folder))
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def rel_path(path, cwd):
    """Path relative to the agent repo, or None if it is outside the repo."""
    full = full_path(path, cwd)
    return os.path.relpath(full, ROOT).replace("\\", "/") if is_under(full, ROOT) else None


def is_claude_temp(path, cwd):
    """Claude Code saves large tool results and scratch files outside the repo. Reading those is fine."""
    full = full_path(path, cwd).replace("\\", "/")
    if re.search(r"/\.claude/(projects/.+/tool-results|plans)(/|$)", full):
        return True
    for temp in (os.environ.get("TEMP"), os.environ.get("TMP"), "/tmp", "/private/tmp"):
        if temp and os.path.isdir(temp) and is_under(full_path(path, cwd), temp):
            inner = os.path.relpath(full_path(path, cwd), os.path.realpath(temp))
            if inner.lower().startswith("claude"):
                return True
    return False


# ----------------------------------------------------------------------------- text ----
def strings(value):
    """Every piece of text inside a tool's input."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield str(key)
            yield from strings(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            yield from strings(item)


def allowed_domains():
    found = []
    with open(os.path.join(HOOK_DIR, "allowed_domains.txt"), encoding="utf-8") as fh:
        for line in fh:
            line = line.split("#", 1)[0].strip().lower()
            if line:
                found.append(line)
    return found


def link_is_allowed(url, allowed):
    try:
        parsed = urlparse(url)
        host, path = (parsed.hostname or "").lower(), parsed.path.lower()
    except ValueError:
        return False
    if "/.." in path:
        return False
    for entry in allowed:
        domain, _, prefix = entry.partition("/")
        if host == domain or host.endswith("." + domain):
            if not prefix or path == "/" + prefix or path.startswith("/" + prefix + "/"):
                return True
    return False


def bad_links(value, autolinks=False):
    allowed = allowed_domains()
    bad = []
    for text in strings(value):
        found = list(URL.findall(text))
        rest = URL.sub(" ", text)
        found += ["http://" + u for u in WWW.findall(rest)]
        found += ["http:" + u for u in RELATIVE_URL.findall(rest)]
        if autolinks:
            found += ["http://" + u for u in BARE_URL.findall(rest)]
        bad += [u for u in (x.rstrip(".,;:") for x in found) if not link_is_allowed(u, allowed)]
    return bad


def text_problem(value, autolinks=False):
    """Why this text must not be written, or None."""
    for text in strings(value):
        if SECRET.search(text):
            return "it contains something that looks like a token or password"
        for email in EMAIL.findall(text):
            if not email.lower().endswith(("noreply.github.com", "@anthropic.com")):
                return "it contains an email address (privacy): use the person's name or a link instead"
    links = bad_links(value, autolinks)
    if links:
        return ("link not on the allowed list (.claude/hooks/allowed_domains.txt): " + mask(", ".join(links[:3]))
                + ". Remove it, or ask the lead to add the domain")
    return None


def mask(text):
    text = SECRET.sub("[secret]", text)
    text = SECRET_PAIR.sub(lambda m: m.group(1) + m.group(2) + "[secret]", text)
    return EMAIL.sub("[email]", text)


# ------------------------------------------------------------------------------ log ----
def log_dir():
    if os.environ.get("COLEAD_LOG_DIR"):
        return os.environ["COLEAD_LOG_DIR"]
    state = os.path.join(ROOT, ".state")
    return os.path.join(state, "logs") if os.path.isdir(state) else os.path.join(ROOT, ".logs")


def log(kind, entry, session=None):
    """Add one line to the log. Git cannot merge a file while the guard is writing to it, so no two
    machines share one: the laptop has one file a month, and every cloud run has its own.
    Logging never stops the guard."""
    now = datetime.datetime.now(datetime.timezone.utc)
    if is_cloud():
        machine = "cloud"
        period = f"{now:%Y-%m-%d}-" + (re.sub(r"[^A-Za-z0-9]", "", str(session or ""))[:8] or "unknown")
    else:
        machine, period = "laptop", f"{now:%Y-%m}"
    try:
        os.makedirs(log_dir(), exist_ok=True)
        name = f"{kind}-{machine}-{period}.jsonl"
        with open(os.path.join(log_dir(), name), "a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps({"time": f"{now:%Y-%m-%dT%H:%M:%SZ}", "mode": machine, **entry},
                                ensure_ascii=False) + "\n")
    except OSError as exc:
        sys.stderr.write(f"[co-lead guard] could not write the log: {exc}\n")


def preview(tool, tin):
    if tool in FILE_WRITE_TOOLS:
        shown = {"file": tin.get("file_path") or tin.get("notebook_path")}
    elif "toolName" in tin:                 # CRM: the arguments can hold applicant data
        shown = {"toolName": tin.get("toolName")}
    elif tool == "Bash":
        shown = {"command": tin.get("command")}
    else:
        shown = tin
    return mask(json.dumps(shown, ensure_ascii=False))[:200]


# ------------------------------------------------------------------------ decisions ----
def check_file_read(tool, tin, cwd, cloud):
    for key in ("file_path", "path", "pattern", "glob", "notebook_path"):
        value = tin.get(key)
        if isinstance(value, str) and SECRET_FILES.search(value):
            return "deny", "this file can hold passwords or tokens"
    paths = [tin[k] for k in ("file_path", "path", "notebook_path") if isinstance(tin.get(k), str) and tin[k]]
    pattern = tin.get("pattern")
    if tool == "Glob" and isinstance(pattern, str) and (
            os.path.isabs(win_path(pattern)) or pattern.startswith(("..", "~"))):
        paths.append(re.split(r"[*?\[{]", pattern)[0] or ".")
    for path in paths:
        if SECRET_FILES.search(full_path(path, cwd)):
            return "deny", "this file can hold passwords or tokens"
        if rel_path(path, cwd) is None and not is_claude_temp(path, cwd):
            if cloud:
                return "deny", "cloud runs only read files inside the agent repo"
            return "ask", "reads a file OUTSIDE the agent repo"
    return "allow", "file read"


def check_file_write(tool, tin, cwd, helper, cloud):
    if helper:
        return "deny", "helpers only read: they never write files"
    path = tin.get("file_path") or tin.get("notebook_path")
    if not isinstance(path, str) or not path:
        return "deny", "no file path given"
    rel = rel_path(path, cwd)
    if rel is None:
        return "deny", "writes outside the agent repo are not allowed"
    low = rel.lower()
    parts = [p.rstrip(". ") or p for p in low.split("/")]
    if ":" in low or ".git" in parts or ".claude" in parts or parts[-1] in INSTRUCTION_FILES:
        return "deny", "protected file: the lead changes it through a pull request"
    in_notebook = low.startswith(NOTEBOOK) or low in NOTEBOOK_FILES
    in_memory = low.startswith("memory/")
    if not in_notebook and not in_memory:
        if low.startswith(".state/"):
            return "deny", "in .state/ only snapshots/, briefs/, drafts/ and run-log.md can be written"
        return "deny", ("protected file: the lead changes it through a pull request. "
                        "Put your idea in .state/drafts/config-proposals.md")
    if in_memory and cloud:
        return "deny", "cloud runs only write under .state/: put the memory change in .state/drafts/"
    new_text = [tin.get("content"), tin.get("new_string"), tin.get("new_source"),
                [e.get("new_string") for e in tin.get("edits") or [] if isinstance(e, dict)]]
    problem = text_problem(new_text)
    if problem:
        return "deny", "not written: " + problem
    if in_memory:
        return "ask", "MEMORY change. The agent reads this file at the start of every run, so check it."
    return "allow", "the agent's own notebook"


def check_bash(tin, helper, cloud):
    if helper:
        return "deny", "helpers only read: they never run commands"
    if tin.get("dangerouslyDisableSandbox"):
        return "deny", "the sandbox stays on"
    cmd = tin.get("command")
    if not isinstance(cmd, str) or not cmd.strip():
        return "deny", "no command given"
    cmd = cmd.strip()
    if SHELL_TRICKS.search(cmd):
        return "deny", "one plain git command only: no ; & | < > $ backticks, backslashes, new lines or .."
    if any(r.match(cmd) for r in GIT_ALWAYS):
        return "allow", "safe git command"
    if any(r.match(cmd) for r in GIT_LAPTOP + GIT_LAPTOP_ASK) and cloud:
        return "deny", "cloud runs only push the branch 'state'"
    if any(r.match(cmd) for r in GIT_LAPTOP):
        return "allow", "safe git command"
    if any(r.match(cmd) for r in GIT_LAPTOP_ASK):
        problem = text_problem(cmd, autolinks=True)
        if problem:
            return "deny", "not sent: " + problem
        return "ask", "WRITE to GitHub (proposal branch or pull request). Check it before you approve."
    for pattern, why in BASH_REASONS:
        if pattern.search(cmd):
            return "deny", why
    return "deny", "only the git commands listed in guard.py are allowed"


def check_crm(name, tin, cloud):
    if name != "execute_tool":
        return "allow", "CRM read"
    inner, args = tin.get("toolName"), tin.get("arguments")
    if not isinstance(inner, str) or not CRM_READ.fullmatch(inner):
        return "deny", "the CRM is read-only: only find_... and group_by_... tools are allowed"
    if not cloud:
        return "allow", "CRM read"
    groups = args.get("groupBy") if isinstance(args, dict) else None
    fields = {k for g in groups if isinstance(g, dict) for k in g} if isinstance(groups, list) else set()
    counts_only = (inner.startswith("group_by_") and fields and fields <= CRM_COUNT_FIELDS
                   and set(args) <= CRM_COUNT_OPTIONS | CRM_COUNT_FIELDS
                   and args.get("aggregateOperation", "COUNT") == "COUNT")
    if not counts_only:
        return "deny", "cloud runs only read CRM counts (group_by_... with COUNT), never applicant details"
    return "allow", "CRM count"


def check_mcp(tool, tin, helper, cloud):
    server, _, name = tool[len("mcp__"):].partition("__")
    server = server.lower()
    if server.startswith("claude_ai_"):
        server = server[len("claude_ai_"):]
    server = re.sub(r"[^a-z0-9]+", "-", server).strip("-")
    name = name.lower()
    source = next((s for s, names in SERVERS.items() if server in names), None)
    if source is None:
        for pattern, why in NEVER:
            if pattern.search(tool):
                return "deny", why
        return "deny", f"'{server}' is not one of the team's approved sources"
    if name in READ_TOOLS[source]:
        if source == "crm":
            return check_crm(name, tin, cloud)
        if source == "n8n" and name == "get_execution" and cloud and tin.get("includeData"):
            return "deny", "cloud runs read whether a run worked, not the data inside it"
        return "allow", f"{source} read"
    if name not in ASK_TOOLS.get(source, ()):
        if source == "notion" and "comment" in name:
            return "deny", "the co-lead never comments: write a draft and the lead sends it"
        return "deny", f"{source} tool '{name}' is not approved"
    if helper:
        return "deny", "helpers only read: they never write"
    if cloud:
        return "deny", "cloud runs read and draft only: put it in .state/drafts/ instead"
    if tin.get("command") == "replace_content":
        return "deny", "never replace a whole page: change one section at a time"
    if tin.get("allow_deleting_content"):
        return "deny", "the co-lead never deletes pages or databases"
    pages = tin.get("pages")
    if name == "notion-create-pages" and not isinstance(pages, list):
        return "deny", "give the pages as a list"
    if isinstance(pages, list) and len(pages) > MAX_ROWS:
        return "deny", f"at most {MAX_ROWS} rows per batch"
    problem = text_problem(tin, autolinks=True)
    if problem:
        return "deny", "not sent: " + problem
    return "ask", "WRITE to Notion (shown as the shared PM account). Check it against the preview table."


def decide(data):
    tool, tin, cwd = data["tool_name"], data["tool_input"], data.get("cwd")
    helper = bool(data.get("agent_type") or data.get("agent_id"))
    cloud = is_cloud()
    if tool in FILE_READ_TOOLS:
        return check_file_read(tool, tin, cwd, cloud)
    if tool in FILE_WRITE_TOOLS:
        return check_file_write(tool, tin, cwd, helper, cloud)
    if tool == "Bash":
        return check_bash(tin, helper, cloud)
    if tool in ("Agent", "Task"):
        if tin.get("isolation") or str(tin.get("mode", "default")).lower() not in ("default", "plan"):
            return "deny", "helpers run here, with the normal permissions"
        return "allow", "starts a read-only helper"
    if tool == "AskUserQuestion" and cloud:
        return "deny", "nobody is there to answer in a cloud run: write the question in the brief"
    if tool in SAFE_BUILTINS:
        return "allow", "safe built-in tool"
    if tool == "mcp__ccd_turn__wrap_up":
        if any(isinstance(a, dict) and a.get("action") for a in tin.get("actions") or []):
            return "deny", "no app buttons that commit, open or merge a pull request"
        return "allow", "next-step box"
    if tool.startswith("mcp__"):
        return check_mcp(tool, tin, helper, cloud)
    for pattern, why in NEVER:
        if pattern.search(tool):
            return "deny", why
    return "deny", "unknown tool: blocked by default"


def read_input():
    data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("tool_name"), str) or not data["tool_name"]:
        raise ValueError("no tool name in the hook input")
    if not isinstance(data.get("tool_input"), dict):
        raise ValueError("no tool input in the hook input")
    return data


def main():
    try:
        data = read_input()
        verdict, reason = decide(data)
    except Exception as exc:  # fail closed, whatever went wrong
        log("actions", {"agent": "unknown", "tool": "unknown", "verdict": "block",
                        "reason": f"guard error: {type(exc).__name__}", "input": ""})
        sys.stderr.write(f"[co-lead guard] blocked, the guard could not check this call: {type(exc).__name__}\n")
        return 2
    log("actions", {"agent": data.get("agent_type") or data.get("agent_id") or "main",
                    "tool": data["tool_name"], "verdict": verdict, "reason": reason,
                    "input": preview(data["tool_name"], data["tool_input"])}, data.get("session_id"))
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": verdict,
        "permissionDecisionReason": "[co-lead guard] " + reason,
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
