# helmloom

An orchestrator for [Claude Code](https://code.claude.com/docs) that runs only when you call it.

Type `/orchestrate` and a task. It picks a step-by-step playbook, hands work to subagents when that helps, has a fresh reviewer try to break the result, and reports back with evidence. It asks before it merges, deploys, deletes, or messages anyone, and it keeps a log of those commands.

```
/orchestrate The export button does nothing on the reports page. Fix it and open a pull request.
```

When it's done, `/explain` walks you through what changed, how it works, why it was done that way, and what could break, without assuming you know the jargon.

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

## What you get

- **`/orchestrate`** runs one task from start to finish.
- **`/explain`** explains finished work in plain language.
- **29 more skills** for understanding code, settling designs, checking work, and cleaning up. All of them wait for you to type them.
- **18 playbooks** and **24 principles** that the orchestrator reads when a task calls for them.
- **A guard and a log** for merges, deploys, deletes, and messages.

## Learn more

- [How it works](docs/how-it-works.md)
- [Skills](docs/skills.md)
- [Playbooks and principles](docs/playbooks-and-principles.md)
- [Safety and logs](docs/safety-and-logs.md)
- [Models and cost](docs/models.md)
- [Install, update, and remove](docs/install.md)

## Credit

helmloom is adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, which is built for Cursor. The playbooks, principles, and many of the skills started there and were reworked for Claude Code. pstack is MIT licensed, and so is helmloom. See [LICENSE](LICENSE).
