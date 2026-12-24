---
name: helmloom-help
description: Find the right helmloom skill for what you're trying to do.
argument-hint: "[your question]"
disable-model-invocation: true
---

# helmloom help

Answer the question, and give the user one prompt they can send: $ARGUMENTS

Don't start the work itself. If the message is really a task, say that `/orchestrate` runs it, and write the prompt for them. If the need is unclear, ask one question: start a task, understand something, check something, or change how helmloom works.

Read the skill you're about to recommend, at `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`. If it disagrees with this page, trust the skill. The user guide is in `${CLAUDE_PLUGIN_ROOT}/docs/`.

## Which one

| You want to | Type |
|---|---|
| Get a real task done with care | `/orchestrate` |
| **Understand** | |
| Understand a task that just finished | `/explain` |
| Know how some code works | `/how` |
| Know why it was built that way | `/why` |
| Hear the last reply again in plain words | `/bro` |
| Catch up on this chat | `/ketchup` |
| Catch up on past chats about a topic | `/recall` |
| **Before you start** | |
| Check that Claude understood you | `/in-your-own-words` |
| Get a better prompt | `/sharpen` |
| Learn the right words for your idea | `/reframe` |
| Settle a design before code | `/architect` |
| Compare several attempts | `/arena` |
| Handle something big or unusual | `/figure-it-out` |
| **Check work** | |
| Have reviewers attack a change | `/interrogate` |
| See what a small change could break | `/blast-radius` |
| Check a speed or performance number | `/benchmark-checklist` |
| Run the same check across many parts | `/swarm` |
| Fix a bug test-first | `/tdd` |
| Give Claude a way to test your real app | `/create-verification-skill`, later `/maintain-verification-skill` |
| **Clean up** | |
| Remove the signs of AI writing | `/unslop` |
| Write or review docs | `/technical-writing` |
| Remove needless comments | `/no-comments` |
| Follow TypeScript rules | `/typescript-best-practices` |
| **Make it yours** | |
| Choose models and cost | `/helmloom-setup` |
| Turn your habits into a skill | `/automate-me` |
| Save what a chat taught | `/reflect` |
| Stop a mistake from coming back | `/correct` |
| Shorten instructions for agents | `/no-prose` |
| Keep a log of decisions | `/show-me-your-work` |

If another command has the same name, add the prefix: `/helmloom:explain`.

## Close calls

- `/explain` covers a finished task from every side. `/how` covers how existing code works. `/bro` only rewords the last message.
- `/arena` gives everyone the same job and keeps the best. `/swarm` gives everyone a different part.
- `/interrogate` looks for problems in a change. `/blast-radius` looks for problems the change causes elsewhere.
- `/ketchup` covers this chat. `/recall` covers earlier ones.

## Common questions

- **It did nothing on its own.** That's by design. Every helmloom skill waits for you to type it.
- **It stopped following the rules after the task.** `/orchestrate` covers one task. Type it again for the next.
- **It keeps asking before a command.** The guard asks before merging, deploying, deleting, and messaging, until the chat ends. See `docs/safety-and-logs.md`.
- **It costs too much.** Run `/helmloom-setup` and pick "Spend less". Keep `/orchestrate` for work that needs care.
- **Watch a pull request until it's merged.** Use Claude Code's own `/steward`.

A good prompt says what you want and how you'll know it's done. "Add CSV export to the reports page. Done means the file opens in Excel with the right columns." Leave out the steps, because the playbook has them.

**Reply:** the answer first, then one prompt to copy. Keep it short.
