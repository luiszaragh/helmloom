---
name: create-verification-skill
description: Generate a project skill that drives your real app and proves features work.
argument-hint: "[the app, if the repo has several]"
disable-model-invocation: true
---

# Create a verification skill

Give this project a scripted way to start the real app, use a feature the way a person would, and capture proof. The result is a project skill at `.claude/skills/verify-<app>/`. Its reader is an agent in the middle of a task who has never seen the app. App: $ARGUMENTS

Ask the user before you delete anything while you write or prove the skill.

## 1. Learn the app from the repo

Answer these from the code. Ask the user only what you can't observe.

- **Surface:** what does a person touch? A web page, a command line tool, a desktop or mobile app, an API, a library? Pick the main one and note the rest.
- **Run:** how does it start locally? Prefer the command the repo documents. Note ports, environment variables, seed data, and sign-in.
- **Drive:** how can an agent use it? Look for an existing harness first: Playwright or Cypress tests, `expect` scripts, a debug port, endpoints that `curl` can reach. Otherwise use a browser for web and Electron, `tmux` for a terminal app, or plain HTTP for a service.
- **Observe:** what proof can you capture? Screenshots, terminal output, responses, logs, exit codes, database rows.
- **Isolate:** can two copies run side by side, with separate ports and data? If not, the skill must say so and refuse to drive a copy the user is using.

If the app doesn't build or start, fix that first or report exactly what fails. If something irrelevant blocks startup, such as a sample config file, the skill may create it, marked as scaffolding and listed for cleanup.

## 2. Write the skill

Create `.claude/skills/verify-<app>/SKILL.md`. The frontmatter needs `name: verify-<app>` and a `description` that names the app, the surface, and when to use it. Without frontmatter the skill never registers. Fill these sections with what you found, and leave no placeholders:

- **Launch.** The exact start command and how to tell that the app is usable. A running process isn't enough: a database can answer health checks while its setup scripts are still running. It must work from an empty data folder, including migrations and seed data. Include how to stop it. For a short-lived command line tool, launch means building once, then giving each check its own terminal session.
- **Doctor.** One read-only check that this copy is worth using: it's running, it's the right version, the port is ours, and sign-in works. Agents run it first when something looks off.
- **Drive.** Real commands and selectors from this repo. Prefer handles that stay put, such as ARIA labels, data attributes, prompts, and routes, over screen coordinates and tab order.
- **Evidence.** What to capture and where it goes. Use the path a real person takes, not internal setters or test-only endpoints. Capture the action and the result, not only the last screen. Check side effects too, such as files written and rows added. Mock only an outside system. When there's a dry-run mode, observe what it really skips. Some still use the network.
- **Cleanup.** Stop what this run started, by its own process id and never by name. Delete only what the run created, naming each path. Never remove the evidence.
- **Helpers.** Every script is executable, and the skill shows how to call it.

## 3. Map the features

Create `.claude/skills/verify-<app>/features/README.md` as an index, plus one file for each of the three to five main features. Follow the example in `${CLAUDE_PLUGIN_ROOT}/skills/create-verification-skill/references/feature-map-example/`. Each file has four headings:

- `Sub-features`
- `How to get to it (user POV)`
- `Driving it with <harness>`
- `Gotchas`

Say what someone would see that proves the feature works. If the seed data is missing something a check needs, let the check fail and explain under `Gotchas`. Never weaken a check to make it pass.

## 4. Prove it

Follow the new skill's own instructions from start to finish: launch, doctor, drive one feature, capture evidence, clean up. Then confirm that the evidence is still there. Fix what fails, and clean up after each failed try so that no process or port is left behind.

A skill that has never been run is a draft. If you proved it somewhere other than the real target, such as in a container, list the setup steps the real target will need. Those stay unverified.

**Reply:** where the skill is, what it can drive, the evidence from the run, and what is unverified. Mention that `/maintain-verification-skill` keeps it up to date.
