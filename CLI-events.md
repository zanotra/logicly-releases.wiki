# events

Follow navigation, project reload and Git events from the daemon.

## Example

```sh
logicly events --json
```

## What to know

Useful when an agent needs to know that an edit reached the viewer. Each JSON line has an event name and receipt time. This stream contains events, not live tag values. Ctrl+C exits `130`. A daemon shutdown ends it with `0`.

## events

```text
logicly events [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
