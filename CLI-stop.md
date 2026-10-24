# stop

Stop the background service and wait for it to finish.

## Example

```sh
logicly status
logicly stop
```

## What to know

Stopping ends simulations, cancels active tests and clears interactive hardware arms. Test cleanup runs before shutdown. A timeout reports the process and log path.

Stopping an already stopped daemon succeeds. This command also works when the CLI and daemon versions differ.

## stop

```text
logicly stop [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
