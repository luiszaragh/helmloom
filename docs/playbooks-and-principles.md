# Playbooks and principles

You don't type these. `/orchestrate` picks them from your task.

## Playbooks

A playbook is a list of steps for one kind of work. Describe your task in normal words and the orchestrator picks one. To choose yourself, name it: "use the prototype playbook".

| Playbook | When it's used |
|---|---|
| Investigation | You asked a question and nothing should change |
| Bug fix | Something is broken |
| Feature | New or changed behavior |
| Refactoring | The structure changes, the behavior doesn't |
| Perf issue | Something is slow |
| Hillclimb | Improving one number over many attempts |
| Runtime forensics | Working out what a running program is doing wrong |
| Trace forensics | The same, from a file recorded earlier |
| Prototype | Trying designs before choosing one |
| Visual parity | Making one screen match another exactly |
| Multi-phase plan | Planning work too big for one pull request |
| Autonomous run | Working until a check passes while you're away |
| Session pickup | Continuing earlier work |
| Pause safely | Stopping now so it can be resumed later |
| Authoring a skill | Writing or changing a skill |
| Eval | Testing whether a change to a prompt or skill helps |
| Worktree cleanup | Freeing space from old git worktrees |
| Opening a pull request | The last step of anything that changes code |

pstack has four more, for merging many pull requests without a person. They don't fit the rule that merging always asks, so they aren't here. To have Claude watch one pull request, use Claude Code's own `/steward`.

## Principles

A principle is one short rule with a note on when it applies. The orchestrator reads a principle's file before using it, and mentions it only if it changed a decision. You can use a name to steer: "apply prove it works, and show me the real output".

**Any change**

- [Laziness protocol](../principles/laziness-protocol.md): make the smallest change that solves the problem.
- [Subtract before you add](../principles/subtract-before-you-add.md): remove what's in the way first.
- [Minimize reader load](../principles/minimize-reader-load.md): fewer layers and less hidden state.
- [Build the lever](../principles/build-the-lever.md): write a script that does or proves the work.

**New logic**

- [Foundational thinking](../principles/foundational-thinking.md): get the shape of the data right first.
- [Model the domain](../principles/model-the-domain.md): use a structure, not scattered conditions.
- [Type system discipline](../principles/type-system-discipline.md): make wrong states impossible to write.
- [Boundary discipline](../principles/boundary-discipline.md): check data where it enters, trust it inside.

**Changing a design**

- [Redesign from first principles](../principles/redesign-from-first-principles.md): design as if the new need had always been there.
- [Outcome-oriented execution](../principles/outcome-oriented-execution.md): aim for the end state, not smooth steps along the way.
- [Migrate callers, then delete old APIs](../principles/migrate-callers-then-delete-legacy-apis.md): don't keep two ways to do one thing.
- [Exhaust the design space](../principles/exhaust-the-design-space.md): compare two or three real options.
- [Experience first](../principles/experience-first.md): choose what's better for the user over what's easier to build.

**Retries and parallel work**

- [Make operations idempotent](../principles/make-operations-idempotent.md): running it twice gives the same result as once.
- [Separate before serializing shared state](../principles/separate-before-serializing-shared-state.md): avoid sharing before you add locks.

**Debugging**

- [Fix root causes](../principles/fix-root-causes.md): fix where it first went wrong.
- [Attack the premise](../principles/attack-the-premise.md): after two failed fixes, test the idea behind them.

**Checking**

- [Prove it works](../principles/prove-it-works.md): check the real thing.
- [Sequence verifiable units](../principles/sequence-verifiable-units.md): small steps, each checked.
- [Test behavior, not implementation](../principles/test-behavior-not-implementation.md): test what users can see.
- [Explain the number](../principles/explain-the-number.md): know what limits a measurement before you trust it.

**Running the work**

- [Guard the context window](../principles/guard-the-context-window.md): keep bulk out of the main chat.
- [Never block on the human](../principles/never-block-on-the-human.md): decide what can be undone, ask about what can't.
- [Encode lessons in structure](../principles/encode-lessons-in-structure.md): turn a repeated instruction into a check.
