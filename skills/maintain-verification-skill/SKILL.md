---
name: maintain-verification-skill
description: Bring a project's verification skill back in line with the app.
argument-hint: "[which verify skill, if there are several]"
disable-model-invocation: true
---

# Maintain a verification skill

A feature map goes stale as the app changes. Check every feature in it against the source and against the running app, then fix the map. Target: $ARGUMENTS

The target is a project skill with launch and drive sections and a feature map, usually `.claude/skills/verify-*/`. If there are several, ask which. If there are none, stop and suggest `/create-verification-skill`.

**Edit only the verification skill's own folder.** If the app no longer does what the map says, decide which one is wrong. Fix the map if the app changed on purpose. Report it if the app is broken, and don't hide a bug by rewriting the docs.

## 1. Index

Compare the feature map's README with the files next to it. Fix missing, extra, duplicate, and dead entries.

## 2. Source

Start one `helmloom:searcher` subagent (model `sonnet`, effort `medium`) per feature file, all in one message. Each explains how the feature works from the source, flags what the map gets wrong with `file:line`, and returns one short recipe for checking it live. They don't run the app or edit files.

When every feature has a result, open the lines behind each claimed mistake. Look at recent commits for new features missing from the map, and name the source file for each. Combine recipes that share a setup.

## 3. Live

Always do this, even when the source looks fine. Drive the app yourself, following the skill's Launch section, and use every feature at least once.

- **Check health before you trust it.** Run the doctor check before the first drive, on each new session, and after any failure. If the doctor passes but the app is stuck, reset or relaunch it.
- **Keep the evidence.** After each cleanup, look at where it's saved and confirm it's there.
- **Leave nothing running.** Clean up after every drive, including failed ones. On a shared copy, clean up what you did and leave the copy running.

If the doctor check fails because the skill is out of date, fix the skill and try once more. If it still fails, the pass is blocked.

Call a feature unreachable only when you can name what's missing, such as an account or an operating system, and the route you tried. If the map doesn't mention that requirement, add it.

## 4. Sort what you found

| What you saw | What to do |
|---|---|
| The map describes the feature wrongly, or leaves it out | Fix the map |
| The feature works, but the recipe can't drive it | Fix the recipe or script, then drive it again |
| The app is broken | Report it, and keep it out of this change |

## 5. Finish

End with one outcome:

- **Clean**: every feature was checked in the source and live, and nothing needs changing. No branch, no pull request.
- **Changed**: one pull request with the proven corrections. Reread every changed file first, then follow `${CLAUDE_PLUGIN_ROOT}/skills/orchestrate/playbooks/opening-a-pr.md`.
- **Blocked**: you couldn't finish. Say exactly what stopped you.

**Reply:** the outcome, the features you covered, the ones you couldn't reach and why, and any bugs in the app.
