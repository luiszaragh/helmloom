---
name: how
description: Explain how a part of the codebase works, with file and line citations.
argument-hint: "[how does X work, or where should Y live]"
disable-model-invocation: true
---

# How

Answer a "how does X work?" or "where should this live?" question about this codebase: $ARGUMENTS

If the scope is unclear, say how you read it and go on. The user can redirect you.

1. **Explore.** Read a small area yourself. For a large one, send one `helmloom:searcher` subagent (model `sonnet`, effort `medium`) to trace it from entry point to result, with `file:line` for every step.
2. **Check.** Open the lines the answer depends on before you repeat them.
3. **Answer.** Give the reader a mental model they can work from: what the thing is for, the path one real request or action takes through it, where each piece lives, and the surprises. For a "where should this live" question, name the place, the reason, and the nearest existing example.

Draw a small diagram when three or more parts interact. Read only, change nothing.

For the reasons behind the design, use `/why`. For a plain walkthrough of finished work, use `/explain`.
