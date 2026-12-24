---
name: no-prose
description: Cut the instructions written for agents. Turn rules into checks, and remove text that doesn't help.
argument-hint: "[files or a folder, or nothing for the whole repo]"
disable-model-invocation: true
---

# No prose

Audit the text written for agents, turn what can be enforced into code, and keep only text that changes what an agent does. Scope: $ARGUMENTS, or the whole repo.

## 1. List and sort

Find `CLAUDE.md`, `AGENTS.md`, `.claude/rules/`, `.claude/skills/`, and architecture docs in scope. Record their sizes. Sort each claim, not each file:

- it repeats what the code, types, or an existing check already say
- a check could enforce it
- it's a judgment call that no check can make

## 2. Enforce, then cut

1. Remove claims that repeat the code or an existing check.
2. Turn enforceable claims into a type, a lint whose message names the fix, or a test. Prove each new check fails on a real violation, then remove the text it replaces.
3. Keep every rule about safety, operations, or policy until something that works enforces it.
4. Keep `CLAUDE.md` short. Move task-specific advice into a skill or a rule limited to certain paths.

Editing text out of a file is fine. Ask before you delete a whole file.

Stop here for a single short file, or when only a few unenforceable rules are left.

## 3. Test what's left

When a lot of text survives, find out whether it helps. Follow `${CLAUDE_PLUGIN_ROOT}/skills/orchestrate/playbooks/eval.md`:

1. Pick one or two real tasks with checks that can pass or fail.
2. Decide the rule for cutting before you run anything, such as "cut it unless it scores at least two points better with no new failures".
3. Run each task three times with all the text, and three times with only the short version.
4. Read the transcripts to see which files the agents opened.
5. Apply the rule you set, even if you like the text.

This costs a lot of runs, so tell the user the number and get a yes first.

**Reply:** sizes before and after, each rule and what enforces it now, what you cut and why, and what you kept without proof.
