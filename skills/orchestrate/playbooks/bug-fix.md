# Bug fix

Every line you ship traces back to something you saw happen. "This might help" is a guess, and guesses don't ship.

1. **Reproduce it** yourself, where the user sees it. If it won't happen, tighten the conditions or add logging until it does. Ask the user only for something you can't reach, and say what you tried.
2. **Find the cause.** List what could explain it, seeded by the code path and the `why` skill for recent changes. Each test should rule out as much as possible. When you don't know the program's state, log it and look. Confirm the cause by running something before you design a fix.
3. **Plan the fix** at the place things first go wrong (the `fix-root-causes` principle). If it crosses a function boundary, use `architect`. Look for the same mistake elsewhere.
4. **Write the failing test first** when there's a cheap place for one (the `tdd` skill). Commit it before the fix.
5. **Fix it**, or brief a coder. Undo anything a wrong theory led you to add.
6. **Verify** with the original steps from 1. Passing unit tests alone don't show that the bug is gone.
7. **Review**, then `opening-a-pr`.

If two fixes built on the same idea fail, stop and test the idea (the `attack-the-premise` principle).

**Reply:** what was broken, the cause, the fix, and the output of the reproduction before and after.
