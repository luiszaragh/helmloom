#!/usr/bin/env python3
"""helmloom guard.

Reads one Claude Code hook payload on stdin, decides whether the tool call
merges, deploys, deletes, or messages someone, and does two things about it:

- asks the user first, for everything except a normal push to a working branch
  and opening that branch's pull request
- writes one line to ~/.claude/helmloom/activity.jsonl

It only ever adds a question. It never approves a call, so the user's own
permission settings still apply to everything it lets through.

Usage (see hooks/hooks.json and skills/orchestrate/SKILL.md):
  guard.py main pre|post|fail       hook attached to /orchestrate
  guard.py subagent pre|post|fail   hook for subagents of the same chat
  guard.py end                      chat ended, switch the guard off
  guard.py show <session-id>        print this chat's log lines
"""

import json
import os
import re
import shlex
import subprocess
import sys
import time
from collections import namedtuple

HOME = os.environ.get("HELMLOOM_HOME") or os.path.expanduser("~/.claude/helmloom")
LOG = os.path.join(HOME, "activity.jsonl")
ACTIVE = os.path.join(HOME, "active")
STALE_SECONDS = 14 * 24 * 3600

# verdict is "ask" or "free". "free" is logged but not questioned.
Finding = namedtuple("Finding", "kind verdict why")


def ask(kind, why):
    return [Finding(kind, "ask", why)]


def free(kind, why):
    return [Finding(kind, "free", why)]


# ---------------------------------------------------------------------------
# Splitting a shell command line into simple commands
# ---------------------------------------------------------------------------

PUNCTUATION = ";|&()\n"
SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "fish"}
INTERPRETERS = {"python", "python3", "node", "deno", "bun", "ruby", "perl", "php"}
HEREDOC = re.compile(
    r"<<-?[ \t]*(?P<q>['\"]?)(?P<tag>\w+)(?P=q)(?P<rest>[^\n]*)\n(?P<body>.*?)(?:\n[ \t]*(?P=tag)(?=\s|\)|$)|\Z)",
    re.S,
)


def program_before(text, index):
    """Name of the program that receives a heredoc starting at index."""
    line = text[:index].rsplit("\n", 1)[-1]
    segment = re.split(r"[;|&(]", line)[-1].split()
    for word in segment:
        if "=" in word or word in WRAPPERS:
            continue
        return os.path.basename(word)
    return ""


def take_heredocs(text):
    """Remove heredoc bodies. Return the text and the bodies that get executed."""
    executed = []

    def replace(match):
        program = program_before(text, match.start())
        body = match.group("body")
        if program in SHELLS or program in INTERPRETERS or program in SQL_CLIENTS:
            executed.append((program, body))
        elif not match.group("q"):
            executed.extend(("sh", s) for s in substitutions(body))
        return match.group("rest")

    return HEREDOC.sub(replace, text), executed


def substitutions(text):
    """Return the contents of $(...) and `...` that sit outside single quotes."""
    found, i, single, double = [], 0, False, False
    while i < len(text):
        c = text[i]
        if c == "\\" and not single:
            i += 2
            continue
        if c == "'" and not double:
            single = not single
        elif c == '"' and not single:
            double = not double
        elif not single and text.startswith("$(", i) and not text.startswith("$((", i):
            depth, j = 1, i + 2
            while j < len(text) and depth:
                depth += {"(": 1, ")": -1}.get(text[j], 0)
                j += 1
            found.append(text[i + 2 : j - 1 if depth == 0 else j])
            i = j
            continue
        elif not single and c == "`":
            j = text.find("`", i + 1)
            if j > 0:
                found.append(text[i + 1 : j])
                i = j
        i += 1
    return found


REDIRECT = re.compile(r"^\d*(?:>>?\|?|<{1,3})(.*)$", re.S)


def drop_redirects(words):
    """Remove `>file`, `2> file` and the like, so a file never looks like an argument."""
    kept, skip = [], False
    for word in words:
        match = REDIRECT.match(word)
        if skip:
            skip = False
        elif match:
            skip = not match.group(1)
        else:
            kept.append(word)
    return kept


def simple_commands(text):
    """Split into lists of words, one list per simple command. Raises ValueError."""
    # `2>&1` and `&>` contain an "&" that does not end the command.
    text = re.sub(r"&>>?", " > ", re.sub(r"\d*[<>]&(\d+-?|-)", " ", text))
    lexer = shlex.shlex(text, posix=True, punctuation_chars=PUNCTUATION)
    lexer.whitespace, lexer.whitespace_split, lexer.commenters = " \t\r", True, ""
    commands, current, comment = [], [], False
    for word in lexer:
        if word and all(c in PUNCTUATION for c in word):
            comment = comment and "\n" not in word
            if current:
                commands.append(current)
            current = []
        elif comment:
            continue
        elif not current and word.startswith("#"):
            comment = True
        else:
            current.append(word)
    if current:
        commands.append(current)
    return [drop_redirects(words) for words in commands]


# Programs that run the command given as their arguments, with the options of
# theirs that take a separate value.
WRAPPERS = {
    "sudo": {"-u", "-g", "-h", "-p", "-C", "-D", "-R", "-T"},
    "doas": {"-u", "-C"},
    "env": {"-u", "-C", "-S"},
    "command": set(), "builtin": set(), "exec": {"-a"}, "nohup": set(),
    "time": {"-f", "-o"}, "nice": {"-n"}, "stdbuf": {"-i", "-o", "-e"},
    "timeout": {"-s", "-k"}, "gtimeout": {"-s", "-k"}, "caffeinate": {"-t", "-w"},
    "xargs": {"-n", "-I", "-P", "-L", "-d", "-s", "-E", "-a"},
    "npx": {"-p", "--package"}, "bunx": set(), "pnpx": set(),
    "if": set(), "then": set(), "else": set(), "elif": set(), "do": set(),
    "while": set(), "until": set(), "!": set(), "{": set(),
}
ASSIGNMENT = re.compile(r"^[A-Za-z_]\w*\+?=")


def unwrap(words):
    """Drop leading assignments and wrappers: `sudo -u x env A=1 rm f` -> `rm f`."""
    while words:
        if ASSIGNMENT.match(words[0]):
            words = words[1:]
            continue
        name = os.path.basename(words[0])
        if name in ("npm", "pnpm", "yarn") and words[1:2] and words[1] in ("exec", "dlx", "x"):
            words = [w for i, w in enumerate(words[2:]) if not (i == 0 and w == "--")]
            continue
        if name not in WRAPPERS:
            return words
        if name == "command" and words[1:2] and words[1] in ("-v", "-V"):
            return []
        takes_value, words = WRAPPERS[name], words[1:]
        while words and words[0].startswith("-") and words[0] != "-":
            words = words[2:] if words[0] in takes_value else words[1:]
        if name in ("timeout", "gtimeout") and words:
            words = words[1:]
    return words


# ---------------------------------------------------------------------------
# What each program does
# ---------------------------------------------------------------------------

PROTECTED = {"main", "master", "production", "prod"}


class Context:
    """Where the next command would run. `cd` and `git switch` move it."""

    def __init__(self, cwd):
        self.cwd = cwd or os.getcwd()
        self.branches = {}
        self.tags = set()

    def git(self, cwd, *args):
        try:
            done = subprocess.run(
                ("git", "-C", cwd) + args,
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=5,
            )
        except (OSError, subprocess.SubprocessError):
            return ""
        return done.stdout.decode("utf-8", "replace").strip() if done.returncode == 0 else ""

    def branch(self, cwd):
        return self.branches.get(cwd) or self.git(cwd, "symbolic-ref", "--short", "HEAD")

    def protected(self, cwd):
        head = self.git(cwd, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
        return PROTECTED | ({head.split("/", 1)[1]} if "/" in head else set())


def short_flag(args, letters):
    return any(re.match(r"^-[A-Za-z]+$", a) and set(a[1:]) & set(letters) for a in args)


def positionals(args, takes_value=()):
    out, skip = [], False
    for a in args:
        if skip:
            skip = False
        elif a in takes_value:
            skip = True
        elif not a.startswith("-"):
            out.append(a)
    return out


def on_git(args, ctx):
    cwd = ctx.cwd
    while args and args[0].startswith("-"):
        if args[0] == "-C" and len(args) > 1:
            cwd = os.path.normpath(os.path.join(cwd, os.path.expanduser(args[1])))
        args = args[2:] if args[0] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else args[1:]
    if not args:
        return []
    sub, args = args[0], args[1:]
    if sub == "push":
        return on_git_push(args, ctx, cwd)
    if sub == "merge":
        if {"--abort", "--quit"} & set(args):
            return []
        branch = ctx.branch(cwd)
        if not branch or branch in ctx.protected(cwd):
            return ask("merge", "merges into %s" % (branch or "an unknown branch"))
        return []
    if sub in ("checkout", "switch"):
        return on_git_switch(sub, args, ctx, cwd)
    if sub == "restore":
        whole = {".", ":/", "*"} & set(args)
        staged_only = ("--staged" in args or short_flag(args, "S")) and not ("--worktree" in args or short_flag(args, "W"))
        return ask("delete", "discards every uncommitted change") if whole and not staged_only else []
    if sub == "reset":
        return ask("delete", "discards uncommitted changes") if "--hard" in args else []
    if sub == "rm":
        return [] if "--cached" in args else ask("delete", "deletes files")
    if sub == "clean":
        dry = "--dry-run" in args or short_flag(args, "n")
        return [] if dry else ask("delete", "deletes untracked files")
    if sub == "branch":
        if "--delete" in args or short_flag(args, "dD"):
            return ask("delete", "deletes a branch")
        names = positionals(args)
        if names and ("--move" in args or short_flag(args, "mM")):
            if len(names) == 1 or names[0] == ctx.branch(cwd):
                ctx.branches[cwd] = names[-1]
        return []
    if sub == "tag":
        if "--delete" in args or short_flag(args, "d"):
            return ask("delete", "deletes a tag")
        ctx.tags.update(positionals(args, ("-m", "-F", "-u"))[:1])
        return []
    if sub == "worktree" and args[:1] in (["remove"], ["prune"]):
        return ask("delete", "deletes a worktree")
    if sub == "stash" and args[:1] in (["drop"], ["clear"]):
        return ask("delete", "deletes stashed work")
    if sub == "update-ref" and "-d" in args:
        return ask("delete", "deletes a git ref")
    if sub in ("filter-branch", "filter-repo") or (sub == "reflog" and args[:1] in (["expire"], ["delete"])):
        return ask("delete", "rewrites or erases git history")
    return []


def on_git_switch(sub, args, ctx, cwd):
    forced = "--force" in args or "--discard-changes" in args or short_flag(args, "f")
    whole = sub == "checkout" and {".", ":/"} & set(args)
    if forced or whole:
        return ask("delete", "discards uncommitted changes")
    if "--" in args:
        return []
    for flag in ("-b", "-B", "-c", "-C", "--create", "--force-create", "--orphan"):
        if flag in args[:-1]:
            ctx.branches[cwd] = args[args.index(flag) + 1]
            return []
    names = positionals(args)
    if names and any(
        ctx.git(cwd, "rev-parse", "--verify", "--quiet", ref + names[0])
        for ref in ("refs/heads/", "refs/remotes/origin/")
    ):
        ctx.branches[cwd] = names[0]
    return []


def on_git_push(args, ctx, cwd):
    if "--dry-run" in args or short_flag(args, "n"):
        return []
    names = positionals(args, ("-o", "--push-option", "--receive-pack", "--exec", "--repo"))
    refspecs = names[1:]
    if "--delete" in args or "--prune" in args or short_flag(args, "d") or any(r.startswith(":") for r in refspecs):
        return ask("delete", "deletes a remote branch")
    forced = any(a.startswith("--force") or a == "--mirror" for a in args) or short_flag(args, "f")
    if forced or any(r.startswith("+") for r in refspecs):
        return ask("push", "force-pushes, which can erase history on the remote")
    if {"--all", "--branches", "--tags"} & set(args) or "tag" in refspecs or any("refs/tags/" in r for r in refspecs):
        return ask("push", "pushes tags or every branch")
    current = ctx.branch(cwd)
    targets = []
    for ref in refspecs:
        target = ref.split(":", 1)[-1]
        target = target[len("refs/heads/"):] if target.startswith("refs/heads/") else target
        targets.append(current if target in ("HEAD", "@") else target)
    if not refspecs:
        mode = ctx.git(cwd, "config", "push.default")
        if mode == "matching":
            return ask("push", "pushes every matching branch")
        upstream = ctx.git(cwd, "config", "branch.%s.merge" % current) if current else ""
        targets = [upstream.replace("refs/heads/", "") if mode in ("upstream", "tracking") and upstream else current]
    if any(not t or "$" in t or "`" in t for t in targets):
        return ask("push", "pushes to a branch the guard could not identify")
    protected = ctx.protected(cwd)
    for target in targets:
        if target in ctx.tags or (
            ctx.git(cwd, "rev-parse", "--verify", "--quiet", "refs/tags/" + target)
            and not ctx.git(cwd, "rev-parse", "--verify", "--quiet", "refs/heads/" + target)
        ):
            return ask("push", "pushes the tag %s" % target)
        if target in protected:
            return ask("push", "pushes straight to %s, which has the same effect as merging" % target)
    return free("push", "pushes %s" % ", ".join(targets))


def on_gh(args, ctx):
    words = positionals(args, ("-R", "--repo", "-t", "--title", "-b", "--body", "-F", "--body-file",
                               "-B", "--base", "-H", "--head", "-X", "--method", "-f", "--field", "--raw-field",
                               "-q", "--jq", "--input", "-l", "--label", "-a", "--assignee", "-r", "--reviewer"))
    group, action = (words + ["", ""])[:2]
    if group == "api":
        return on_gh_api(args, action)
    if action in ("delete", "delete-asset"):
        return ask("delete", "deletes a GitHub %s" % group)
    if group == "pr":
        if action == "merge":
            return [] if "--disable-auto" in args else ask("merge", "merges a pull request")
        if action == "create":
            return free("pr", "opens a pull request")
        if action in ("comment", "review"):
            return ask("message", "posts on a pull request")
        if action == "close" and ("--delete-branch" in args or short_flag(args, "d")):
            return ask("delete", "closes a pull request and deletes its branch")
    if group == "issue" and action in ("create", "comment"):
        return ask("message", "posts a GitHub issue")
    if group == "release" and action in ("create", "edit", "upload"):
        return ask("deploy", "publishes a release")
    if group == "repo" and (action in ("create", "archive") or "--visibility" in args):
        return ask("deploy", "changes a GitHub repository")
    if group == "gist" and action == "create":
        return ask("deploy", "publishes a gist")
    if group == "workflow" and action == "run":
        return ask("deploy", "starts a GitHub workflow")
    return []


def on_gh_api(args, path):
    joined = " ".join(args)
    method = re.search(r"(?:^|\s)(?:-X\s*|--method[ =])([A-Za-z]+)", joined)
    sends = re.search(r"(?:^|\s)(?:-f|-F|--field|--raw-field|--input)", joined)
    method = method.group(1).upper() if method else ("POST" if sends else "GET")
    if path == "graphql":
        if re.search(r"mergePullRequest|mergeBranch|enablePullRequestAutoMerge|enqueuePullRequest", joined):
            return ask("merge", "merges through the GitHub API")
        if re.search(r"\bdelete[A-Z]\w*", joined):
            return ask("delete", "deletes through the GitHub API")
        return ask("message", "changes something through the GitHub API") if re.search(r"\bmutation\b", joined) else []
    if method == "GET":
        return []
    if method == "DELETE":
        return ask("delete", "deletes through the GitHub API")
    if re.search(r"/merges?\b", path):
        return ask("merge", "merges through the GitHub API")
    if re.search(r"/git/refs", path):
        return ask("push", "moves a branch through the GitHub API")
    if re.search(r"/(comments|reviews|replies|issues)\b", path):
        return ask("message", "posts through the GitHub API")
    if re.search(r"/(releases|dispatches|deployments)\b", path):
        return ask("deploy", "deploys through the GitHub API")
    return []


# program -> (words that deploy, words that delete)
SERVICES = {
    "netlify": ({"deploy"}, {"sites:delete"}), "fly": ({"deploy"}, {"destroy"}),
    "flyctl": ({"deploy"}, {"destroy"}), "firebase": ({"deploy"}, set()),
    "wrangler": ({"deploy", "publish"}, {"delete"}), "railway": ({"up", "deploy"}, {"down"}),
    "serverless": ({"deploy"}, {"remove"}), "sls": ({"deploy"}, {"remove"}),
    "cdk": ({"deploy"}, {"destroy"}), "pulumi": ({"up"}, {"destroy"}),
    "terraform": ({"apply"}, {"destroy"}), "tofu": ({"apply"}, {"destroy"}),
    "kubectl": ({"apply", "create", "replace", "patch", "rollout", "scale", "set"}, {"delete", "drain"}),
    "helm": ({"install", "upgrade", "rollback"}, {"uninstall", "delete"}),
    "gcloud": ({"deploy"}, {"delete"}), "az": ({"deploy", "up"}, {"delete"}),
    "heroku": ({"container:release", "pipelines:promote"}, {"apps:destroy", "pg:reset"}),
    "supabase": ({"push", "deploy"}, {"reset", "delete"}),
    "prisma": ({"deploy"}, {"reset"}), "eas": ({"submit", "update"}, set()),
    "docker-compose": ({"push"}, {"rm"}), "docker": ({"push"}, {"rm", "rmi", "prune"}), "podman": ({"push"}, {"rm", "rmi", "prune"}),
    "cargo": ({"publish"}, set()), "gem": ({"push"}, {"yank"}), "twine": ({"upload"}, set()),
    "poetry": ({"publish"}, set()), "uv": ({"publish"}, set()), "mvn": ({"deploy"}, set()),
    "rails": (set(), {"db:drop", "db:reset"}), "rake": ({"release"}, {"db:drop", "db:reset"}),
    "ansible-playbook": (None, set()), "fastlane": (None, set()),
}
SCRIPT_DEPLOYS = re.compile(r"(^|[:_\-/])(deploy|release|publish)($|[:_\-])", re.I)
SCRIPT_DELETES = re.compile(
    r"(^|[:_\-/])(destroy|teardown|nuke|clean|purge|wipe|(db|database)[:_\-](reset|drop)|(reset|drop)[:_\-](db|database))($|[:_\-])", re.I)
DELETERS = {"rm", "rmdir", "unlink", "shred", "srm", "trash", "dropdb"}
MAILERS = {"mail", "mailx", "sendmail", "mutt", "msmtp"}
SQL_CLIENTS = {"psql", "mysql", "mariadb", "sqlite3", "duckdb", "mongosh", "mongo", "redis-cli", "clickhouse-client"}
SQL_DELETES = re.compile(
    r"\b(drop\s+(table|database|schema|index|view|column|role|user|collection)|truncate|delete\s+from|"
    r"flushall|flushdb|unlink|del)\b|deleteMany|deleteOne|dropDatabase|\.drop\(", re.I)
CODE_DELETES = re.compile(
    r"rmtree|os\.(remove|unlink|rmdir)|\.unlink\(|rmSync|unlinkSync|rmdirSync|fs(/promises)?\W+(rm|unlink|rmdir)\(|"
    r"\brimraf|FileUtils\.rm|File\.delete|Deno\.remove|\bunlink\s*[(\"'$]", re.I)
MESSAGE_HOSTS = re.compile(
    r"hooks\.slack\.com|slack\.com/api/chat|discord(app)?\.com/api/webhooks|api\.telegram\.org|api\.twilio\.com|"
    r"api\.sendgrid\.com|api\.resend\.com|api\.mailgun\.net|api\.postmarkapp\.com", re.I)


def on_service(name, args):
    deploys, deletes = SERVICES[name]
    words = set(positionals(args))
    if deletes & words:
        return ask("delete", "%s deletes something" % name)
    if deploys is None or deploys & words:
        return ask("deploy", "%s changes something live" % name)
    if name in ("docker", "docker-compose", "podman") and "down" in words and ("--volumes" in args or short_flag(args, "v")):
        return ask("delete", "deletes container volumes")
    return []


def on_package_manager(args):
    words = positionals(args, ("--prefix", "-C", "--dir", "--filter", "-w", "--workspace"))
    if not words:
        return []
    if words[0] == "publish":
        return ask("deploy", "publishes a package")
    if words[0] == "unpublish":
        return ask("delete", "removes a published package")
    script = words[1] if words[0] in ("run", "run-script") and len(words) > 1 else words[0]
    return on_script_name(script)


def on_script_name(script):
    if SCRIPT_DELETES.search(script):
        return ask("delete", "runs the %s script" % script)
    if SCRIPT_DEPLOYS.search(script):
        return ask("deploy", "runs the %s script" % script)
    return []


def on_vercel(args):
    words = positionals(args, ("--cwd", "--scope", "-S", "--token", "-t"))
    if words[:1] and words[0] in ("rm", "remove"):
        return ask("delete", "removes a deployment")
    if not words or words[0] in ("deploy", "promote", "rollback", "alias", "redeploy") or "--prod" in args:
        return [] if {"--help", "--version", "-h", "-v"} & set(args) else ask("deploy", "deploys with Vercel")
    return []


def on_curl(args):
    joined = " ".join(args)
    if re.search(r"(?:-X\s*|--request[ =])DELETE\b", joined, re.I):
        return ask("delete", "sends a DELETE request")
    sends = re.search(r"(?:^|\s)(?:-d|--data\S*|--json|-F|--form\S*|-X\s*POST|--request[ =]POST)", joined)
    return ask("message", "sends a message") if sends and MESSAGE_HOSTS.search(joined) else []


def on_find(args, ctx):
    if "-delete" in args:
        return ask("delete", "deletes the files it finds")
    for flag in ("-exec", "-execdir", "-ok", "-okdir", "-x", "-X", "--exec", "--exec-batch"):
        if flag in args:
            return classify_words(args[args.index(flag) + 1 :], ctx, "")
    return []


def classify_words(words, ctx, raw):
    """Findings for one simple command."""
    words = unwrap(words)
    if not words:
        return []
    name, args = os.path.basename(words[0]), words[1:]
    if name == "cd":
        target = os.path.expanduser(args[0]) if args else os.path.expanduser("~")
        ctx.cwd = os.path.normpath(os.path.join(ctx.cwd, target))
        return []
    if name in DELETERS:
        return ask("delete", "deletes files")
    if name == "git":
        return on_git(args, ctx)
    if name == "gh":
        return on_gh(args, ctx)
    if name in SHELLS or name == "eval":
        if name == "eval":
            return classify_text(" ".join(args), ctx)
        inline = [i for i, a in enumerate(args) if re.match(r"^-[a-z]*c$", a)]
        return classify_text(args[inline[0] + 1], ctx) if inline and len(args) > inline[0] + 1 else []
    if name == "ssh":
        return classify_text(" ".join(positionals(args, ("-i", "-p", "-l", "-o", "-F", "-J"))[1:]), Context("/"))
    if name in INTERPRETERS or re.match(r"^python\d", name):
        if name == "bun" and args and args[0] in ("run", "publish"):
            return on_package_manager(args)
        if "manage.py" in " ".join(args[:1]) and {"flush", "reset_db"} & set(args):
            return ask("delete", "erases a database")
        return ask("delete", "runs code that deletes files") if CODE_DELETES.search(" ".join(args)) else []
    if name in SQL_CLIENTS:
        return ask("delete", "deletes data") if SQL_DELETES.search(raw + " " + " ".join(args)) else []
    if name in ("npm", "pnpm", "yarn"):
        return on_package_manager(args)
    if name in ("make", "just", "task"):
        return [f for word in positionals(args) for f in on_script_name(word)]
    if name == "vercel":
        return on_vercel(args)
    if name in ("rimraf", "del-cli"):
        return ask("delete", "deletes files")
    if name == "aws":
        verbs = positionals(args)
        if any(re.match(r"^(delete|terminate|rm$|rb$|remove)", v) for v in verbs):
            return ask("delete", "deletes something in AWS")
        return ask("deploy", "deploys to AWS") if any("deploy" in v for v in verbs[:2]) else []
    if name in SERVICES:
        return on_service(name, args)
    if name in ("find", "fd"):
        return on_find(args, ctx)
    if name in ("curl", "http", "https", "wget"):
        return on_curl(args) if name == "curl" else (ask("delete", "sends a DELETE request") if "DELETE" in args else [])
    if name == "rsync":
        return ask("delete", "deletes files at the destination") if any(a.startswith("--del") for a in args) else []
    if name == "mv":
        return ask("delete", "moves files to the trash") if args and re.search(r"/\.?Trash\b", args[-1]) else []
    if name in MAILERS:
        return ask("message", "sends an email")
    if name == "osascript" and re.search(r"\b(send|delete)\b", " ".join(args), re.I):
        return ask("message", "sends or deletes something in a Mac app")
    if "/" in words[0]:
        return on_script_name(re.sub(r"\.\w+$", "", name))
    return []


RISKY = re.compile(
    r"(^|[\s;|&(/`])(rm|rmdir|unlink|shred|trash|git\s+(\S+\s+){0,4}(push|merge|clean|rm)|gh\s+pr\s+merge|"
    r"\w*deploy\w*|publish|delete|destroy)\b", re.I)


def classify_text(text, ctx):
    """Findings for a whole shell command line."""
    text = text.replace("\\\n", " ")
    findings = []
    text, executed = take_heredocs(text)
    for program, body in executed:
        if program in SHELLS:
            findings += classify_text(body, Context(ctx.cwd))
        elif program in SQL_CLIENTS:
            findings += ask("delete", "deletes data") if SQL_DELETES.search(body) else []
        elif CODE_DELETES.search(body):
            findings += ask("delete", "runs code that deletes files")
    for inner in substitutions(text):
        findings += classify_text(inner, Context(ctx.cwd))
    try:
        commands = simple_commands(text)
    except ValueError:
        # Unbalanced quotes. Ask when it looks risky rather than guess.
        return findings + (ask("unclear", "could not be read fully and looks risky") if RISKY.search(text) else [])
    for words in commands:
        findings += classify_words(words, ctx, text)
    return findings


READS = {"get", "list", "read", "search", "find", "fetch", "query", "view", "describe", "download", "export", "check"}
TOOL_VERBS = (
    ("delete", {"delete", "remove", "trash", "destroy", "drop", "purge", "erase", "wipe"}),
    ("merge", {"merge"}),
    ("deploy", {"deploy", "publish", "release", "promote"}),
    ("message", {"send", "post", "reply", "comment", "invite"}),
)


def classify_tool(name):
    """Findings for an MCP tool, judged by the verbs in its name."""
    action = name.split("__")[-1]
    words = [w.lower() for w in re.findall(r"[A-Z]?[a-z]+|[A-Z]+|\d+", action)]
    if not words or words[0] in READS:
        return []
    for kind, verbs in TOOL_VERBS:
        if verbs & set(words):
            return ask(kind, "the %s tool looks like it can %s something" % (action, kind))
    return []


# ---------------------------------------------------------------------------
# Log
# ---------------------------------------------------------------------------

SECRETS = [
    (re.compile(r"\b(gh[pousr]_|github_pat_|glpat-|sk-|sk_live_|sk_test_|rk_live_|xox[abeprs]-|npm_|hf_|pypi-|AIza|AKIA|ASIA)[\w\-]{8,}"), r"\1***"),
    (re.compile(r"\beyJ[\w\-]{8,}\.[\w\-]+\.[\w\-]+"), "eyJ***"),
    (re.compile(r"(?i)\b(bearer|basic|token)(\s+)[\w\-.=+/]{8,}"), r"\1\2***"),
    (re.compile(r"(://[^\s:/@]*:)[^\s@]+@"), r"\1***@"),
    (re.compile(r"(?i)([\w\-]*(?:password|passwd|pwd|secret|token|api[_\-]?key|access[_\-]?key|private[_\-]?key|credential)[\w\-]*[\"']?(?:\s*[=:]\s*|\s+)[\"']?)(?!\*\*\*)[^\s\"'&;|]{4,}"), r"\1***"),
]


def mask(text):
    for pattern, replacement in SECRETS:
        text = pattern.sub(replacement, text)
    return text if len(text) <= 2000 else text[:2000] + "..."


def write_log(payload, findings, event):
    tool = payload.get("tool_name", "")
    command = (payload.get("tool_input") or {}).get("command")
    cwd = payload.get("cwd") or ""
    entry = {
        "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "event": event,
        "action": sorted({f.kind for f in findings}),
        "why": "; ".join(sorted({f.why for f in findings})),
        "command": mask(command) if isinstance(command, str) else tool,
        "project": Context(cwd).git(cwd, "rev-parse", "--show-toplevel") or cwd,
        "agent": payload.get("agent_type") or "orchestrator",
        "session": payload.get("session_id", ""),
        "call": payload.get("tool_use_id", ""),
    }
    os.makedirs(HOME, exist_ok=True)
    handle = os.open(LOG, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        os.write(handle, (json.dumps(entry, ensure_ascii=False) + "\n").encode("utf-8"))
    finally:
        os.close(handle)


def show(session):
    """Print one line per guarded command in this chat."""
    calls, order = {}, []
    try:
        with open(LOG, encoding="utf-8") as lines:
            for line in lines:
                entry = json.loads(line)
                if entry.get("session") != session:
                    continue
                key = entry.get("call") or len(order)
                if key not in calls:
                    calls[key] = dict(entry, asked=False, outcome="did not run")
                    order.append(key)
                if entry["event"] == "asked":
                    calls[key]["asked"] = True
                elif entry["event"] in ("ran", "failed"):
                    calls[key]["outcome"] = entry["event"]
    except FileNotFoundError:
        pass
    if not order:
        print("No push, PR, merge, deploy, delete or message commands in this chat.")
    for key in order:
        e = calls[key]
        print("%s | %s | %s | %s | %s | %s" % (
            e["time"][11:19], ",".join(e["action"]), "asked you" if e["asked"] else "no question needed",
            e["outcome"], e["agent"], " ".join(e["command"].split())[:160]))


# ---------------------------------------------------------------------------
# Hook entry points
# ---------------------------------------------------------------------------

def marker(payload):
    return os.path.join(ACTIVE, re.sub(r"[^\w\-]", "_", payload.get("session_id") or "unknown"))


def switch_on(payload):
    path = marker(payload)
    if os.path.exists(path):
        return
    os.makedirs(ACTIVE, exist_ok=True)
    open(path, "w").close()
    for name in os.listdir(ACTIVE):  # left behind by chats that crashed
        old = os.path.join(ACTIVE, name)
        if time.time() - os.path.getmtime(old) > STALE_SECONDS:
            os.unlink(old)


def question(why):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": "helmloom guard: this %s. Approve it?" % why,
    }}))


def run(scope, event):
    payload = json.load(sys.stdin)
    if scope == "main":
        switch_on(payload)
    elif not payload.get("agent_id") or not os.path.exists(marker(payload)):
        return
    tool = payload.get("tool_name", "")
    if tool in ("Agent", "Task"):
        return
    findings = classify_tool(tool) if tool.startswith("mcp__") else []
    command = (payload.get("tool_input") or {}).get("command")
    if isinstance(command, str):
        findings += classify_text(command, Context(payload.get("cwd")))
    if not findings:
        return
    must_ask = [f for f in findings if f.verdict == "ask"]
    if event == "pre":
        write_log(payload, findings, "asked" if must_ask else "free")
        if must_ask:
            question(" and ".join(dict.fromkeys(f.why for f in must_ask)))
    else:
        write_log(payload, findings, "ran" if event == "post" else "failed")


def main(argv):
    if argv[:1] == ["show"]:
        return show(argv[1] if len(argv) > 1 else "")
    if argv[:1] == ["end"]:
        path = marker(json.load(sys.stdin))
        return os.unlink(path) if os.path.exists(path) else None
    scope, event = argv
    try:
        run(scope, event)
    except Exception as error:  # a broken guard must not wave a command through
        if event == "pre":
            question("could not be checked (%s: %s)" % (type(error).__name__, error))


if __name__ == "__main__":
    main(sys.argv[1:])
