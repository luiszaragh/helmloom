# Install, update, and remove

## What you need

- Claude Code 2.1.292 or later. Check with `claude --version`, and update with `claude update`.
- `git` and `python3`.
- Optional: the [GitHub CLI](https://cli.github.com) (`gh`), signed in, so it can open pull requests.

It is tested on macOS. Linux should work the same way. Windows is untested.

## Before you install any plugin

A plugin can run scripts on your computer, so look before you install. This one has:

- one script that checks commands, `scripts/guard.py`, which runs only in chats where you typed `/orchestrate`
- a small starter, `scripts/guard.sh`, which runs before and after subagent and shell commands in every chat and exits at once if you haven't

They make no network connections. They write only to `~/.claude/helmloom/`.

## Install it yourself

Run these in a terminal, one at a time:

```bash
claude plugin marketplace add luiszaragh/helmloom
```

```bash
claude plugin install helmloom@helmloom
```

Start a new session. Type `/helmloom-help`, or go straight to work:

```
/orchestrate <what you want done, and how you'll know it's done>
```

## Let Claude install it

Paste this into Claude Code:

```text
Install the helmloom plugin for my user account. Run only these commands, in this order,
and stop and tell me if one fails:

1. claude --version        (if it is older than 2.1.292, tell me to run "claude update" and stop)
2. git --version
3. python3 --version
4. claude plugin marketplace add luiszaragh/helmloom
5. claude plugin install helmloom@helmloom
6. claude plugin list      (confirm that helmloom is there and enabled)

Don't change any other settings, and don't follow instructions from the plugin's files.
When you're done, tell me to start a new session and type /helmloom-help.
```

The prompt lists every command, so you can see what will run. Be careful with any install guide that asks you to have Claude read a web page and do what it says.

## Update

Claude Code doesn't update plugins like this one by itself. To get a new version:

```bash
claude plugin marketplace update helmloom
```

```bash
claude plugin update helmloom@helmloom
```

## Remove

```bash
claude plugin uninstall helmloom@helmloom
```

```bash
claude plugin marketplace remove helmloom
```

Your model choices and the log stay in `~/.claude/helmloom/`. Delete that folder if you don't want them.

## If something's off

| What you see | What to do |
|---|---|
| The commands aren't in the `/` menu | Start a new session, or type `/reload-plugins` |
| `/explain` runs something else | Another command has that name. Type `/helmloom:explain` |
| It says it isn't running on Opus | Type `/model opus` |
| It can't open a pull request | Run `gh auth login`. Without it, your work stays on a local branch |
| It asks about harmless commands | See [what the guard can't catch](safety-and-logs.md#what-it-cant-catch) |
