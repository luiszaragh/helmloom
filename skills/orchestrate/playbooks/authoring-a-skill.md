# Authoring a skill

1. **Check that it earns its place.** It should change what an agent does, in a situation that has come up more than once. If a script or lint could do it, build that instead.
2. **Decide who starts it.** For a skill only the user types, set `disable-model-invocation: true`. If Claude should pick it, the `description` must say when.
3. **Write it.** Use the `skill-creator` skill if it's installed. Keep `SKILL.md` well under 500 lines, with the most important rules first, because a long chat may keep only the start. Put long reference material in separate files and say when to read them.
   - Give commands. Explain a rule only when it's confusing without the reason.
   - Point to other files instead of repeating them.
   - Remove any line that wouldn't change what the agent does.
4. **Check it.** Run `claude plugin validate <path>`, open every link, and run every command it mentions.
5. **Try it** on a real task in a fresh session. For a change that affects a lot of work, use `eval`.
6. Clean the text with `unslop`, then `opening-a-pr`.

**Reply:** what it does, how to start it, the choices you made, and what you tested.
