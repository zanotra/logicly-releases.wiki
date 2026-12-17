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

Assign a standard to a project with `logicly standard use <name> --project <project>` (omit `--project` to assign it to every source project in the workspace). Before editing logic, the agent runs `logicly standard show` to read the project's conventions, cited documents, and active rule settings so it follows naming and pattern rules up front.

If no standard is assigned, the agent checks repository instructions, skills, and project docs, falls back to matching neighbouring routines, and asks if sources conflict. To draft a standard from existing logic or a site document, see [Write a standard](Standards#write-a-standard).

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
If a pin is unconfirmed, check **Pins** before trying again. A lost response can follow a saved pin. In the inspector, the draft stays beside the failed pin. Expand **Details** for the reason.
Logicly regenerates `.logicly/context.md` when pins change. Do not edit that file directly.
A missing object is marked **Gone** so the note remains visible.

Use **Copy as context** for a one-time chat message.
Use **Annotate** to mark a screenshot and save or copy the PNG.
An agent can draw rungs itself, with no viewer open: `logicly rung MainProgram/Main:4 --render rung.png` draws a rung, `--rungs 2-6` picks rungs of a routine, and `logicly changes MainProgram/Main --render changes.png` draws what changed.
For a removed rung, pin its baseline row in Changes. The pin keeps the original commit and text.

## Controller work

An agent can read tags and run permitted operations.
Hardware writes require a person to [arm the target](Hardware-writes).
An arm does not expire automatically. Disarm the target when the session ends.

[Pin commands](CLI-pin) · [Skill installation](CLI-skills) · [Python automation](Python-automation)
