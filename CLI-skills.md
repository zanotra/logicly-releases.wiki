# skills

Install Logicly instructions for your coding agent.

## Example

```sh
logicly skills install --user
logicly skills install
logicly skills install --into .agents/skills
```

## What to know

`--user` installs into `~/.claude/skills`, which Claude Code reads in every project; **Settings > Agent skill** does the same. Otherwise the default destination is `.claude/skills` under the current directory. Use the directory your agent actually reads.

Installation replaces the bundled skill directory as a whole. Keep project conventions outside it. Run this again after upgrading Logicly. See [Work with an AI agent](AI-agent).

## skills

```text
logicly skills [OPTIONS] <COMMAND>
```

### Commands

| Name      | Description                                                                                             |
| --------- | ------------------------------------------------------------------------------------------------------- |
| `install` | Copy the skills of the pack that came with this CLI into a repo, replacing what an earlier install left |

## skills install

```text
logicly skills install [OPTIONS]
```

Copy the skills of the pack that came with this CLI into a repo, replacing what an earlier install left

### Options

| Name           | Description                                                                            |
| -------------- | -------------------------------------------------------------------------------------- |
| `--into <DIR>` | Where the skills go (default: .claude/skills)                                          |
| `--user`       | Install for this user, into ~/.claude/skills, which Claude Code reads in every project |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
