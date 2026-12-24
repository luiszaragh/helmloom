# Feature

You own the design. Hand out the typing when it's worth briefing.

1. **Trace** the part of the system this touches, and find the nearest existing example.
2. **Shape it.** Use `architect` when it crosses a function boundary. Name the data shape before any logic. If a choice could be settled by trying it, use `prototype`.
3. **Split the work.** Write down what must come first, which pieces share no files and can run at the same time, and the smallest set of pieces that is safe. One piece is a fine answer.
4. **Build.** Do small pieces yourself. Brief a coder for the rest, with the files, the data shape, and the check. Build, check, and commit each piece before the next (the `sequence-verifiable-units` principle).
5. **Verify** as a user would: the normal case, an empty or wrong input, and whatever sits next to it. A check in the wrong place doesn't count.
6. **Review**, then `opening-a-pr`.

If you find an unrelated bug, list it. Don't fix it in this change.

**Reply:** what you built, the choices that mattered and why, how you checked it, and what is undecided.
