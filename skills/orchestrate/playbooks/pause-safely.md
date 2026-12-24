# Pause safely

Leave the work so that someone with no memory of it can continue. Use this only when the user asks to pause.

1. Finish the current step or back out of it. Start nothing new, and stop the subagents you started.
2. Commit what isn't committed to the working branch as `wip: <what>`. If it's broken, say so in the commit message.
3. Don't open a pull request just to pause.
4. Write a resume note at `.audit/<task>-resume.md`: the goal, what is done and checked, what isn't, the next step, the key files, and the traps. If there's a decision log, link it.

**Reply:** where things stand, the commit and the note, anything still running, and the first thing to do on return.
