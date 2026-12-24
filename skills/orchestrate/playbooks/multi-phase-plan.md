# Multi-phase plan

The plan is the result. Don't build anything.

1. If it's one or two files with an obvious approach, say so and skip the plan.
2. Settle open questions with `prototype` first. Ask the user only what no experiment can answer.
3. Write the plan file. Start with what will be different at the end, the pull requests in order, and which ones depend on which. Then give each one a section with checkboxes:
   - what it needs first
   - the files it touches
   - the one change it makes, and the result you'd see
   - how to check it: tests, a real run through the feature, and a number if speed matters
4. Mark each step that is hard to undo and each one the user should look at before it merges.
5. Hand over the plan and stop. Start building only when the user says so.

**Reply:** where the plan is, the pull requests in order, what needs the user's review, and what is still unproven.
