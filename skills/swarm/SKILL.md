---
name: swarm
description: Run one job across many slices in parallel and get a single report.
argument-hint: "[the job, and what to split it by]"
disable-model-invocation: true
---

# Swarm

Split one job across parallel workers and return one report: $ARGUMENTS

First ask whether a script could do it. A loop over the slices is cheaper and more reliable than agents. Use workers when each slice needs judgment.

## 1. Frame

- State what "done" means and what the report must contain.
- Choose the shape. **Slices**: each worker takes a different part. **Race**: every worker gets the same brief, and you say up front whether the first pass wins or the best one does.
- Pick the agent. Use `helmloom:searcher` for reading and checking, `helmloom:reviewer` for finding bugs, and `helmloom:coder` for changes. Take models from `~/.claude/helmloom/models.md`, or the defaults: `sonnet` at `medium`, `opus` at `medium`, `opus` at `high`.
- Give every worker that writes its own files or its own worktree. Two workers never share a file.

## 2. Fan out

Start the workers in one message, up to about eight at a time. Each brief stands alone: the goal, the exact slice, how to check it, the commit to look at, and what to report. Workers answer `PASS`, `ISSUES`, or `BLOCKED`, with evidence, and list every issue they can prove. Tell each one not to merge, push, deploy, delete, or message anyone.

## 3. Aggregate

Every slice needs a result. If a worker returns nothing, or leaves out its evidence, run that slice again once. After that, record a gap. A gap is not a pass. Rerun the proof for any serious issue before you repeat it.

**Reply:** one table with a row per slice, then the issues, worst first, then the gaps. Don't paste raw worker output.
