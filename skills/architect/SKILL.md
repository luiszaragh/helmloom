---
name: architect
description: Settle the types and module shape before writing code.
argument-hint: "[what you're designing]"
disable-model-invocation: true
---

# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run the `arena` skill instead of sketching alone.


helmloom skills live at `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md` and principles at `${CLAUDE_PLUGIN_ROOT}/principles/<name>.md`. Read the file to use one. In those files the variable means the same folder.
