# updates

Check release availability and choose automatic update checks.

## Example

```sh
logicly updates
logicly updates check
logicly updates automatic on
logicly updates automatic off
```

## What to know

Automatic checks are off until enabled. When enabled, they run at startup and daily. Checks never install an update. The report includes check and preference errors.

## updates

```text
logicly updates [OPTIONS] [COMMAND]
```

### Commands

| Name        | Description                                                                                   |
| ----------- | --------------------------------------------------------------------------------------------- |
| `check`     | Check once, including when automatic checks are off                                           |
| `automatic` | Answer whether to check anonymously at daemon start and daily; until answered, checks are off |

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

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
