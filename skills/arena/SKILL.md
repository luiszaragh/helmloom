---
name: arena
description: Get several independent attempts at the same thing, then build the best one with the strongest parts of the others.
argument-hint: "[what to attempt, and how many attempts]"
disable-model-invocation: true
---

# Arena

Several agents attempt the same task without seeing each other's work. You pick the best one and carry over the best parts of the rest. This costs several times as much as one attempt, so use it for a design that is hard to undo or that people disagree on.

Task: $ARGUMENTS

Put the six phases below in the session's task list before you start.

## 1. Frame

1. Name the artifact each attempt must produce.
2. Write three to six criteria you could grade for this task. Attempts see the task, not the criteria.
3. Choose the attempts. Read the `panel` line in `~/.claude/helmloom/models.md`, or use the default of three: `opus` at `high`, `opus` at `high`, and `sonnet` at `high`. Give each a different starting angle, such as "fewest moving parts", "easiest to change later", or "best for the person using it".
4. Give each its own place to write: `isolation: "worktree"` for code, or a separate folder under `${TMPDIR:-/tmp}` for documents. Name the commit to start from.

## 2. Fan out

Start every attempt in one message, as `helmloom:coder` for code or `general-purpose` for documents. Each gets the same task, its angle, its output location, and a request for a short note on what it considered and rejected. Tell each one not to merge, push, deploy, delete, or message anyone. If one fails, go on with the rest and say so.

## 3. Judge

Send one fresh `helmloom:reviewer` (the `judge` line, or `opus` at `high`) every attempt, labeled A, B, C, with the criteria. It scores each criterion and recommends a base. All the models here come from one vendor, so treat agreement as support, not proof.

## 4. Pick a base

Read every attempt in full. Score each criterion yourself before you look at the judge's scores. Where you disagree, find out which of you is wrong. Between two that tie, take the one with the smaller interface.

## 5. Graft

Look through each losing attempt for the one or two things worth keeping, and work them into the base by hand so it still reads as one design. If all the attempts agree, there is nothing to graft. If they differ wildly, the task was unclear, so reframe it and run again.

## 6. Verify

Check the result the way you'd check any other work: run it.

**Reply:** the result, which attempt it's based on and why, what came from the others, what you rejected, where you and the judge disagreed, and the output of the check. List leftover worktrees and folders, and ask once before you delete them.
