---
name: figure-it-out
description: Design a careful plan for a large or unusual task that no playbook fits, then run it with a decision log.
argument-hint: "[the task, and how you'll know it's done]"
disable-model-invocation: true
---

# Figure it out

No playbook fits this task, so design one: $ARGUMENTS

Before any code, write down phases that fit the risk, test ideas instead of assuming them, and leave a trail someone can check later.

If this wasn't started from `/orchestrate`, read `${CLAUDE_PLUGIN_ROOT}/skills/orchestrate/SKILL.md` first. Its rules about what needs a yes, who does what, and review apply here. The guard and log run only in chats where the user typed `/orchestrate`, so without it, ask in chat before you merge, deploy, delete, or message anyone.

## 1. Frame

Look around first. Don't start until you can state:

- What "done" means, as something that can pass or fail.
- The size of it, and what could block it.
- How careful to be. Steps that are hard to undo or affect a lot get more checking.

Show the user this framing before a run of more than an hour or so. For anything shorter, state it and go on.

## 2. Design

- Break the work into pieces that can each land alone. Do the riskiest unknown first.
- Build the check before the work, and record how things behave now, so you can compare before and after.
- For a decision that is hard to undo, use the `architect` skill. It hands disputed designs to `arena`.
- Run pieces in parallel only when they share no files.
- Write down the list of phases. That is what the user reviews.

## 3. Run

Treat each piece as an experiment: say what you expect, make the smallest change, and check it against "done". Keep it if it helped, and undo your edits if it didn't. Check each piece before the next.

- When something passes too easily, suspect the check.
- Call each result verified, not verified, or inconclusive. Inconclusive is not a pass.
- Log each step with the `show-me-your-work` skill as it happens.

## 4. Hand back

Check the whole against "done" on the real product. Turn any correction that came up twice into a check or script.

**Reply:** the plan you designed, how careful you were and why, where the log is, what is verified, and what is still open.
