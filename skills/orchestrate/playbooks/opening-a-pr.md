# Opening a pull request

The last step of every playbook that changes code.

1. **Clean the diff.** Read all of it. Take out debug output, dead code, and anything the goal didn't ask for.
2. **Commit** in small pieces that each make sense alone, on the working branch. Title them `type(scope): subject`. Stage files by name.
3. **Push** the working branch. This needs no permission.
4. **Open the pull request**, ready for review, with `gh pr create`. Use the repository's template if it has one. Otherwise keep the body under 40 lines with these headings, leaving out empty ones: **Why**, **What changed**, **Tradeoffs**, **What could break**, **How it was checked**.
5. **Look at it.** Confirm that the diff on GitHub is the one you meant.

Don't merge. Merging is the user's call.

If there is no remote, or `gh` isn't set up, stop after the commits and say so.

**Reply:** the link, or the branch and its commits.
