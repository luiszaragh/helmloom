---
name: show-me-your-work
description: Keep a log of decisions during long work, so you can check it later.
argument-hint: "[start, or 'catch me up' to review a log]"
disable-model-invocation: true
---

# Show me your work

Keep one log with a row per decision, so someone who stepped away can check the work. $ARGUMENTS

## The log

A tab-separated file, one decision per row, each cell on one line:

| Column | What goes in it |
|---|---|
| `ts` | time, added for you |
| `phase` | the phase or area of work |
| `decision` | what you chose or did |
| `why` | the reason, in plain words |
| `evidence` | a pointer that proves it: commit, `file:line`, pull request, or a path. Never a paragraph |
| `result` | `tests pass`, `undone`, `inconclusive`, `open` |

Add rows with the helper, which writes the header and cleans the cells:

```
"${CLAUDE_PLUGIN_ROOT}/skills/show-me-your-work/scripts/log.sh" <file> <phase> <decision> <why> <evidence> <result>
```

Write each row the way you'd tell a teammate: "threw out a helper's work because its screenshots were blank".

Log choices, finished pieces with their check, changes of direction, and blockers. Skip routine steps. In a loop, log one row per pass. When you add to a log another chat started, make your first row `phase` = `start` and say who you are.

Keep it at `.audit/<task>.tsv`, out of git. Commit it only when a reviewer needs it to trust the result.

The log only grows. A wrong row gets a new row that corrects it. Never edit or remove one.

## Check the log before you hand back

Compare your rows with what happened in this chat. The transcript is the newest `.jsonl` in `~/.claude/projects/<slug>/`, where `<slug>` is the project path with every `/` and `.` turned into `-`. Every row should match a real decision, every pointer should open, and every change of direction should be there. Add rows for what's missing.

For long or unattended work, also send a fresh `helmloom:reviewer` (model `opus`, effort `medium`) the log and the diff. Ask it for decisions with weak evidence, checks that were claimed but not run, and choices that look risky now.

**Reply:** end with an **Attention** section. List what the user should look at, pointing to rows, or write "nothing to flag". Say whether a fresh reviewer read the log.
