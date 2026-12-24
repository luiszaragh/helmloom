# Runtime forensics

Diagnose a running process: a leak, a spinning CPU, a glitch. The result is a diagnosis, not a fix.

1. **Capture** the problem while it happens: a CPU profile, a heap snapshot, a browser trace, or logs you add.
2. **Reduce** it to the one thing that matters: the busy function, what keeps the leaked object alive, or the loop with no input. Have a searcher read large files.
3. **Prove it.** Change or instrument the live process to show that this is the cause, not only something nearby.
4. **Map it** to the file, the function, and the line.

Remove the logging you added, and don't stop processes you didn't start.

**Reply:** what you captured, the finding, how you proved it, where it is in the code, and the file paths. Fix it only if asked, using `bug-fix` or `perf-issue`.
