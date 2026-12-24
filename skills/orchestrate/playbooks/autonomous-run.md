# Autonomous run

Work until a check passes, without stopping for the user.

1. **Write the finish line** as something that passes or fails: tests green, the bug gone, zero differences.
2. **Say what will wait.** Merges, deploys, deletes, force-pushes, and messages still need a yes, so this run can't get past them unattended. Plan so they come last. List them for the user's return.
3. **Choose how to keep going.** Use Claude Code's `/loop` when you must wait for something outside, such as CI. Set the interval to how fast that changes.
4. **Each pass:** make the smallest change the evidence supports, check it against the finish line, commit if it helped, undo your edits if it didn't.
5. **Log each pass** with `show-me-your-work`.
6. **Fix what gets in the way**, such as flaky checks or broken tools, in a separate commit. Then go back to the goal.
7. **Stop** when the check passes. If you stall, try a different approach. If you're truly stuck, stop and write up why. Never loosen the finish line.

**Reply:** the finish line and whether it was met, what landed, what you undid, what waits for a yes, and the log path.
