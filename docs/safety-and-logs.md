# Safety and logs

## What it asks about

| Goes ahead | Asks you first |
|---|---|
| Editing, running, testing, committing | Merging, or pushing straight to the main branch |
| Pushing a working branch | Force-pushing, or pushing tags |
| Opening a pull request for that branch | Deploying, releasing, or publishing |
| | Deleting files, folders, branches, worktrees, or data |
| | Sending a message or posting a comment |

Deletes are saved up and asked about once, with the exact list. Removing lines from a file counts as editing.

If you say no, it drops that action and says so in the report.

## How it's enforced

Two layers do this:

1. **Instructions.** The orchestrator and its subagents are told the rules above.
2. **A guard.** This is a small script that Claude Code runs before each command. When a command matches the right-hand column, you get a permission prompt, even in auto mode.

The guard switches on when you type `/orchestrate` and stays on until that chat ends. It covers subagents too. In a chat where you never typed `/orchestrate`, it does nothing. `/arena`, `/swarm`, and the other commands don't switch it on by themselves, so there the instructions and your own permission settings apply.

The guard only adds questions. It never approves anything, so your own permission settings still decide the rest. If you use a mode that asks about every command, you'll still be asked about pushes. To stop that, add `Bash(git push *)` to your allowed commands. The guard will still ask about pushes to the main branch and force-pushes.

## What it can't catch

The guard reads commands. It recognizes the usual ways to merge, deploy, and delete, including inside `bash -c`, pipes, and short inline scripts. It is not a sealed box:

- A script file that deletes things internally looks like any other script.
- Emptying a file counts as editing it, so it isn't questioned.
- A deploy tool it doesn't know may go through.
- A service that deploys when you push a branch still will.

It can also ask about something harmless. Saying yes is fine then.

Keep the protections you'd want anyway, such as branch protection on GitHub and backups.

## The log

Every command in the tables above that touches a push, pull request, merge, deploy, delete, or message is written to one file on your computer:

```
~/.claude/helmloom/activity.jsonl
```

Each line has the time, the project, which agent ran the command, the command, and one of four events:

| Event | Meaning |
|---|---|
| `asked` | You were asked |
| `free` | No question was needed |
| `ran` | It ran |
| `failed` | It ran and returned an error |

`asked` without a later `ran` or `failed` means that you said no.

The file is private to your user account, sits outside your projects so it can't be committed by accident, and is never sent anywhere. Common forms of passwords and tokens are replaced with `***`. That is a best effort, so read the file before you share it. It grows until you delete it.

Each report lists the logged commands from that task. To read the last 20 yourself:

```bash
tail -n 20 ~/.claude/helmloom/activity.jsonl
```

## Requirements

The guard needs `python3`. Without it, the guard asks about any command that mentions a risky word, and it can't keep the log.
