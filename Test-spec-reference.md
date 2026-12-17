# Test spec reference

Use YAML specs for repeatable tag writes and assertions.
Start with [Run tests](Run-tests), then use this page to look up every supported field.
Download the [spec schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/test-spec-v2.schema.json) and [fragment schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/test-spec-fragment-v2.schema.json) for editor completion.

## Document fields

| Field           | Required | Meaning                                                                                 |
| --------------- | -------- | --------------------------------------------------------------------------------------- |
| `version`       | Yes      | `1` or `2`. Use `2` for names, fragments, `require`, `capture`, `restore`, `do` or asks |
| `description`   | No       | Plain-language purpose, shown in reports                                                |
| `defaults`      | No       | Default assertion window and polling interval                                           |
| `each`          | No, v2   | Named value lists. Runs one case per combination                                        |
| `require`       | No, v2   | List of conditions checked once before any case writes                                  |
| `restore`       | No, v2   | Defaults to `true`. `false` leaves changes in place                                     |
| `attended`      | No, v2   | `true` for a spec a person takes part in. Only an attended run runs it                  |
| `drives`        | No, v2   | Tags the person drives. Models leave them alone while the spec runs                     |
| `preconditions` | No       | Steps that establish the starting state                                                 |
| `steps`         | Yes      | One or more test steps                                                                  |

Unknown fields are refused. The spec never names its target or models; select the target when running it.
Version 1 uses the same basic steps and always restores.

## Defaults and durations

```yaml
defaults:
  within: 5s
  poll: 100ms
```

These are also the fallback values when `defaults` is absent.
Durations are whole counts of milliseconds or seconds: `0ms`, `500ms`, `2s`, `1500ms`.
`poll` must be above zero. Fractions, minutes and scan counts are not duration forms.
Time is controller time, stepped on supported Echo runs and wall time elsewhere.

## Steps

Every entry has exactly one action:

| Action         | Example                                   | Meaning                                                                                                                                                                          |
| -------------- | ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `set`          | `set: { Motor.Cmd.Start: 1 }`             | Write values sequentially in map order                                                                                                                                           |
| `expect`       | `expect: { Motor.Sts.Running: 1 }`        | Check all conditions in one sampling window                                                                                                                                      |
| `wait`         | `wait: 500ms`                             | Delay                                                                                                                                                                            |
| `capture`, v2  | `capture: { before: Count }`              | Read values once for later use as `$before`                                                                                                                                      |
| `do`, v2       | `do: jam`                                 | Run an action of the harness's models; optional `with` gives its arguments. See [Run an action](#run-an-action)                                                                  |
| `plant`, v2    | `plant: { spawn: BOX, on: CV101 }`        | Direct simulator-side manipulation on a layout-backed line (`spawn`, `remove`, `clear`, `force`, `release`). See [Manipulate the plant directly](#manipulate-the-plant-directly) |
| `use`, v2      | `use: tests/fragments/motor-stopped.yaml` | Insert a fragment's steps; optional `with` supplies its parameters                                                                                                               |
| `ask`, v2      | `ask: Press Start on the HMI`             | Wait for a person, in an attended spec. See [Ask a person](#ask-a-person)                                                                                                        |
| `mode`, v2     | `mode: program`                           | Turn the key to Run or Program. Echo only, see [Restart an Echo controller](#restart-an-echo-controller)                                                                         |
| `power`, v2    | `power: cycle`                            | Turn the controller off and on. Echo only                                                                                                                                        |
| `download`, v2 | `download: Line`                          | Load a registered project. Echo only                                                                                                                                             |

`preconditions` accepts the same step grammar as `steps`.
A violated assertion in preconditions is `setup-failed`; one in steps is `fail`.

### Name a step

In a version 2 spec or a fragment, `name` beside the action says what the step is for:

```yaml
steps:
  - name: Seal-in holds after Start drops
    expect: { Motor.Sts.Running: 1 }
    holds: 2s
```

The report shows the name beside the step's place, `steps[3]`, and the run record and `--json` carry it.
A name is one line of plain text, kept as written: `$n` in a name stays `$n`.
A step taken from a fragment shows the `use` step's name beside its place and the fragment step's own name after `from`.
Unreadable or unwritable tags cause `error`.

A `set` has no automatic read-back. Running logic can overwrite the value legitimately.
Use a following assertion for the state that matters.

## Assertion windows

```yaml
- expect: { Motor.Sts.Running: 1 }
  within: 2s
- expect: { Motor.Sts.Running: 1 }
  holds: 2s
```

Put `within` or `holds` beside `expect`, never both.
With neither, `defaults.within` applies.
`within` succeeds on the first sample where all conditions match.
`holds` requires them to match at every sample for the full duration.
A shorter-than-poll event can be missed.
`within: 0ms` checks once, on the tick the step is reached: a [recorded session's draft](Plant-models#record-a-session-into-a-spec) writes each mark so, since its run reads the tick the mark was taken on.

### Sample every millisecond

On an Echo controller the run steps, `every: millisecond` beside an expect samples it after every
millisecond of controller time instead of every poll:

```yaml
- set: { Start: 1 }
- expect: { StartPulse: 1 }
  within: 20ms
  every: millisecond
```

That sees each scan of a periodic task of 1 ms or slower, so a one-scan pulse of such a task needs
no latch. A continuous task scans many times a millisecond: its one-scan pulse can still fall
between samples, so latch it. Leave `every` off the expects that don't need it: a spec that uses it
runs only on Echo. Each millisecond sampled is an Echo step and a read, about a tenth of a second of
wall time, so keep the window short: 50 ms took about 6 s.

## Conditions

A bare value is exact equality. The long form takes one comparator:

| Comparator  | Meaning                                   | Values                                        |
| ----------- | ----------------------------------------- | --------------------------------------------- |
| `eq`        | Equal                                     | BOOL, number or STRING                        |
| `ne`        | Not equal                                 | BOOL, number or STRING                        |
| `gt`        | Greater than                              | Number                                        |
| `gte`       | Greater than or equal                     | Number                                        |
| `lt`        | Less than                                 | Number                                        |
| `lte`       | Less than or equal                        | Number                                        |
| `tolerance` | Allowed difference on either side of `eq` | Nonnegative number, beside REAL equality only |

```yaml
- expect:
    Tank.Level: { gte: 80.0 }
- expect:
    Tank.Level: { eq: 85.0, tolerance: 2.5 }
- expect:
    Recipe.Name: { ne: Flushing }
```

These examples require matching tags in your project.
For REAL arithmetic, use tolerance rather than exact equality.
To assert a band continuously, use separate lower and upper limit conditions on suitable tags or split the checks into explicit steps.
Do not repeat a YAML map key: YAML cannot express two conditions under the same repeated tag key.

### Compare two current tags

```yaml
- expect:
    Measured: { eq: { tag: Predicted }, tolerance: 0.5 }
  holds: 2s
```

Every comparator accepts `{ tag: Address }` as its right-hand operand.
Both addresses are read in the same polling sample each time, although that is not an atomic PLC scan.
Known numeric types compare with numeric types, BOOL with BOOL, and STRING with STRING.
Ordering still requires numbers. `eq: Predicted` compares literal text, not a tag.

## Values and addresses

| Type    | YAML value                |
| ------- | ------------------------- |
| BOOL    | `0`, `1`, `true`, `false` |
| Integer | `12`, `-3`                |
| REAL    | `85.0`                    |
| STRING  | `"Small batch"`           |

For a LINT, ULINT or LWORD at or beyond ±2^53, quote the decimal digits in a `set` or equality check,
for example `Count: "9007199254740993"`. A bare number can round in YAML.
Run and session records and trace JSON report that reading as `{"integer":"9007199254740993"}`.
A STRING of digits stays a string.

### NaN and infinity

A failed analog input reads NaN, and a runaway calculation reaches infinity.
From version 2, a REAL or LREAL takes YAML's own words for them, written bare: `.nan`, `.inf` and `-.inf`.

```yaml
version: 2
steps:
  - set: { Tank.Level: .nan }
  - expect: { Tank.Alarm.Failed: 1 }
  - expect: { Tank.Level: { ne: .nan } }
    holds: 1s
```

- `eq: .nan` holds where the tag is NaN, and `ne: .nan` where it is not.
- `.inf` and `-.inf` compare as numbers do, so `{ lt: .inf }` holds for every number.
- Nothing orders against `.nan`, and `tolerance` widens neither NaN nor an infinity.
- Only a REAL or LREAL holds one. Validation refuses one for any other type the project states, and the run refuses it for the rest.
- Text is never NaN: `'NaN'` is a string, which a REAL refuses. `1e400` is refused too, rather than read as `.inf`.
- Reports say `.nan`, `.inf` and `-.inf`. A record and `--json` write `{ "nonFinite": "nan" }`, `"inf"` or `"-inf"`.

Specs address controller-scope atomic tags, members, integer bits and constant array elements:

```yaml
- set:
    Motor.Cmd.Start: 1
    'Data[3]': 12
    Status.3: 0
```

Quote subscripted addresses in flow maps, such as `{ 'Data[3]': 12 }`.
Multi-dimensional elements use `Grid[1,2]`.
Whole structures, whole arrays, dynamic indexes, program-scope tags and module addresses such as `Local:1:I.Data.3` are not supported.
Drive the program's buffered inputs rather than physical module I/O.

### Address a system of controllers

When the [harness](Files-and-configuration#harness) names `controllers`, every address starts with its controller's name and `/`:

```yaml
steps:
  - set: { line/ToSkid.Word: 7 }
  - expect: { skid/FromLine.Word: 7, line/LinkFault: 0 }
    within: 1s
```

Validation resolves each address in its controller's project, so one case can read and write tags of every controller.
An unqualified address, or one naming a controller the harness does not have, is a finding.
With one controller, addresses stay unqualified and a qualified one is a finding.
`test run` runs each case on every controller at once. See [Test a system of controllers](Run-tests#test-a-system-of-controllers).

## Parameterized cases: each

```yaml
version: 2
each:
  n: [0, 1, 2]
steps:
  - set: { 'Motors[$n].Cmd.Start': 1 }
  - expect: { 'Motors[$n].Sts.Running': 1 }
```

This requires a `Motors` controller array in your project.
Each combination of values makes one case. The first name varies slowest.
Whole-value substitution preserves its number, BOOL or text type; substitution within text uses its text form.
Quote zero-padded values, such as `"05"`, to preserve the zero.
Duplicate values and combinations that produce ambiguous case names are refused.

### A table of cases: rows

When only some combinations mean anything, list the cases as rows instead: each row is one case, a cause and the effect it should have.

```yaml
version: 2
each:
  - { level: 10.0, low: 1, high: 0 }
  - { level: 50.0, low: 0, high: 0 }
  - { level: 95.0, low: 0, high: 1 }
  - { level: .nan, low: 0, high: 0 }
steps:
  - set: { Tank.Level: $level }
  - expect: { Tank.Alarm.Low: $low, Tank.Alarm.High: $high }
```

The spec runs once per row, in order, each case named by its row: `tank-alarms.yaml[level=10,low=1,high=0]`.
Every row names the same values, in any order; a row that names others is refused, naming the row.
Two identical rows are refused, since they would be two cases of one name.
A row holds values only: no arithmetic, conditions or references to another row. `$a` in a row is the text `$a`.

Names start with a letter or `_`, then contain letters, digits or `_`.
Each name is defined once. Write `$$` for a literal `$`.
There is no arithmetic: `"$n + 1"` is not evaluated.

## Require a starting condition

```yaml
require:
  - TestEnabled: 1
  - Motor.Sts.Running: 0
```

`require` is a list of condition maps, with the same comparators as `expect` but no time window.
All cases' requirements are read once before any case writes.
If any requirement fails, every case of that spec is `setup-failed` and nothing is written.
Use preconditions when the test should establish the state instead of requiring it already exists.

## Capture a value

```yaml
steps:
  - capture: { before: Count }
  - wait: 1s
  - expect: { Count: { gt: $before } }
```

A captured name holds the earlier value; it does not track later changes.
It can be used only after capture, as a whole value in `set` or a condition.
It cannot appear in an address or embedded text such as `"Batch $before"`.
Captures made in preconditions remain available in steps.

## Ask a person

An attended spec asks a person to act or to judge, and the run waits for them:

```yaml
version: 2
attended: true
drives: [Motor.Cmd.Start]
steps:
  - ask: Press Start on the HMI
    until: { Motor.Sts.Running: 1 }
  - ask: Does the HMI show the motor running?
    answer: yes-no
    within: 60s
  - ask: How fast does the HMI say the motor runs?
    answer: { value: { gte: 1400 } }
```

An ask settles one way. `until` passes once its conditions hold on the controller, read at every
poll like an `expect`. `answer` waits for the person instead: `done` (the default), `yes-no`, or
`{ value: condition }`, which compares what they type as a condition compares a tag. They can
always answer Failed, with a note, and the step fails. `within` bounds the wait, half an hour by
default; an ask nobody settles in time ends the case `error`.

Run attended specs with `logicly test run --attended`, or from the viewer, which always runs
attended. The console reads answers from stdin (`done`, `yes`, `no`, a value, or `failed` and
why) and the run's page shows buttons; the first answer from either settles the ask. Any other
run leaves attended specs out, recorded `not-run` with the reason, and runs the rest.

An attended case's controller time keeps pace with the wall, so a SCADA sees a running
controller. While it runs, models drop their writes to each tag in `drives` and keep simulating
everything else. On hardware only the case's own writes are restored, so the run says the
person's may remain and exits 2.

## Run an action

A `do` step runs an action a model of the harness declares: a jam, an item taken off by hand, the
air lost. [Plant models](Plant-models#actions) says how a model declares one.

```yaml
each:
  station: [4, 6]
preconditions:
  - use: tests/fragments/plant-ready.yaml
  - do: jam
    with: { station: $station }
steps:
  - do: keep_feeding
    with: { on: true }
  - expect: { Stn04.AlmNoHold: 1 }
    within: 300s
```

- `with` gives every parameter the action takes, each of its type and inside its range or choices,
  and no other. An action with no parameter takes no `with`.
- An argument is a literal or an `each` value. A capture is refused: an action's arguments are
  settled before the case runs.
- The action runs between two controller scans and takes no controller time. What it writes lands
  before the next step, on each controller of a system as a model's tick writes it.
- A `set` of a word and an action that writes one bit of it land in the order the steps run: the
  later write wins for that bit, and the other bits keep what the earlier one wrote.
- If the model raises [`ActionRefused`](Python-model-reference#actions), the case ends with
  `error` and its reason. Later cases still run unless `--fail-fast` is set. An unexpected
  exception faults the model and stops the run.
- Models run only on Echo, so a spec with a `do` step runs only there.

The report shows the step as `do jam (station=4)`.

## Manipulate the plant directly

A `plant` step acts directly on a layout-backed `logicly.plant.Line` without requiring custom model `@action` methods. Overrides stay simulator-side (they feed the physics world and model-owned input signals without writing PLC outputs) and clear on segment Reset or Stop.

```yaml
steps:
  - plant: { spawn: BOX, on: CV101, at_mm: 500, across_mm: 0 }
  - wait: 2s
  - plant: { force: CV101.jam, value: true }
  - expect: { Line.Sts.Jammed: 1 }
    within: 2s
  - plant: { release: CV101.jam }
  - plant: { force: PE1.dead, value: true }
  - plant: { release: PE1.dead }
  - plant: { remove: 1 }
  - plant: { clear: true }
```

- `spawn` places an item of the named layout kind on carrying part `on` (optional `at_mm` and `across_mm` in mm; on an elevator, loads its carrier). Refused if there is no room.
- `remove` removes a live item by its numeric id.
- `clear` removes all items (`clear: true`) or every item resting on one part (`clear: CV101`).
- `force` holds `<part-or-device>.<signal>` at a boolean `value` (`true` or `false`, for signals such as `jam`, `stuck`, `dead`, `fault`, `press`, `trip`, `off`, `not_ready`, `no_feedback`, `allow`) or a finite numeric `value` for analog process signals (such as `V_WATER.command_pct: 50` or `LT_MIX.value: 80`).
- `release` returns `<part-or-device>.<signal>` (or all overrides on `<part-or-device>` when `.signal` is omitted) to normal model and wired control.
- Any `plant` command accepts an optional `layout: <path>` field to target one layout explicitly when a harness hosts multiple layouts (required for `remove` or repeated part/device names across layouts).

## Restore

`restore: true` is the default, including on a failed or cancelled case.
Supported Echo runs restore their starting snapshot, including program state changed by logic.
Other targets restore only the tags the spec set. Model writes and physical effects are not undone.
If a controller write times out, the case records `outcome_unknown` and still tries to restore
the tag. The controller may apply the write later. Read the affected tags before acting.
`restore: false` skips case restoration; clock and run shutdown cleanup still apply.
Read the restore and cleanup outcomes in the result.

## Restart an Echo controller

In a version 2 spec, three steps restart an Echo controller the run steps, to test what logic does
on a mode change, a power loss or a fresh download:

```yaml
steps:
  - power: cycle
    name: Power returns
  - expect: { Recipe.Loaded: 1 }
  - mode: program
  - download: Line
  - mode: run
  - expect: { Recipe.Loaded: 0 }
```

| Step             | What it does                                                                                                                                                                                                                        |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `mode: run`      | Turns the key switch to Run, waits until the controller is in Run, and turns it back to Remote. The controller stays in Run with its key in Remote, so a later `mode` or `download` is not refused by the key. Its first scan runs. |
| `mode: program`  | The same, to Program.                                                                                                                                                                                                               |
| `power: cycle`   | Turns the controller off and on. It keeps its program, starts in the mode it was in, and runs its first scan again. Its tag values are as Echo brings them back: see [A plant across a restart](#a-plant-across-a-restart).         |
| `download: Line` | Loads the workspace's registered project `Line`, as `logicly download` would. The controller must be in Program.                                                                                                                    |

Each step has a pass or fail, is in the report and the run record with the mode the controller
answered in, and, for a download, the revision it loaded. The case's snapshot restore puts the mode,
the program and every value back afterwards, so such a spec cannot say `restore: false`.

If Echo cannot apply the snapshot, the load journal records the download the
controller kept. If Echo restores the snapshot but cannot return to co-simulation,
the run stops and the original program is back. The journal keeps its prior load.
If Echo is still restoring, the run stops before the next case and reports the
program as unconfirmed. The temporary download stays out of the load journal.
Check the controller before relying on a previous load record.

### A plant across a restart

- **Case clock vs. controller clock:** `power: cycle` and `download` add no case time (the plant stands still while Echo restarts; `mode` steps tick models normally during key-turn pauses). After a restart, the controller's internal clock runs on PC wall time rather than the case clock.
- **What survives a `power: cycle`:** Echo runs unstepped on static inputs while restarting, and does **not** guarantee program tag retention. A tag can return to the value in the case's snapshot or, after repeated cycles, the value at the previous startup. Either may differ from the project default. Restart time cannot tell you which values survived. After a power cycle, assert only model-owned tags or values the program recomputes from them.
- **Model-owned rewrites:** After `mode`, `power`, or `download`, each model automatically rewrites its owned tags (and runs any `restarted` hook) before the step completes; non-owned tags, program state, and earlier spec `set`s are not restored (use a model `@action` to persist state across restarts). Attended `drives` tags are left to the operator. Any failed restart read or rewrite ends the case as `error`. See [Restarts](Python-model-reference#restarts).
- **Download checks:** The run verifies the download project before starting (validating it and refusing unregistered projects); `logicly test validate` flags a `download` missing a preceding `mode: program`.

## Echo only

`every: millisecond`, `mode`, `power`, and `download` require a single Echo controller stepped by the run and cannot be combined with `restore: false`. Against hardware, unstepped emulators, or a [system of controllers](#address-a-system-of-controllers), validation or startup refuses the run before holding anything.

## Shared fragments

Save shared setup sequences outside the spec roots, usually under `tests/fragments/`:

```yaml
version: 2
description: Stop one motor and release its stop command
params: [motor]
steps:
  - set: { '$motor.Cmd.Start': 0, '$motor.Cmd.Stop': 1 }
  - expect: { '$motor.Sts.Running': 0 }
    within: 2s
  - set: { '$motor.Cmd.Stop': 0 }
```

Use it in a spec:

```yaml
preconditions:
  - use: tests/fragments/motor-stopped.yaml
    with: { motor: Motor }
```

| Fragment field | Required | Meaning                                                            |
| -------------- | -------- | ------------------------------------------------------------------ |
| `version`      | Yes      | `2`                                                                |
| `description`  | No       | Sequence purpose                                                   |
| `params`       | No       | Names supplied by each `use`                                       |
| `steps`        | Yes      | One or more `set`, `expect`, `wait`, `do`, `plant`, or `use` steps |

- Fragments have no `each`, `capture`, `require`, `restore`, `defaults`, preconditions, or independent verdict, and must live outside spec roots.
- Nested `use` is allowed (non-recursive, up to 1,000 expanded steps per fragment including its nested uses). `use` paths are workspace-relative without leading `/`, `.`, or `..`. `with` must supply all declared parameters and no extras (accepting `each` values; captures work as values, not addresses).
- Expanded steps inherit phase, restore policy, and default windows from the calling spec and report both fragment source and step index.

## What validation proves

`logicly test validate` checks offline before reaching any target:

- Schema shape, version, names, fragments, comparator types, and referenced controller base symbols in each project.
- Harness [layouts](Plant-layouts), model wiring, and `@action` calls (when scripting is prepared; otherwise noted as unchecked in coverage), refusing any `set` in a spec, fragment, or start reset that writes a model-owned word.
- Static validation does not prove deep member paths, array bounds, or runtime timing; only running on the target verifies live controller responses.

[Download complete specs](Examples) · [Run tests](Run-tests) · [Test commands](CLI-test)
