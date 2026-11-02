# Files and configuration

Your editable project and test files belong in the workspace.
Connection credentials, local history and generated output have separate locations.

## Workspace layout

```text
plant/
  Conveyor/
    TREE.md
    RSLogix5000Content/
  tests/
    specs/
    fragments/
  models/
  harness.yaml
  .logicly/
    projects.json
    targets.json
```

Read the imported project's `TREE.md` before editing its file structure.
It explains the root metadata, object fragments, ordering and stored-data conventions for that tree.
Use an editor, coding agent or [Python transform](Python-project-reference); the viewer reads these files and refreshes automatically.

Commit project files, specs, fragments, models, `harness.yaml` and workspace registrations together.
Keep a Git baseline before making changes you want to compare.

## Project register

`.logicly/projects.json` lists imported and derived projects:

```json
{
  "projects": [{ "name": "Conveyor", "treeDir": "Conveyor", "source": "Conveyor.L5X" }]
}
```

`explode` and project operations maintain it. `treeDir` locates the editable tree; `source` records its origin.
Prefer those commands to hand-editing registrations.

## Target register

`.logicly/targets.json` contains connection settings, not permission to write:

```json
{
  "targets": [
    {
      "name": "echo",
      "address": "192.0.2.10",
      "slot": 0,
      "description": "Motor test emulator",
      "via": ["echo-box", "studio"]
    }
  ]
}
```

`slot` defaults to zero. Omit `via` for the local engine.
`via` lists engine agents in order. Tags, holds and arms use the first; downloads, mode changes,
Echo's clock and snapshots, and runs use the first that can do them. Only an emulator may list more
than one.
Names use letters, digits, `_` and `-`.
The target's class is obtained from a live probe, not declared in this file.

## Harness

`harness.yaml` at the workspace root says what the workspace tests with:

```yaml
version: 1
project: ConveyorSim
models:
  - models/motor_feedback.py
specs: tests/specs
```

| Key       | Meaning                                                                                             |
| --------- | --------------------------------------------------------------------------------------------------- |
| `version` | Always `1`.                                                                                         |
| `project` | The registered project the specs resolve against. `test run` and `test validate` use it by default. |
| `models`  | Workspace-relative Python model files. Every run and sim hosts them, on emulators only.             |
| `specs`   | The spec root. Every `.yaml` and `.yml` under it is a spec, and the viewer's Tests view lists them. |

Every key but `version` is optional. Without `specs`, or without the file, existing `tests/specs/` and top-level `specs/` directories are the spec roots.
Without `models`, runs host no models.
Keep fragments outside every spec root.
A command can run a spec outside the spec roots, but the viewer will not offer it there.

Models once lived on targets, and spec roots in `.logicly/harnesses.json`. Logicly now refuses both and names `logicly harness init`, which writes `harness.yaml` from them and removes them. See [Upgrade a workspace to a harness](Plant-models#upgrade-a-workspace-to-a-harness).

## Generated and local files

| Workspace path                       | Contents                                |
| ------------------------------------ | --------------------------------------- |
| `.logicly/index/<project>.json`      | Regenerated project index               |
| `.logicly/derived/<name>/`           | Generated simulation project and export |
| `.logicly/context.md`                | Regenerated pinned context for an agent |
| `.logicly/state/pins.json`           | Pins and notes                          |
| `.logicly/state/watch.json`          | Viewer watch list                       |
| `.logicly/state/baseline.json`       | Chosen Git comparison baseline          |
| `.logicly/state/pairing.json`        | Local engine's controller pairings      |
| `.logicly/state/audit.jsonl`         | Local engine's hardware-write audit     |
| `.logicly/state/runs.jsonl`          | Test case records                       |
| `.logicly/state/verifications.jsonl` | Studio verification records             |
| `.logicly/state/loads.jsonl`         | Successful downloads                    |

These are local or generated files and should be ignored by Git.
Remote engines keep their own pairing and audit state; use the paths reported by that engine.
Run and simulation reports identify their artifact/log directories.
Journals rotate at 8 MiB, retaining the previous file with a `.1` suffix.
Project removal preserves history.

## Per-user locations

| Contents                                                 | Linux and macOS default                                                           | Windows default                             |
| -------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------------------------------------- |
| Configuration, token, CA, engine/workspace registrations | `~/.config/logicly`                                                               | `%APPDATA%\logicly`                         |
| Daemon logs                                              | `~/.local/state/logicly`                                                          | `%LOCALAPPDATA%\logicly`                    |
| Scripting                                                | `~/.local/share/logicly`                                                          | `%LOCALAPPDATA%\logicly`                    |
| Discovery record                                         | `$XDG_RUNTIME_DIR/logicly`, otherwise temporary directory's `logicly-controllers` | Temporary directory's `logicly-controllers` |

On Linux/macOS, `XDG_CONFIG_HOME`, `XDG_STATE_HOME` and `XDG_DATA_HOME` override the corresponding base directories.
`XDG_RUNTIME_DIR` changes discovery storage where set.
Windows service paths belong to its service account.

## Environment variables

| Variable                | Purpose                                                |
| ----------------------- | ------------------------------------------------------ |
| `LOGICLY_DAEMON`        | Remote HTTPS daemon URL                                |
| `LOGICLY_TOKEN`         | Authentication token for CLI requests                  |
| `NODE_EXTRA_CA_CERTS`   | Additional trusted CA certificates in a PEM file       |
| `LOGICLY_ENGINE`        | Explicit engine executable path                        |
| `LOGICLY_REPO`          | Release repository; default `zanotra/logicly-releases` |
| `LOGICLY_DOWNLOAD_BASE` | Release mirror containing assets and metadata          |
| `LOGICLY_VERSION`       | Version selected by installation scripts               |
| `LOGICLY_INSTALL`       | Installer's destination root                           |
| `LOGICLY_ARCHIVE`       | Installer's local CLI archive                          |

Most users need none of these. See [Network access](Network-access) and [Install and update](Install-and-update) for complete procedures.
Use [Settings](Settings-and-shortcuts) for viewer appearance, notifications and update preferences.

## Back up a workspace

Commit the editable tree and test/configuration files.
Separately copy history and run artifacts you need to retain beyond rotation.
Keep original exports when they are part of your project records.
Recreate derived projects and indexes from their sources rather than treating them as the authoritative copy.

[Workspaces](Workspaces-and-projects) · [Hardware permission configuration](Hardware-writes)
