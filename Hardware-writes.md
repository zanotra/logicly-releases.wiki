# Hardware writes

Logicly reads controller identity before allowing a write.
Recognized emulators permit writes. Hardware targets require an interactive arm or a standing bench entry.

## Arm a target for a session

1. Open the **Targets** view from the activity rail. It probes each target as it opens.
2. Confirm its identity and address.
3. Choose **Arm for writes…** from the target's menu, then type the requested target name.
4. Disarm it when the work ends.

The terminal equivalent must be run by a person at an interactive terminal:

```sh
logicly target arm test-rack
logicly target disarm test-rack
```

An arm covers one target in one workspace. It has **no automatic expiry**.
The viewer shows a red frame and the target's armed duration.
Disarming, restarting the daemon, or losing the target's engine session ends the arm.
An AI agent or Python script cannot arm through this interface.

An arm permits operations; it does not reserve the controller.
A test run or script hold can still block another writer.

## What can still refuse a write

- The controller does not answer, or its identity differs from the paired controller.
- Another run, download or script holds the controller.
- The target is hardware and has no applicable arm.
- A standing bench entry excludes one of the written tags.
- The hardware audit record cannot be written.
- The controller rejects a tag address or value.

Read the named target, code and reason. A batch can reach the controller and fail for individual tags after other writes succeeded.

## Standing permission for a dedicated bench

A person can create `gate.json` for the **local engine**, under the daemon user's account.
Enrolled Windows engine services do not read this file. Hardware writes through those services require an interactive arm made through the daemon's viewer or terminal.

| System                       | File                             |
| ---------------------------- | -------------------------------- |
| Linux or macOS               | `~/.logicly/config/gate.json`    |
| Windows                      | `%APPDATA%\logicly\gate.json`    |
| Any, with `LOGICLY_HOME` set | `$LOGICLY_HOME/config/gate.json` |

```json
{
  "alwaysArmed": [{ "name": "test-rack", "tags": ["Test_*", "Motor.Cmd.*"] }]
}
```

This entry allows only matching tags. `*` matches any sequence of characters; other characters are literal.
Matching ignores case. An empty `tags` list and duplicate target names are configuration errors.
A bare name, such as `"test-rack"`, permits the whole target instead.
Tag-scoped permission does not grant controller-wide operations such as a download or mode change.

Standing permission persists until that person changes the file. **Disarm** ends the interactive arm, not a standing bench entry.
Keep this file outside the workspace and out of shared project configuration.

## Pairing and audit records

Pairing records bind a name to the controller first seen there.
After a controller swap, writes are refused until a person re-pairs the name with
`logicly target repair <name>`, typing the target name in a terminal.
The re-pair is made in every engine the target lists, and takes back an arm made for the old
controller.

Hardware writes are recorded before execution in the engine's audit journal.
The command reports its path. Records include time, target, identity, permission and requested values.
Emulator writes do not create hardware audit entries.

[Target commands](CLI-target) · [Troubleshooting](Troubleshooting)
