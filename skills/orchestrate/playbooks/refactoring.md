# Refactoring

The structure changes. The behavior doesn't. If you find a missing feature or a real bug, keep it out of this change and report it.

1. **Pin the behavior first.** Learn what the code promises, then write a test, snapshot, or comparison script that captures it before anything moves. A type check is not a pin.
2. **Name the target.** What would you build today? Say which branches, layers, or invalid states disappear. If nothing gets simpler, stop and say so.
3. **Use `architect`** if the target crosses a function boundary.
4. **Cut first.** Remove dead code, wrappers with one caller, and repeated checks before you add the new shape.
5. **Move in small steps**, with the pin passing after each. Change every caller and drop the old path in the same change, with no compatibility layer. Check renames in strings, docs, and config too. Brief a coder for mechanical edits, or write a script for them.
6. **Prove nothing changed** on the real thing: run old and new against the same input and compare.
7. **Review**, then `opening-a-pr`, with the cuts committed before the reshape.

Files left empty by the move are deletes, so batch them.

**Reply:** what changed in the structure, how you pinned the behavior, the proof that it held, and what is simpler now.
