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
  standard/
    standard.yaml
    conventions.md
  logicly.yaml
  .logicly/
    projects.json
    targets.json
    derived/
      projects.json
```

Read the imported project's `TREE.md` before editing its file structure.
It explains the root metadata, object fragments, ordering and stored-data conventions for that tree.
Use an editor, coding agent or [Python transform](Python-project-reference); the viewer reads these files and refreshes automatically.

Commit project files, specs, fragments, models, the `standard/` copy, `logicly.yaml` and workspace registrations together.
Keep a Git baseline before making changes you want to compare.

## Project register

The register is two files, read together:

- `.logicly/projects.json` lists the source projects, the ones the repository holds. Commit it.
- `.logicly/derived/projects.json` lists the derived projects: simulations, copies made from another project, and trees inside `.logicly/` or in a folder Git ignores. It stays on the machine that built them, and Git leaves the whole `.logicly/derived/` folder alone.

```json
{
  "projects": [{ "name": "Conveyor", "treeDir": "Conveyor", "source": "Conveyor.L5X" }]
}
```

`explode` and project operations maintain both. `treeDir` locates the editable tree; `source` records its origin.
A derived entry also records where it came from: `parent` for a copy, or `simulation` with the parent and everything the build was asked for.
A build or a test run never changes `projects.json`, so it stays as committed.

Prefer those commands to hand-editing registrations.
If a script adds a derived project to `projects.json`, the daemon moves it to the derived register and `logicly status` says so.
It does the same, once, for the simulations an older logicly registered in `projects.json`; commit the change.
A fresh clone has no derived projects until a build registers them.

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

## Workspace file

`logicly.yaml` at the workspace root holds what you configure for the workspace: its harness, what a check runs under and the standard it is written to.
It is optional. Without it, every setting below takes its default.

```yaml
version: 1
harness:
  project: ConveyorSim
  models:
    - models/motor_feedback.py
  specs: tests/specs
check:
  profile: strict
  target: echo
  severities:
    validate.duplicate-writer: info
  suppress:
    - kind: validate.duplicate-writer
      tag: Motor
      reason: the jog and run routines never run together
      until: 2027-03-31
  shared:
    add-on-instructions: Library
    data-types: Library
standard:
  name: line
  version: 1
  digest: sha256:c4aaf652a2aa02d5e7871f1aef374d9109a98e0cf8b5ee3165032bb9e0207086
  path: standard
```

`version` is always `1`. A mistake is refused with the line it is on, by every command that reads the file.
Editors can check it against [logicly.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/logicly.schema.json).

### Harness

The `harness` section says what the workspace tests with:

| Key           | Meaning                                                                                                                                                |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `project`     | The registered project the specs resolve against. `test run` and `test validate` use it by default.                                                    |
| `controllers` | Instead of `project`, the controllers of a system tested together. See [A system of controllers](#a-system-of-controllers).                            |
| `models`      | Workspace-relative Python model files. Every run and sim hosts them, on emulators only.                                                                |
| `specs`       | The spec root. Every `.yaml` and `.yml` under it is a spec, and the viewer's Tests view lists them.                                                    |
| `layouts`     | Workspace-relative [plant layouts](Plant-layouts) a model's line is built from, outside every spec root.                                               |
| `start`       | The start state every run starts from: `snapshot`, the Echo snapshot's name, and `reset`, the fragment that makes it. See [Start state](#start-state). |

Every key is optional. Without `specs`, or without the section, existing `tests/specs/` and top-level `specs/` directories are the spec roots.
Without `models`, runs host no models.
`harness check`, `test validate` and every run check each layout, and a model's wiring against it, before anything is held.
Keep fragments outside every spec root.
A command can run a spec outside the spec roots, but the viewer will not offer it there.

#### Start state

`start` names the state every run of the harness starts from, so a case never inherits what the last run or a person left on the controller:

```yaml
version: 1
harness:
  project: StackingChainSim
  models: [stacking/plant.py]
  start:
    snapshot: stacking-ready # the Echo snapshot every run starts from
    reset: stacking/fragments/start-state.yaml # the fragment that makes it
```

- `snapshot` is a name Echo takes: at most 40 characters, no control characters, and no space at either end.
- A system names one snapshot for each controller: `snapshot: { line: line-ready, skid: skid-ready }`. Every controller has one, and no other is named.
- `reset` is a workspace-relative fragment. `logicly harness start record` runs it with the models hosted, then saves the snapshot. See [Start every run from a start state](Run-tests#start-every-run-from-a-start-state).
- A harness without `start` starts each run from whatever the controllers hold.

#### A system of controllers

Controllers that exchange data, such as a line and a skid each producing tags for the other, are tested as one system.
Name each controller, the project its addresses resolve against, and its remote controller modules that reach another controller of the system:

```yaml
version: 1
harness:
  controllers:
    line:
      project: LineSim
      links: { SkidPeer: skid } # module in LineSim's I/O tree: the controller it reaches
    skid:
      project: SkidSim
      links: { LinePeer: line }
  link: { step: 100ms } # optional: step coarser than the links' RPI, for speed
  models: [tests/models/coupling.py]
  specs: tests/specs
```

- A harness names `project` or `controllers`, never both, and `controllers` names two or more.
- A controller's name is letters, digits, `_` and `-`, unique whatever its case.
- Each link reaches another controller of the harness.
- Specs and models address each tag as `<controller>/<address>`, such as `skid/FromLine.Word`. See [Address a system of controllers](Test-spec-reference#address-a-system-of-controllers).
- `link: { step }` replaces the shortest RPI of the links as the controller time each step covers. A coarser step runs faster, and data crosses a link up to one step late.
- `test validate` checks a system's specs against every controller's project, and `test run` runs each case on every controller at once. See [Test a system of controllers](Run-tests#test-a-system-of-controllers).
- `logicly sim` plays the models across every controller's target at once. See [Run a system interactively](Plant-models#run-a-system-interactively).

The harness once lived in `harness.yaml`, its models on targets and its spec roots in `.logicly/harnesses.json`. Logicly now refuses all three and names `logicly harness init`, which moves them into `logicly.yaml`. See [Upgrade a workspace to a harness](Plant-models#upgrade-a-workspace-to-a-harness).

### Check

The `check` section says what [`logicly check`](Check-a-change) runs under. A flag given to `check` overrides it for that run.

| Key          | Meaning                                                                                                                                                                                                                                                               |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `baseline`   | What `changes` compares against: `base-branch`, the merge-base with the base branch, or `head`. Default: the workspace's baseline, as set in the viewer. A baseline that will not read is measured against the base branch, and the check says why beside the commit. |
| `target`     | The registered target `test` runs the specs on, through a running daemon. Without one, `test` is not run. See [Run specs in CI](Run-specs-in-CI).                                                                                                                     |
| `profile`    | `default` or `strict`. See [Profiles](Check-a-change#profiles).                                                                                                                                                                                                       |
| `severities` | A [kind](Check-a-change#result-kinds) and the severity it takes: `error`, `warning` or `info`, in place of the profile's or the standard's. A validation error cannot be changed.                                                                                     |
| `suppress`   | Kinds that do not count: each entry has a `kind`, a `reason`, and a `routine` or a `tag`, or neither for the whole workspace; `until` is an optional last date.                                                                                                       |
| `shared`     | The registered project the workspace's add-on instructions (`add-on-instructions`) and data types (`data-types`) come from. See [below](#shared-definitions).                                                                                                         |

A suppression always has a reason. To suppress on one rung, write it in that rung's comment instead, so it moves with the rung:

```text
logicly: allow validate.duplicate-writer "the jog and run routines never run together"
```

A validation error can never be suppressed.

#### Shared definitions

`check.shared` names the project that holds the add-on instructions and data types the workspace's other projects carry, such as a library. [`differs-between-projects`](Check-a-change#definitions-that-differ-between-projects) then compares each other project's with that project's alone, and says which is the source. Without it, each project is compared with every other.

- Each key is optional, and both may name the same project.
- In a Micro800 workspace, `add-on-instructions` names where the user-defined function blocks and functions come from.
- A name that is no project of the workspace, or a simulation, stops the check with exit `2`.

A standard's `shared` says in words where a site's definitions come from; `check.shared` names the project that holds them in this workspace.

Which rules run, and at what severity, is the [standard](Standards)'s to say, not this file's. A `check` section that still has `rules:` is refused: delete it, and apply a standard to set the rules.

### Standard

The `standard` section names the standard the workspace carries a copy of. `logicly standard apply` writes it; you do not edit it by hand. Without it, the workspace follows the existing code. See [Standards](Standards).

| Key       | Meaning                                                                                                   |
| --------- | --------------------------------------------------------------------------------------------------------- |
| `name`    | The standard's name                                                                                       |
| `version` | The version applied                                                                                       |
| `digest`  | The digest of the copy's files as applied, which tells a copy edited in the workspace from the library's  |
| `path`    | The folder the copy is in, from the workspace root. `apply` writes `standard` and keeps a path you change |

## Generated and local files

| Workspace path                       | Contents                                                                                                |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| `.logicly/index/<project>.json`      | Regenerated project index                                                                               |
| `.logicly/derived/<name>/`           | Generated simulation project, its export and the redirects it was built with                            |
| `.logicly/derived/projects.json`     | Derived project register                                                                                |
| `.logicly/context.md`                | Regenerated pinned context for an agent                                                                 |
| `.logicly/state/pins.json`           | Pins and notes                                                                                          |
| `.logicly/state/watch.json`          | Viewer watch list                                                                                       |
| `.logicly/state/baseline.json`       | Chosen Git comparison baseline                                                                          |
| `.logicly/state/pairing.json`        | Local engine's controller pairings                                                                      |
| `.logicly/state/audit.jsonl`         | Local engine's hardware-write audit                                                                     |
| `.logicly/state/runs.jsonl`          | Test case records                                                                                       |
| `.logicly/state/runs/<id>/models/`   | Each case's model log, and its world's pose hashes, one line an advance: `<time in µs> <hash> <layout>` |
| `.logicly/state/verifications.jsonl` | Studio verification records                                                                             |
| `.logicly/state/loads.jsonl`         | Successful downloads                                                                                    |
| `.logicly/state/reports.jsonl`       | Check report sections                                                                                   |
| `.logicly/state/starts.json`         | The recorded start state                                                                                |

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
| Your library of standards                                | `~/.local/share/logicly/standards`                                                | `%LOCALAPPDATA%\logicly\standards`          |
| Discovery record                                         | `$XDG_RUNTIME_DIR/logicly`, otherwise temporary directory's `logicly-controllers` | Temporary directory's `logicly-controllers` |

On Linux/macOS, `XDG_CONFIG_HOME`, `XDG_STATE_HOME` and `XDG_DATA_HOME` override the corresponding base directories.
`XDG_RUNTIME_DIR` changes discovery storage where set.
Windows service paths belong to its service account.

## Environment variables

| Variable                | Purpose                                                 |
| ----------------------- | ------------------------------------------------------- |
| `LOGICLY_DAEMON`        | Remote HTTPS daemon URL; empty or blank counts as unset |
| `LOGICLY_TOKEN`         | Authentication token for CLI requests                   |
| `NODE_EXTRA_CA_CERTS`   | Additional trusted CA certificates in a PEM file        |
| `LOGICLY_ENGINE`        | Explicit engine executable path                         |
| `LOGICLY_REPO`          | Release repository; default `zanotra/logicly-releases`  |
| `LOGICLY_DOWNLOAD_BASE` | Release mirror containing assets and metadata           |
| `LOGICLY_VERSION`       | Version selected by installation scripts                |
| `LOGICLY_INSTALL`       | The install command's CLI destination root              |
| `LOGICLY_APPLICATIONS`  | The install command's folder for the macOS app          |
| `LOGICLY_ARCHIVE`       | The install command's local CLI archive                 |

Most users need none of these. See [Network access](Network-access) and [Install and update](Install-and-update) for complete procedures.
Use [Settings](Settings-and-shortcuts) for viewer appearance, notifications and update preferences.

## Back up a workspace

Commit the editable tree and test/configuration files.
Separately copy history and run artifacts you need to retain beyond rotation.
Keep original exports when they are part of your project records.
Recreate derived projects and indexes from their sources rather than treating them as the authoritative copy.

[Workspaces](Workspaces-and-projects) · [Hardware permission configuration](Hardware-writes)
