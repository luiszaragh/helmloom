# How it works

helmloom adds commands to Claude Code. Nothing happens until you type one. The main one is `/orchestrate`.

## One run, start to finish

```mermaid
flowchart LR
    you["You type /orchestrate and a task"] --> lead["Orchestrator picks a playbook"]
    lead --> build["Work gets done"]
    build --> review["Fresh reviewer tries to break it"]
    review -- "real problem, up to 2 rounds" --> build
    review -- "holds up" --> report["Pull request and report"]
```

1. **It restates your goal** and the smallest change that would meet it. If it misread you, you see that right away.
2. **It picks a playbook**, which is a list of steps for one kind of work. A bug starts with reproducing the bug. A restructure starts with recording how things behave now.
3. **It does the work.** It makes small edits itself and starts subagents for the rest.
4. **It checks the real thing** by running the feature, not by trusting that the code compiles.
5. **A fresh reviewer looks for problems** in every change to how the code behaves, even a one-line fix. It counts only the ones it can prove by running something. The orchestrator fixes those and sends a new reviewer. After two rounds of fixes it stops and tells you what is still open.
6. **It opens a pull request** and reports what changed, how it was checked, and what is left. Merging is up to you.

When the task is done, the chat goes back to normal. Type `/orchestrate` again for the next task.

## Who does what

A **subagent** is a second Claude that the first one starts for one job. It has its own memory and reports back when it's done.

| Role | What it does |
|---|---|
| Orchestrator | Leads. Makes every decision, does small edits, writes the report |
| Searcher | Reads a lot and returns a short answer with sources |
| Coder | Writes one well-defined piece of the change |
| Reviewer | Tries to break the change. It can't edit files with its editing tools |
| Comment reviewer | Removes comments that don't help. Used only by `/no-comments` |

Subagents cost extra, and handing a job to one doesn't make the answer better by itself. helmloom uses them in three cases: work that can run in parallel, work that produces a lot of noise, and review, where not having seen the reasoning is the point.

## Why every command needs a slash

Claude Code normally lets Claude start a skill when it seems useful. Every helmloom skill turns that off, for two reasons:

- You decide when to spend the extra time and tokens.
- The skills stay out of normal chats. Claude doesn't see them until you type one. The only thing helmloom adds to every session is a short description of its four subagents, about 260 tokens.

The orchestrator can still use the other skills during a run. It reads their files directly.

## What's in the folder

```
.claude-plugin/   name, version, and the listing that makes it installable
skills/           one folder per command
  orchestrate/    the orchestrator and its 18 playbooks
principles/       24 short rules, read when they apply
agents/           the four subagents
hooks/, scripts/  the guard and the log
tests/            checks for the guard and for real sessions
docs/             this guide
```

## Change it

It's plain text, so you can edit any of it. Fork the repository, change a file, and run the checks:

```bash
claude plugin validate .
```

```bash
python3 -m unittest discover tests
```

`python3 tests/behavior.py` runs real Claude sessions in throwaway projects, which uses your Claude usage. To try your copy without installing it, start Claude Code with `claude --plugin-dir <path to your copy>`.
