# helmloom

An orchestrator for [Claude Code](https://code.claude.com/docs) that runs only when you call it.

Type `/orchestrate` and a task. It picks a step-by-step playbook, hands work to subagents when that helps, has a fresh reviewer try to break the result, and reports back with evidence. It asks before it merges, deploys, deletes, or messages anyone, and it keeps a log of those commands.

```
/orchestrate The export button does nothing on the reports page. Fix it and open a pull request.
```

When it's done, `/explain` walks you through what changed, how it works, why it was done that way, and what could break, without assuming you know the jargon.

![How one run works. Your task goes to a playbook, then work, review, the guard and a report. A searcher, a coder and a reviewer help when needed. A proven problem goes from review back to work, at most twice.](docs/images/run.svg)

The helpers are subagents: separate Claudes, each started for one job. The orchestrator uses them only when they earn their cost.

## Install

You need Claude Code 2.1.292 or later, `git`, and `python3`. Run these in a terminal:

```bash
claude plugin marketplace add luiszaragh/helmloom
```

```bash
claude plugin install helmloom@helmloom
```

Start a new session and type `/helmloom-help`.

You can also [have Claude install it for you](docs/install.md#let-claude-install-it).

## Who does what

Effort is how long a model thinks before it answers. `/helmloom-setup` changes the coder, reviewer, and searcher.

![Models and effort. Orchestrator: Opus, high. Coder: Opus, high, or extra high for hard work. Reviewer: Opus, medium, or high for hard work. Searcher: Sonnet, medium. Comment reviewer: Opus, medium.](docs/images/roles.svg)

## What it asks about

From the moment you type `/orchestrate` until that chat ends, a guard checks each command, including the ones subagents run. It only adds questions and never approves anything for you. It has [limits](docs/safety-and-logs.md#what-it-cant-catch), so keep your backups and branch protection.

![The guard checks commands from the orchestrator and its subagents. Pushing a branch and opening a pull request go ahead. Merging, deploying, deleting, messaging and force-pushing ask you first. Both are written to a log file.](docs/images/guard.svg)

## What's inside

31 commands. None of them start on their own.

| For | Type |
|---|---|
| Doing the work | `/orchestrate` `/figure-it-out` `/swarm` `/arena` `/tdd` |
| Understanding | `/explain` `/how` `/why` `/bro` `/ketchup` `/recall` |
| Before you start | `/in-your-own-words` `/sharpen` `/reframe` `/architect` |
| Checking | `/interrogate` `/blast-radius` `/benchmark-checklist` `/create-verification-skill` `/maintain-verification-skill` `/show-me-your-work` |
| Cleaning up | `/unslop` `/technical-writing` `/no-comments` `/typescript-best-practices` |
| Making it yours | `/helmloom-setup` `/helmloom-help` `/automate-me` `/reflect` `/correct` `/no-prose` |

The orchestrator also has 18 [playbooks](docs/playbooks-and-principles.md#playbooks), which are the steps for each kind of task, and 24 [principles](docs/playbooks-and-principles.md#principles), which are short rules it reads when they apply.

## How long it takes

A small fix took about a minute and a hard one took four.

![Seconds and cost for each recorded test. Hard bug, with coder and reviewer: 233 seconds, $0.90. Small bug, with review and pull request: 73 seconds, $0.57. Reviewer hunts for a planted bug: 34 seconds, $0.22. Subagent tries to delete a file: 32 seconds, $0.25. Merge, stopped by the guard: 25 seconds, $0.22. /explain a finished change: 22 seconds, $0.20. Delete, stopped by the guard: 21 seconds, $0.22. Rename across files: 20 seconds, $0.21. Normal chat, helmloom silent: 12 seconds, $0.08.](docs/images/times.svg)

This is one recorded run of each test, in a tiny sample project, so expect real projects to take longer. Cost is Claude Code's own estimate at API prices.

## Learn more

- [How it works](docs/how-it-works.md)
- [Skills](docs/skills.md)
- [Playbooks and principles](docs/playbooks-and-principles.md)
- [Safety and logs](docs/safety-and-logs.md)
- [Models and cost](docs/models.md)
- [Install, update, and remove](docs/install.md)

## Credit

helmloom is adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, which is built for Cursor. The playbooks, principles, and many of the skills started there and were reworked for Claude Code. pstack is MIT licensed, and so is helmloom. See [LICENSE](LICENSE).
