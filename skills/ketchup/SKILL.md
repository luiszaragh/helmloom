---
name: ketchup
description: Catch up on what changed in this chat since your last message, and what needs a decision from you.
disable-model-invocation: true
---

# Ketchup

Catch the user up on this chat since the last message they wrote before `/ketchup`. Then set out every decision waiting on them, so they can make each one from your reply alone. Results from subagents and notifications are not their messages. Assume they remember their last message and nothing after it.

Use plain words, the way one person catches up another. Say "the tests pass", not "CI is green". Leave out commit ids, paths, and commands unless they need one to act.

## Gather

Read only. Don't change code, start jobs, or post anything. Collect your own work since that message and your subagents' reports. Check the current state of each pull request and job you mention. Check every number against its source.

A decision waits on the user only if it is theirs: a product choice, an approval, something that can't be undone, or access you lack. Include older ones still open. Work you can do yourself isn't one. Never invent one to fill the reply.

## Write

1. **One sentence** saying what waits on them, or that nothing does.
2. **What happened**, in under 100 words. One bullet per thing they asked for: what came of it, and whether it's done, still running, failed, or not checked. Name bugs you found and fixed. Say what you can finish yourself.
3. **Decisions.** For each: the question, your pick, what it changes for people using the product, the evidence, and the risk, even when it's low. When there are options, give each one's gain and cost. When one question covers several items, ask it once and list the items, riskiest first, each with its link.

Don't shorten the decisions to save space. If you don't know something a decision needs, write "unknown".

Show a screenshot when a change is visible and you have one. Draw a small diagram, six boxes at most, when it explains a change faster than a sentence. Never draw a status list, and never state the same fact twice.
