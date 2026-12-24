---
name: helmloom-setup
description: Choose which model and effort level each helmloom role uses.
argument-hint: "[a change, such as 'reviewer high' or 'spend less']"
disable-model-invocation: true
---

# Set up helmloom

Write the user's model choices to `~/.claude/helmloom/models.md`. Only helmloom skills read this file, so it adds nothing to normal chats. The request, if any: $ARGUMENTS

1. **Read the current file**, if there is one. Otherwise start from the default shown below.
2. **See what's available.** Use the `model` and `effort` values that this session's Agent tool accepts. Never write a value it doesn't list.
3. **Apply the request.** If there wasn't one, ask with `AskUserQuestion`:
   - **Balanced (recommended)**: the defaults below.
   - **Spend less**: one effort level lower for each role, `sonnet` for normal coding, and a panel of two.
   - **Most careful**: one effort level higher for each role, up to `xhigh`.
4. **Show the whole table** and what changed. Write it once the user agrees.

```
# helmloom models. One role per line: role: model effort
# Delete a line to go back to the default.
coder: opus high
coder hard: opus xhigh
reviewer: opus medium
reviewer hard: opus high
searcher: sonnet medium
panel: opus high, opus high, sonnet high
judge: opus high
```

`panel` is the list of agents that `/arena` and `/interrogate` start, one per entry. A shorter list costs less.

The orchestrator isn't in this file. `/orchestrate` asks for Opus at high effort each time you type it, but that lasts for one message, and auto mode may keep the session's own model. For Opus throughout, the user runs `/model opus`.

Names such as `opus` always mean the newest version Claude Code offers, so the file doesn't go out of date.

**Reply:** the table you wrote, and that it applies from the next run.
