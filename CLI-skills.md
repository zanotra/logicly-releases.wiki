# skills

Install Logicly instructions for your coding agent.

## Example

```sh
logicly skills install --user
logicly skills install
logicly skills install --into path/to/skills
```

## What to know

The install writes a copy into `.agents/skills`, which Codex, Cursor, Gemini CLI, OpenCode, Copilot and Amp read, and one into `.claude/skills`, which Claude Code reads, under the current directory. `--user` writes the same two below your home directory, which agents read in every project; **Settings > Agents** does the same. `--into` writes one directory instead, for an agent that reads neither. If one directory cannot be written, the command names it and the one it did write, and exits 2.

Installation replaces the bundled skill directory as a whole. Keep a workspace's conventions in its [standard](Standards) instead. Run this again after upgrading Logicly. See [Work with an AI agent](AI-agent).

## skills

```text
logicly skills [OPTIONS] <COMMAND>
```

### Commands

| Name                         | Description                                                                                                              |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| [`install`](#skills-install) | Copy the skills of the pack that came with this CLI into a repo, for every agent, replacing what an earlier install left |

## skills install

```text
logicly skills install [OPTIONS]
```

Copy the skills of the pack that came with this CLI into a repo, for every agent, replacing what an earlier install left

### Options

| Name           | Description                                                                                           |
| -------------- | ----------------------------------------------------------------------------------------------------- |
| `--into <DIR>` | The one directory the skills go in (default: .agents/skills and .claude/skills)                       |
| `--user`       | Install for this user, into ~/.agents/skills and ~/.claude/skills, which agents read in every project |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
