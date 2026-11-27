# updates

Check release availability, and choose automatic update checks and installs.

## Example

```sh
logicly updates
logicly updates check
logicly updates automatic on
logicly updates automatic off
logicly updates install on
```

## What to know

Automatic checks are off until enabled. When enabled, they run at startup and daily. A check installs nothing unless automatic installs are also on: then a server that restarts itself installs the release once nothing has run for five minutes, and the desktop app installs it as you quit, with nothing running. A failed install is not tried again on its own; **Update** in Settings tries it again. The report includes check and preference errors.

## updates

```text
logicly updates [OPTIONS] [COMMAND]
```

### Commands

| Name        | Description                                                                                                                                              |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `check`     | Check once, including when automatic checks are off                                                                                                      |
| `automatic` | Answer whether to check anonymously at daemon start and daily; until answered, checks are off                                                            |
| `install`   | Install a release a check finds without being asked: once the daemon has been idle for five minutes, or as the desktop app quits; needs automatic checks |

## updates check

```text
logicly updates check [OPTIONS]
```

Check once, including when automatic checks are off

## updates automatic

```text
logicly updates automatic [OPTIONS] <CHOICE>
```

Answer whether to check anonymously at daemon start and daily; until answered, checks are off

### Arguments

| Name       | Description                |
| ---------- | -------------------------- |
| `<CHOICE>` | [possible values: on, off] |

## updates install

```text
logicly updates install [OPTIONS] <CHOICE>
```

Install a release a check finds without being asked: once the daemon has been idle for five minutes, or as the desktop app quits; needs automatic checks

### Arguments

| Name       | Description                |
| ---------- | -------------------------- |
| `<CHOICE>` | [possible values: on, off] |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
