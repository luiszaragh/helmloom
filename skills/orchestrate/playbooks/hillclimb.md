# Hillclimb

Improve one number over many attempts. One change, one measurement, keep it or undo it.

1. **Choose the number.** Find a realistic case that reproduces the complaint. Fix one metric, which direction is better, and a stopping rule with a target and a minimum number of attempts, such as "50% faster, and at least 10 attempts".
2. **Build the measurement, then freeze it.** One command prints the metric, the error count, and how much work was done. Show that it tells a slow case from a fast one. Check it with `benchmark-checklist`. Record the baseline and a passing run of the tests.
3. **Open a log** with the `show-me-your-work` skill. Read it before each attempt.
4. **Loop.**
   - Name a specific cause: "loading X blocks the first paint". "Try caching something" is not one.
   - Make the change, or brief a coder. Run independent ideas in parallel, each in its own worktree.
   - Measure before and after, and run the tests.
   - Keep it only if the number moves past the noise and the tests pass. Otherwise undo the edit.
   - Commit each win alone, staging files by name. Log every attempt, kept or not.
5. **Push past the first stall.** After several misses, try a different kind of idea, combine near misses, or read the source again.
6. **Stop** when the rule is met or the ideas left aren't worth their cost. Never loosen the rule to finish. Undo a win that breaks behavior or makes the code much worse.
7. **Review** the total, then `opening-a-pr`.

**Reply:** the metric, the start and end values, attempts kept and undone, one line per win, the log path, and the next idea you'd try.
