# Eval

Find out whether a change to a skill or prompt makes the results better. Agents behave differently when they know they're being tested, so hide it from them.

1. **Decide first.** Write down the versions, the tasks, the checks, and the result that would make you keep the change. Then don't move them. Compare against the unchanged version on the same tasks. Add one task the change should not affect.
2. **Hide the test.** Give each run its own folder with a normal project name. No "test", "eval", "judge", "compare", or "candidate" in any path or prompt. Write prompts a user would type. Don't mention other runs, and don't ask which skills were used.
3. **Try one run** of the unchanged version. If it always passes or always fails, pick a harder or easier task.
4. **Run each version at least three times** per task. Say how many runs that is, and get a yes if it's more than about ten.
5. **Score with code** where you can. For judgment calls, send one fresh reviewer all the outputs in mixed order under neutral labels, and swap the order in a second pass. Check whether the winner is only longer.
6. **Check the runs themselves.** Read the transcripts to confirm that each run used the version it was meant to and saw nothing of the others.
7. **Read every output yourself.** If you disagree with the reviewer, doubt the scoring first.

A gap smaller than the spread between runs is no result.

**Reply:** what you compared, the scores with their spread, examples from both sides, and whether to keep, trim, or drop the change.
