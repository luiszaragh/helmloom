# Models and cost

## The defaults

| Role | Model | Effort |
|---|---|---|
| Orchestrator | Opus | high |
| Coder | Opus | high |
| Coder, hard work | Opus | extra high |
| Reviewer | Opus | medium |
| Reviewer, hard work | Opus | high |
| Searcher | Sonnet | medium |

**Effort** is how long the model thinks before it answers. More effort costs more and catches more.

**Hard work** means things happening at the same time, security, changing stored data, a change across many parts of the project, or a first try that failed.

The names always mean the newest version. When a new Opus comes out, helmloom uses it as soon as Claude Code does.

## Keep your session on Opus

`/orchestrate` asks for Opus at high effort, but Claude Code applies that only to the message you type it in, and may keep your session's own model in auto mode. To use Opus throughout, type this first:

```
/model opus
```

The orchestrator tells you if it's running on something else.

## Change them

Type `/helmloom-setup`, or say what you want: `/helmloom-setup spend less`. Your choices go in `~/.claude/helmloom/models.md`, which only helmloom reads. Updates don't touch it.

## Spend less

- Save `/orchestrate` for work that needs care. For a quick edit, ask Claude normally.
- `/arena`, `/swarm`, and `/interrogate` start several agents at once. They cost the most.
- Pick "Spend less" in `/helmloom-setup`.
- Type `/usage` in Claude Code to see what each skill and subagent used.
