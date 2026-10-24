# status

Show the daemon, workspaces, engines, active work and hardware arms.

## Example

```sh
logicly status
logicly status --json
```

## What to know

This does not start a daemon. No running daemon is a successful answer. Scripts should read the JSON `running` field.

An engine can support tag access while Studio or Echo operations are unavailable. Read the reason beside each capability. See [Troubleshooting](Troubleshooting).

## status

```text
logicly status [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
