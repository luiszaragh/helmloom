# Perf issue

Tie every fix to a measurement. Reading the code tells you where to look, not what is slow.

1. **Measure now.** Record a baseline on a realistic case that shows the slowness. Check it with the `benchmark-checklist` skill, along with every number after it.
2. **Find where the time goes** with a profile or trace, then map it to the code.
3. **Pick the cheapest kind of fix**, in this order: don't do the work, don't do it twice, do it less often, do it later, do it while nobody waits, do it in parallel, do it faster. Stop at the first that reaches the target.
4. **Make one change** at a time, and measure again the same way. Undo your edit if the number doesn't move past the noise.
5. **Check** that the results are still correct.
6. **Review**, then `opening-a-pr` with the numbers.

To keep improving a number over many attempts, use `hillclimb`.

**Reply:** before, after, the difference, how many runs and how much they varied, what limited the speed, and where the traces are.
