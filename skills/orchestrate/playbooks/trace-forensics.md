# Trace forensics

Diagnose from a file that already exists: a CPU profile, a trace, a heap snapshot, a crash report. Read it. Don't rerun anything.

1. **Identify** the format and open it with the right tool.
2. **Make it searchable.** Load a large file into SQLite, one row per sample, frame, or object. Have a searcher do the bulk reading.
3. **Narrow it.** Find where the time goes and follow the calls. For a leak, follow what holds the object. For a hang, find the stuck thread and what it waits for.
4. **Map it** to the file, function, and line. If the file doesn't contain that information, say so.
5. **Compare** with a second capture if you have one. Without it, call the finding the best explanation so far, not a confirmed cause.

**Reply:** the file and format, the finding, where it is in the code, and whether a second capture confirmed it. Fix it only if asked.
