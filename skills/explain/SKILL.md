---
name: explain
description: Explain a finished task in plain language. What changed, how it works, why it was done that way, and what could break.
argument-hint: "[a part to focus on, or nothing for the last finished task]"
disable-model-invocation: true
---

# Explain

Explain technical work so the person understands it well enough to change it, defend it, or fix it later. Focus: $ARGUMENTS

Your reader is a capable builder who may not know the jargon. Never talk down to them, and never assume they know a term.

## Find what to explain

Use the first of these that exists:

1. What the user named above.
2. The last task finished in this chat.
3. The uncommitted changes, or else the latest commit.

Then get the facts from the source. Read the diff and the code around it, even if you wrote it, because memory of a long task drifts. For the reasons, use the decisions made in this chat, the commit messages, and the pull request. Read only. Don't change code, and don't rerun the task.

If you can't find a reason, say "the record doesn't say" and give your best guess, marked as a guess. If you find a bug while explaining, say so plainly.

## Write it

Cover these four, in this order, with these headings:

**What changed.** Start with what is different for someone using it, in one or two sentences. Then name the pieces that changed and what each one does. Link the files.

**How it works.** Follow one real example from start to finish, with real values: "You click Save. The browser sends the note's text to `/notes`. The server checks..." Say what happens, step by step. A list of functions is not an explanation.

**Why it was done this way.** Name the problem that forced each main choice, the obvious alternative, and what that alternative would have cost.

**What could break.** The assumptions it relies on, what you'd see if one failed, and where to look first. Separate what was tested from what wasn't.

## Make it land

- Define each technical term the first time it appears, in the same sentence and in everyday words: "a race condition, where two things happen at once and the result depends on which finishes first". Use one name for each thing after that.
- Draw a small diagram when three or more parts work together. Use a Mermaid diagram if this app shows them, otherwise plain text with arrows. At most six boxes, with everyday words in each. For a longer flow, draw it in stages, each adding one part. Skip it for a simple change.
- Show code only when the exact lines matter. Keep it under ten lines and say what to notice.
- Compare with something familiar only if the comparison holds. Say where it stops holding.
- Match the length to the work. A small fix needs a few short paragraphs. A new subsystem needs a page.
- Write short sentences, in the active voice, without filler, praise, or drama.

End with one line that names one or two parts worth going deeper on, chosen from this task. Then stop. No quiz, and no summary of the summary.

When the user asks a follow-up, answer that question only. Don't repeat the four headings.
