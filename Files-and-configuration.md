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
    layouts/
    parts/
  logicly.yaml
  .logicly/
    projects.json
    standards/
      line/
        rules.yaml
        conventions.md
        ref/
    suppressions.json
    targets.json
    derived/
      projects.json
    state/
      targets.json
```

Read the imported project's `TREE.md` before editing its file structure.
It explains the root metadata, object fragments, ordering and stored-data conventions for that tree.
Use an editor, coding agent or [Python transform](Python-project-reference); the viewer reads these files and refreshes automatically.

Commit project files, specs, fragments, models, layouts, part definitions, the workspace's standards in `.logicly/standards/`, its suppressions in `.logicly/suppressions.json`, `logicly.yaml` and workspace registrations together.
Keep a Git baseline before making changes you want to compare.

## Project register

The register is two files, read together:

- `.logicly/projects.json` lists the source projects, the ones the repository holds. Commit it.
- `.logicly/derived/projects.json` lists the derived projects: simulations, copies made from another project, trees a script registered with `--generated-by`, and trees inside `.logicly/` or in a folder Git ignores. It stays on the machine that built them, and Git leaves the whole `.logicly/derived/` folder alone.

```json
{
  "projects": [
    { "name": "Conveyor", "treeDir": "Conveyor", "source": "Conveyor.L5X", "standard": "line" }
  ]
}
```

`explode`, `project add` and project operations maintain both. `treeDir` locates the editable tree; `source` records its origin.
`standard`, on a source project, names the [standard](Standards) it is written to, one of the workspace's in `.logicly/standards/`. `logicly standard use` and `unset`, `logicly project new --standard` and the viewer's Standard page write it. A derived project has none of its own: one made from another follows that project's.
A derived entry also records where it came from: `parent` for a copy, `generatedBy` for a tree a script generated, or `simulation` with the parent and everything the build was asked for.
A build or a test run never changes `projects.json`, so it stays as committed.

Prefer those commands to hand-editing registrations; a script registers what it generated with [`logicly project add`](Workspaces-and-projects#register-a-tree-a-script-generates).
The first time this release holds a workspace on a machine, it moves the derived projects an older logicly registered in `projects.json` to the derived register, once, and the next command says so; commit the change.
A derived project written into `projects.json` after that stays there, and every command warns of it, naming the command that registers it where it belongs.
A fresh clone has no derived projects until a build registers them.

## Target register

The target register is two files, read together:

- `.logicly/targets.json` lists the targets the team shares. Commit it. `logicly target add` and the viewer's **Register a target** write it, as does `logicly echo create --shared`.
- `.logicly/state/targets.json` lists the targets kept on this machine: the Echo controllers that **New Echo controller**, or `logicly echo create` without `--shared`, makes. Git leaves `.logicly/state/` alone, so making and removing an Echo controller leaves what Git tracks as it was.

A name is registered in one of them only. The same name with different entries in both is refused, naming both files.
The first time this release holds a workspace on a machine, it moves each target in `.logicly/targets.json` that the last commit does not have to `.logicly/state/targets.json`, once, and the next command says so. Committed targets stay. Without a commit of `.logicly/targets.json`, nothing moves.

Both files hold connection settings, not permission to write:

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

## Suppressions

`.logicly/suppressions.json` holds the workspace's [suppressions](Check-a-change#suppress-a-result): each a reasoned decision that a kind of finding does not count at a place in one project. Commit it. **Allow** on a finding in Review and [`logicly suppression add`](CLI-suppression) write it, and **Remove** in Review or on the Standard page and `logicly suppression remove` take one out; the daemon writes it, so the two never write over each other.

```json
{
  "suppressions": [
    {
      "project": "Conveyor",
      "kind": "validate.duplicate-writer",
      "tag": "Motor",
      "reason": "the jog and run routines never run together",
      "until": "2027-03-31"
    }
  ]
}
```

- `project` is the registered project it holds in. A project made from another follows that one's suppressions.
- `kind` is `rules.<rule>` or `validate.<rule>`. A validation error can never be suppressed.
- `routine` (`<Program>/<Routine>` or `AOI:<AOI>/<Routine>`) or `tag` says where it holds; with neither, it holds anywhere in the project. A `tag` holds on its members too, and on every tag of that name, the controller's and each program's.
- `reason` is required, and `until`, a `YYYY-MM-DD` date, is the last day it holds.

A kind is suppressed once at a place. A mistake is refused with the line it is on, and a check that cannot read the file stops, naming it. One that suppresses nothing, because its day has passed or its tag, routine, rule or validation kind is gone, is a `validate.suppression` warning in the project's check.

To suppress on one rung, write it in that rung's comment instead, so it moves with the rung:

```text
logicly: allow validate.duplicate-writer "the jog and run routines never run together"
```

## Workspace file

`logicly.yaml` at the workspace root holds what you configure for the workspace: its harness and what a check runs under.
It is optional. Without it, every setting below takes its default.

```yaml
version: 1
harness:
  project: ConveyorSim
  models:
    - tests/models/motor_feedback.py
  specs: tests/specs
check:
  profile: strict
  target: echo
  severities:
    validate.duplicate-writer: info
  shared:
    add-on-instructions: Library
    data-types: Library
```

`version` is always `1`. A mistake is refused with the line it is on, by every command that reads the file.
Editors can check it against [logicly.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/logicly.schema.json).

### Harness

The `harness` section says what the workspace tests with:

| Key           | Meaning                                                                                                                                                |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `project`     | The registered project the specs resolve against. `test run` and `test validate` use it by default.                                                    |
| `controllers` | Instead of `project`, the controllers of a system tested together. See [A system of controllers](#a-system-of-controllers).                            |
| `models`      | Workspace-relative Python model files. Every run and session hosts them, on emulators only.                                                            |
| `specs`       | The spec root. Every `.yaml` and `.yml` under it is a spec, and the viewer's Tests view lists them.                                                    |
| `layouts`     | Workspace-relative [plant layouts](Plant-layouts) a model's line is built from, outside every spec root.                                               |
| `fragments`   | The folder of fragments a session's `use <name>` runs, as `<name>.yaml`, and the Plant view offers. Outside every spec root.                           |
| `definitions` | Workspace-relative files of the workspace's [own part definitions](Define-your-own-parts), outside every spec root, read in the order listed.          |
| `start`       | The start state every run starts from: `snapshot`, the Echo snapshot's name, and `reset`, the fragment that makes it. See [Start state](#start-state). |
| `build`       | How `project` is built, where it is a simulation. See [Build the harness project](#build-the-harness-project).                                         |
| `trace`       | `tags`, the tags every trace reads beside what the models and the layouts read. See [Trace more tags](#trace-more-tags).                               |

Every key is optional. Without `specs`, or without the section, existing `tests/specs/` and top-level `specs/` directories are the spec roots.
Without `models`, runs host no models.
`harness check`, `test validate` and every run check each layout, and a model's wiring against it, before anything is held.
Only the files `definitions` lists are read as definitions; a file it names that is missing, not a file, named twice or not a definition file is refused at the line that names it.
Keep fragments outside every spec root.
A command can run a spec outside the spec roots, but the viewer will not offer it there.

#### Trace more tags

Each case and session segment whose models play is traced: every tick, with what the models watch and what the layouts' lamps and pairs read.
`trace.tags` names more tags for every trace to read, as a spec names them:

```yaml
version: 1
harness:
  project: ConveyorSim
  models: [tests/models/belt.py]
  trace:
    tags: [Motor.Cmd.Start, Motor.Cmd.Stop]
```

- `--trace <tag>` on `test run` or `session` adds one for that run or session.
- Each is a bit, an integer or a REAL of a controller tag, at most 256 between them.
- The models are never handed them.
- `trace` needs `models`: a harness without them has no trace.

`harness check`, `test validate` and every run check each tag before anything is held.
Read a trace with [`test trace`](CLI-test#test-trace).

#### Start state

`start` names the state every run of the harness starts from, so a case never inherits what the last run or a person left on the controller:

```yaml
version: 1
harness:
  project: StackingChainSim
  models: [tests/models/stacking.py]
  start:
    snapshot: stacking-ready # the Echo snapshot every run starts from
    reset: tests/fragments/start-state.yaml # the fragment that makes it
```

- `snapshot` is a name Echo takes: at most 40 characters, no control characters, and no space at either end.
- A system names one snapshot for each controller: `snapshot: { line: line-ready, skid: skid-ready }`. Every controller has one, and no other is named.
- `reset` is a workspace-relative fragment. `logicly harness start record` runs it with the models hosted, then saves the snapshot. See [Start every run from a start state](Run-tests#start-every-run-from-a-start-state).
- A harness without `start` starts each run from whatever the controllers hold.

#### Build the harness project

A simulation `harness.project` names is not in a fresh clone until it is built. `build` records how, so a clone is told the whole command:

```yaml
version: 1
harness:
  project: ConveyorSim
  build:
    parent: Conveyor
    models: [tests/models/plant.py]
    processor: compactlogix-5380
    revision: '38.11'
```

- `parent` is the registered project the simulation is built from. It is required.
- `models`, `processor` and `revision` are what `logicly project sim` takes as `--model`, `--processor` and `--revision`. Quote `revision`: YAML reads `38.10` as the number `38.1`.
- `build` goes only beside `project`, not `controllers`.

Where this machine has not built it, a command that needs the project fails with the command to run:

```text
logicly: logicly.yaml's harness.project names ConveyorSim, which is not built here yet. Build it as harness.build says: logicly project sim Conveyor --name ConveyorSim --processor compactlogix-5380 --revision 38.11 --model tests/models/plant.py
```

`logicly project sim ConveyorSim` runs that build. Without `build`, the failure names the parent the name suggests and the `logicly project sim` command for it, and says to record it in `build`.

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
  layouts: [tests/layouts/line.layout.yaml]
  definitions: [tests/parts/turntable.yaml] # optional: the system's own part definitions
```

- A harness names `project` or `controllers`, never both, and `controllers` names two or more.
- `layouts` and `definitions` belong to the harness, not to a controller: every controller's models share them.
- A controller's name is letters, digits, `_` and `-`, unique whatever its case.
- Each link reaches another controller of the harness.
- Specs and models address each tag as `<controller>/<address>`, such as `skid/FromLine.Word`. See [Address a system of controllers](Test-spec-reference#address-a-system-of-controllers).
- `link: { step }` replaces the shortest RPI of the links as the controller time each step covers. A coarser step runs faster, and data crosses a link up to one step late.
- `test validate` checks a system's specs against every controller's project, and `test run` runs each case on every controller at once. See [Test a system of controllers](Run-tests#test-a-system-of-controllers).
- `logicly session` plays the models across every controller's target at once, on one clock. See [Play a system in a session](Plant-models#play-a-system-in-a-session).

The harness once lived in `harness.yaml`, its models on targets and its spec roots in `.logicly/harnesses.json`. Logicly now refuses all three and names `logicly harness init`, which moves them into `logicly.yaml`. See [Upgrade a workspace to a harness](Plant-models#upgrade-a-workspace-to-a-harness).

### Check

The `check` section says what [`logicly check`](Check-a-change) runs under. A flag given to `check` overrides it for that run.

| Key          | Meaning                                                                                                                                                                                                                                                               |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `baseline`   | What `changes` compares against: `base-branch`, the merge-base with the base branch, or `head`. Default: the workspace's baseline, as set in the viewer. A baseline that will not read is measured against the base branch, and the check says why beside the commit. |
| `target`     | The registered target `test` runs the specs on, through a running daemon. Without one, `test` is not run. See [Run specs in CI](Run-specs-in-CI).                                                                                                                     |
| `profile`    | `default` or `strict`. See [Profiles](Check-a-change#profiles).                                                                                                                                                                                                       |
| `severities` | A [kind](Check-a-change#result-kinds) and the severity it takes: `error`, `warning` or `info`, in place of the profile's. A validation error cannot be changed, and a `rules.*` kind is refused: a rule's severity is its standard's `rules.yaml`'s to set.           |
| `shared`     | The registered project the workspace's add-on instructions (`add-on-instructions`) and data types (`data-types`) come from. See [below](#shared-definitions).                                                                                                         |

Suppressions are not here: see [Suppressions](#suppressions). A `suppress` key is refused, naming that file.

#### Shared definitions

`check.shared` names the project that holds the add-on instructions and data types the workspace's other projects carry, such as a library. [`differs-between-projects`](Check-a-change#definitions-that-differ-between-projects) then compares each other project's with that project's alone, and says which is the source. Without it, each project is compared with every other.

- Each key is optional, and both may name the same project.
- In a Micro800 workspace, `add-on-instructions` names where the user-defined function blocks and functions come from.
- A name that is no project of the workspace, or a simulation, stops the check with exit `2`.

A standard's `conventions.md` says in words where a site's definitions come from; `check.shared` names the project that holds them in this workspace.

Which rules run, and at what severity, is the [standard](Standards)'s to say, not this file's. A `check` section that still has `rules:` is refused: delete it, and set the rules in the project's standard.

The file has no `standard` section: each project's standard is named on its entry in [`.logicly/projects.json`](#project-register). A `standard:` left from an earlier release is refused at its line; delete it and run `logicly standard use <name>` to write the projects to the standard.

## Generated and local files

| Workspace path                         | Contents                                                                                                                                       |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `.logicly/index/<project>.json`        | Project index, written by `logicly index`                                                                                                      |
| `.logicly/derived/<name>/`             | Generated simulation project, its export and the redirects it was built with                                                                   |
| `.logicly/derived/projects.json`       | Derived project register                                                                                                                       |
| `.logicly/state/targets.json`          | Targets kept on this machine: the Echo controllers made here                                                                                   |
| `.logicly/context.md`                  | Regenerated pinned context for an agent                                                                                                        |
| `.logicly/state/pins.json`             | Pins and notes                                                                                                                                 |
| `.logicly/state/watch.json`            | Viewer watch list                                                                                                                              |
| `.logicly/state/baseline.json`         | Chosen Git comparison baseline                                                                                                                 |
| `.logicly/state/pairing.json`          | Local engine's controller pairings                                                                                                             |
| `.logicly/state/audit.jsonl`           | Local engine's hardware-write audit                                                                                                            |
| `.logicly/state/runs.jsonl`            | Test case records                                                                                                                              |
| `.logicly/state/runs/<id>/models/`     | Each case's model log and trace, and its world's pose hashes, one line an advance: `<time in µs> <hash> <layout>`                              |
| `.logicly/state/sessions.jsonl`        | Session records with their steps, one for each segment; the last is written again once its end on Echo answers, and readers take the later one |
| `.logicly/state/sessions/<id>/models/` | A session's model log, each segment's trace, and its worlds' pose hashes, as a run's case keeps them                                           |
| `.logicly/state/verifications.jsonl`   | Studio verification records                                                                                                                    |
| `.logicly/state/loads.jsonl`           | Successful downloads                                                                                                                           |
| `.logicly/state/reports.jsonl`         | Check report sections                                                                                                                          |
| `.logicly/state/starts.json`           | The recorded start state                                                                                                                       |

These are local or generated files and should be ignored by Git.
Remote engines keep their own pairing and audit state; use the paths reported by that engine.
Run and simulation reports identify their artifact/log directories.
A `.draft-*.part` file in a specs folder is a recording's draft whose daemon stopped while writing it: delete it. [`logicly session draft`](CLI-session) writes the draft again where its segment was journaled; otherwise record the session again.
Journals rotate at 8 MiB, retaining the previous file with a `.1` suffix.
A trace keeps its first 64 MiB and its latest 192 MiB, and says where it let the middle go.
A workspace keeps 4 GiB of traces: past that the oldest go first, each leaving a `.let-go` file that says when, and a trace of a run or session under way stays.
Project removal preserves history.

## Per-user locations

On Linux and macOS, everything of Logicly's own is in one folder, `~/.logicly`.

| Contents                                                 | Linux and macOS             | Windows                                     |
| -------------------------------------------------------- | --------------------------- | ------------------------------------------- |
| Configuration, token, CA, engine/workspace registrations | `~/.logicly/config`         | `%APPDATA%\logicly`                         |
| Desktop app settings                                     | `~/.logicly/config/desktop` | `%APPDATA%\logicly\desktop`                 |
| Daemon logs                                              | `~/.logicly/logs`           | `%LOCALAPPDATA%\logicly`                    |
| Scripting and downloaded updates                         | `~/.logicly/data`           | `%LOCALAPPDATA%\logicly`                    |
| Your library of standards                                | `~/.logicly/data/standards` | `%LOCALAPPDATA%\logicly\standards`          |
| Discovery record                                         | `~/.logicly/run`            | Temporary directory's `logicly-controllers` |
| CLI installed alone                                      | `~/.logicly/bin`            | `%LOCALAPPDATA%\logicly\bin`                |

The configuration folder's `ladder.json` holds the viewer's [appearance settings](Settings-and-shortcuts#appearance), with `"derived": false` while derived projects are hidden. Nothing Git tracks changes with them.

`LOGICLY_HOME` moves them to one folder you choose, on every platform: its `config`, `logs`, `data` and `run` folders take the places above, and on Linux and macOS the install command puts a CLI installed alone in its `bin`.
Windows service paths belong to its service account.

Releases before 0.22 kept these files in `~/.config/logicly`, `~/.local/share/logicly` and `~/.local/state/logicly`. The first `logicly` command of 0.22 moves what each holds into `~/.logicly` and says so; a file already in `~/.logicly` stays as it is, and its earlier copy is left for you to delete. The desktop app moves its settings the same way. The `XDG_*` variables no longer move Logicly's files.

On macOS and Linux, stop the earlier release's daemon with its `logicly stop` before you install 0.22: while it runs, every command of 0.22 refuses, naming its process, and moves nothing. An upgrade to 0.22 from inside an earlier release installs it but does not start the daemon again: the first `logicly start` refuses once and prints the command that starts it with its earlier options. Run that command.

## Environment variables

| Variable                | Purpose                                                                               |
| ----------------------- | ------------------------------------------------------------------------------------- |
| `LOGICLY_HOME`          | One folder for all of Logicly's own files, in place of `~/.logicly`; an absolute path |
| `LOGICLY_DAEMON`        | Remote HTTPS daemon URL; empty or blank counts as unset                               |
| `LOGICLY_TOKEN`         | Authentication token for CLI requests                                                 |
| `NODE_EXTRA_CA_CERTS`   | Additional trusted CA certificates in a PEM file                                      |
| `LOGICLY_ENGINE`        | Explicit engine executable path                                                       |
| `LOGICLY_REPO`          | Release repository; default `zanotra/logicly-releases`                                |
| `LOGICLY_DOWNLOAD_BASE` | Release mirror containing assets and metadata                                         |
| `LOGICLY_VERSION`       | Version selected by installation scripts                                              |
| `LOGICLY_INSTALL`       | The install command's CLI destination root, in place of `LOGICLY_HOME`                |
| `LOGICLY_APPLICATIONS`  | The install command's folder for the macOS app                                        |
| `LOGICLY_ARCHIVE`       | The install command's local CLI archive                                               |

Most users need none of these. See [Network access](Network-access) and [Install and update](Install-and-update) for complete procedures.
Use [Settings](Settings-and-shortcuts) for viewer appearance, notifications and update preferences.

## Back up a workspace

Commit the editable tree and test/configuration files.
Separately copy history and run artifacts you need to retain beyond rotation.
Keep original exports when they are part of your project records.
Recreate derived projects and indexes from their sources rather than treating them as the authoritative copy.

[Workspaces](Workspaces-and-projects) · [Hardware permission configuration](Hardware-writes)
