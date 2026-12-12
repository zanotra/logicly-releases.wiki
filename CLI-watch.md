# watch

Manage the tag list shown in the viewer's Watch panel.

## Example

```sh
logicly watch add LineRunning Motor.Start
logicly watch list
logicly watch remove Motor.Start
logicly watch set Motor.Stop LineRunning
logicly watch clear
```

## What to know

`set` replaces the whole list. These commands change the saved viewer list but print no live values. Use `logicly tag watch` to stream values in a terminal.

## watch

```text
logicly watch [OPTIONS] <COMMAND>
```

### Commands

| Name                      | Description                                            |
| ------------------------- | ------------------------------------------------------ |
| [`list`](#watch-list)     | List the workspace's persisted watch list              |
| [`clear`](#watch-clear)   | Clear the workspace's persisted watch list             |
| [`add`](#watch-add)       | Add tags to the workspace's persisted watch list       |
| [`remove`](#watch-remove) | Remove tags from the workspace's persisted watch list  |
| [`set`](#watch-set)       | Set the workspace's persisted watch list to these tags |

## watch list

```text
logicly watch list [OPTIONS]
```

List the workspace's persisted watch list

## watch clear

```text
logicly watch clear [OPTIONS]
```

Clear the workspace's persisted watch list

## watch add

```text
logicly watch add [OPTIONS] <TAGS>...
```

Add tags to the workspace's persisted watch list

### Arguments

| Name        | Description |
| ----------- | ----------- |
| `<TAGS>...` | Tag names   |

## watch remove

```text
logicly watch remove [OPTIONS] <TAGS>...
```

Remove tags from the workspace's persisted watch list

### Arguments

| Name        | Description |
| ----------- | ----------- |
| `<TAGS>...` | Tag names   |

## watch set

```text
logicly watch set [OPTIONS] <TAGS>...
```

Set the workspace's persisted watch list to these tags

### Arguments

| Name        | Description |
| ----------- | ----------- |
| `<TAGS>...` | Tag names   |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
