---
name: no-comments
description: Remove comments that don't earn their place, and fix the code they were covering for.
argument-hint: "[files or a diff, or nothing for the current changes]"
disable-model-invocation: true
---

# No comments

Scope: $ARGUMENTS. If that is empty, use the current diff against the default branch, including uncommitted work.

1. **Send the reviewer.** Start `helmloom:comment-reviewer` (model `opus`, effort `medium`) with the scope and nothing else. It judges better without your view.
2. **Check its work.** Read its report and its diff. Undo any edit to code, any edit outside the scope, and any removal of a legal header, a public API comment, or a note about something the project can't change. Look into anything marked "important" or "do not remove" before you accept that it's gone. If the report is wrong as a whole, undo it and try once more with the mistake named. After a second bad report, stop and say so.
3. **Fix what it flagged.** For each `MUST FIX`, make the smallest change that removes the cause: rename, split, type, or drop the dead path. If several point to one design problem, use `${CLAUDE_PLUGIN_ROOT}/skills/architect/SKILL.md` once for all of them. Stay inside the scope and list the rest.
4. **Replace rules that only a comment enforced.** For a comment like "don't change this" that protects something real, offer the cheapest check that would enforce it: a type, a test, or a lint. Build it once the user agrees, and only then remove the comment.
5. **Run the tests.**

**Reply:** how many comments went, which stayed and why, what you fixed, and what is still open.
