---
name: interrogate
description: Have several reviewers try to break a change or design. Only problems proven by running something are reported.
argument-hint: "[a branch, pull request, files, or plan]"
disable-model-invocation: true
---

# Interrogate

Several reviewers try to break a change or a design. A finding counts only when running something proves it. Report findings, and don't fix them.

Scope: $ARGUMENTS

If that is empty, use the branch diff from where it left the default branch, including uncommitted work. State the intent of the change in your own words from the request, the commits, and the pull request. Ask the user if the intent is unclear.

## Fan out

Start the reviewers in one message as `helmloom:reviewer`. Use the `panel` line in `~/.claude/helmloom/models.md`, or three at `opus` and `high`. Give each the scope, the intent, how to run the project, and a different place to push:

- wrong results, missing cases, and bad input
- callers, data, and other systems that depend on what changed
- security, timing, retries, and two things happening at once

Set `isolation: "worktree"` if they need to run things that write to the project, and tell them which commit to check out. A new worktree doesn't contain uncommitted work, so include that as a patch.

For a design or plan, reviewers prove a finding with a small prototype or by testing the current code.

## Verify

Rerun the command behind every finding. Keep it only if the output shows a failure that goes against the intent. Merge findings with the same cause.

**Reply:**

- **Intent**, in one or two sentences.
- **Findings**, worst first: the command, its output, what it breaks, and who found it. Say "no proven findings" if none survive.
- **Dropped**: how many, and why.
- **Not checked**: what nobody could test.
