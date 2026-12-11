# Work with an AI agent

Your agent edits the workspace files. Logicly gives you a shared view of those edits and a way to check them.

## Connect your agent

Open **Settings > Agents** and choose **Install** under **Skill**. This installs Logicly's instructions for your user on the server's machine, in `~/.agents/skills` and `~/.claude/skills`, where agents read them in every project: Claude Code reads `.claude/skills`, and Codex, Cursor, Gemini CLI, OpenCode, Copilot and Amp read `.agents/skills`.
From a terminal on that machine, the same is:

```sh
logicly skills install --user
```

To keep the instructions with one repository instead, run this from the workspace folder, which installs them into its `.agents/skills` and `.claude/skills`:

```sh
logicly skills install
```

For an agent that reads neither, supply its skills directory:

```sh
logicly skills install --into path/to/skills
```

Open the agent in the workspace folder.
Install again after a Logicly upgrade: **Settings > Agents** marks a copy of the skill that is another release's **Stale**, and any `logicly` command warns of it. Point at an agent's name there to see the file or folder behind it.

## Set the standard the agent writes to

If the project has no assigned standard, or its standard leaves a choice open, the agent looks for applicable conventions in repository instructions, relevant skills, project or site docs, and sources you point it to. It matches neighbouring routines where that guidance is silent and asks you if conflicting sources leave the choice unclear.
It writes no standard unless you ask for one.

To hold it to a written standard, write the project to one with `logicly standard use`. Before it writes logic, the agent runs `logicly standard show`, which gives it the project's conventions, the documents they cite and every rule `logicly check` will hold the project to, with each one's severity and options, so it knows the naming pattern before it names a tag.
See [Standards](Standards#what-a-check-holds-a-project-to).

To write down what the program already does, ask for it:

> Write a standard for this project from the program as it stands.

To start from a standard you already have, as text, a PDF, a Word document or a spreadsheet, give it to the agent and say so:

> Write a standard named site from our standard in docs/site-standard.pdf.

Review the draft before you rely on it.

## Give the agent a specific task

1. Select the relevant rung or tag in the viewer.
2. Choose **Pin**.
3. Add a short note describing the expected behavior.
4. Ask the agent to read `.logicly/context.md`.

For the Conveyor example, start with an explanation request:

> Read the pinned rung. Explain how Motor.Stop stops the line and how LineRunning stays on after StartPressed becomes false.

For an edit, describe the observable result:

> Add a controller BOOL named RunPermissive. Require it in the seal-in rung so the line stops when it becomes false. Validate the change and show me the modified rung.

The agent should read the project's `TREE.md`, make the complete edit, then validate it.
Rung logic and its new tag declaration belong in the same change.

## Review what changed

1. Open **Changes** on the ladder.
2. Check the new logic and tag definitions.
3. Read the findings and coverage statement.
4. Run a behavior test when the change affects behavior.

An agent can bring a rung into view with:

```sh
logicly show MainProgram/Main:0
```

That changes the viewer location, not the online state.

## Pins, notes and images

Pins are shared by the workspace and survive restarts.
Logicly regenerates `.logicly/context.md` when pins change. Do not edit that file directly.
A missing object is marked **Gone** so the note remains visible.

Use **Copy as context** for a one-time chat message.
Use **Annotate** to mark a screenshot and save or copy the PNG.
For a removed rung, pin its baseline row in Changes. The pin keeps the original commit and text.

## Controller work

An agent can read tags and run permitted operations.
Hardware writes require a person to [arm the target](Hardware-writes).
An arm does not expire automatically. Disarm the target when the session ends.

[Pin commands](CLI-pin) · [Skill installation](CLI-skills) · [Python automation](Python-automation)
