# Visual parity

Make one UI match another exactly. The original is the spec, and an image comparison decides, not your eye.

1. **Capture the original first**, in every state that matters, with a script that can be rerun. Without that, you can't claim a match.
2. **Don't move the goalposts.** Never edit the captures, loosen the comparison, or restructure a component to make it pass. If the original looks wrong, stop and ask.
3. **Change shared pieces first**, then one component at a time. Components that share no files can go to separate coders.
4. **Compare** each one. Any difference is a fail, so find out why and repeat until there is none.
5. **Review**, then `opening-a-pr` for each component or safe group.

**Reply:** what now matches, the comparison result for each, where the captures are, and what is left.
