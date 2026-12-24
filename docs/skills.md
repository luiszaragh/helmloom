# Skills

Type any of these in Claude Code. You can add details after the name, such as `/how does login work`. If another command has the same name, add the prefix: `/helmloom:explain`.

Not sure which one? Ask `/helmloom-help`.

## Do the work

| Command | What it does |
|---|---|
| `/orchestrate` | Runs one task from start to finish, with a playbook, subagents, and a review |
| `/figure-it-out` | Designs a plan for something large or unusual, then runs it with a log |
| `/swarm` | Runs the same job across many parts at once and gives you one report |
| `/arena` | Gets several attempts at the same thing and builds the best one from them |
| `/tdd` | Fixes a bug by writing a failing test first |

## Understand

| Command | What it does |
|---|---|
| `/explain` | Explains a finished task: what changed, how it works, why, and what could break |
| `/how` | Explains how a part of the code works |
| `/why` | Finds out why something was built that way, from the project's history |
| `/bro` | Says the last message again in plain words |
| `/ketchup` | Catches you up on this chat and lists what needs your decision |
| `/recall` | Rebuilds your context on a topic from past chats |

## Before you start

| Command | What it does |
|---|---|
| `/in-your-own-words` | Has Claude say back what it thinks you want |
| `/sharpen` | Rewrites your prompt to ask for deeper work |
| `/reframe` | Teaches you the expert words for what you're building |
| `/architect` | Settles the structure before any code is written |

## Check

| Command | What it does |
|---|---|
| `/interrogate` | Has several reviewers try to break a change |
| `/blast-radius` | Finds what a small change could break somewhere else |
| `/benchmark-checklist` | Checks a performance number before you trust it |
| `/create-verification-skill` | Gives Claude a way to use your real app and prove that features work |
| `/maintain-verification-skill` | Keeps that up to date as the app changes |
| `/show-me-your-work` | Keeps a log of decisions during long work |

## Clean up

| Command | What it does |
|---|---|
| `/unslop` | Removes the signs of AI writing |
| `/technical-writing` | Writes or reviews docs to a clear standard |
| `/no-comments` | Removes comments that don't help, and fixes the code they covered for |
| `/typescript-best-practices` | Applies TypeScript rules to the files you're working on |

## Make it yours

| Command | What it does |
|---|---|
| `/helmloom-setup` | Chooses the model and effort for each role |
| `/helmloom-help` | Points you to the right command |
| `/automate-me` | Builds a personal skill from how you work |
| `/reflect` | Turns what a chat taught into edits to your skills |
| `/correct` | Stops a repeated mistake by adding a check |
| `/no-prose` | Shortens the instructions written for agents |

## Left out of pstack on purpose

- `make-bot-ui` needs Cursor and Grok Bot.
- `ketchup-video` only turns `/ketchup` into a video.
- `statechart` and the two formal-verification skills need specialist proof tools.
- pstack's review panels mix models from several companies. Claude Code runs Claude models only, so here each reviewer gets a different angle instead.
