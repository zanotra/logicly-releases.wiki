# Run tests

A test spec writes controller tags and checks sampled values over time.
Use it to show that the program starts, stops and holds state as intended.

## 1. Prepare the example

Download [MotorBench.L5X](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/MotorBench.L5X) and [motor-seal-in.yaml](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/tests/specs/motor-seal-in.yaml).
Import the L5X into a workspace and save the spec as `tests/specs/motor-seal-in.yaml`.

```sh
logicly workspace add ./motor-tests
cd motor-tests
logicly explode /path/to/MotorBench.L5X
```

The example contains one seal-in rung using `Motor.Cmd.Start`, `Motor.Cmd.Stop` and `Motor.Sts.Running`.
It targets a Compact GuardLogix 5380. Load it onto a matching supported Echo controller using Studio or [Logicly download](Studio-operations).
Register that target as `echo` and put it in Run mode.
If you need a different processor, review the [simulation-project requirements](Simulation-projects) first.

## 2. Read the spec

```yaml
version: 2
description: Motor seals in after Start and stops on Stop
defaults:
  within: 2s
  poll: 100ms

preconditions:
  - set: { Motor.Cmd.Start: 0, Motor.Cmd.Stop: 1 }
  - expect: { Motor.Sts.Running: 0 }
  - set: { Motor.Cmd.Stop: 0 }

steps:
  - set: { Motor.Cmd.Start: 1 }
  - expect: { Motor.Sts.Running: 1 }
  - set: { Motor.Cmd.Start: 0 }
  - expect: { Motor.Sts.Running: 1 }
    holds: 2s
  - set: { Motor.Cmd.Stop: 1 }
  - expect: { Motor.Sts.Running: 0 }
    within: 1s
```

The preconditions deliberately stop the motor and verify it stopped.
That gives the Start assertion a real transition to test, even if a previous session left the motor running.

| Window   | Use it when              | Passes when                                                |
| -------- | ------------------------ | ---------------------------------------------------------- |
| `within` | A state should arrive    | One sample satisfies all conditions before the deadline    |
| `holds`  | A state should stay true | Every sample satisfies all conditions for the whole window |

`within` can pass immediately if the condition is already true.
`holds` fails immediately if it is not true yet. Use `within`, then `holds`, when both arrival and persistence matter.

## 3. Validate offline

```sh
logicly test validate tests/specs/motor-seal-in.yaml --project MotorBench
```

This checks YAML, supported fields, names, fragment references and controller tag base symbols.
It needs no target. A clean report does not mean the spec passes: a member typo or an invalid runtime value can still fail during execution. `logicly test validate --help` lists what it checks.

The viewer checks a spec the same way whenever you open it from the **Files** panel or the **Tests** view, and again each time it changes on disk.
Beside its path it says **No findings**, or how many it has; a fragment says **Fragment**, since it is checked through the specs that use it.
Each finding is listed above the text with its line, which is marked in the text; click the line to scroll to it.

## 4. Run

```sh
logicly test run tests/specs/motor-seal-in.yaml --project MotorBench --target echo
```

Or open the project's **Tests** view in the project panel, pick the target at its top, and choose **Run** on a directory of specs, a spec or one case.
The view lists each spec's cases with how each last came out against this project, and **Rerun failed** runs the ones that did not pass again.
A case a run did not reach, or left out as attended, keeps the result it had before.
A spec whose file, or a fragment it uses, has findings cannot run until they are fixed.
**Attended** is on by default: the run asks you in its tab. Turn it off and attended cases are recorded `not-run`.
**Stop at the first failure** and a starting Echo snapshot, where available, sit beside it. Specs open there to read; edit them in your editor.
The run opens as a tab of the project, beside the routines you are reading.

The whole project and all selected specs validate before the target is reached.
The run reserves the controller against other writers. Hardware requires an arm.
This seal-in test needs no plant model because the rung itself owns the running bit.

## Run a group of tests

```sh
logicly test run tests/specs --project MotorBench --target echo --fail-fast
```

A directory runs every `.yaml` and `.yml` spec below it, recursively, in alphabetical path order.
Keep shared fragments outside it, for example in `tests/fragments/`.
With `--fail-fast`, execution stops after the first non-passing case, including within an `each` spec. Unreached cases are recorded as `not-run`.

Use `-` instead of a path to read an unsaved spec from standard input.
A saved path is easier to rerun and compare later.

## Draft a spec from a session

Play the case once in a [session](Plant-models#play-the-plant-in-a-session) and `record` it: `record stop` writes a spec of its steps, waits and marked values under your spec root, which the next `logicly test run` runs. See [Record a session into a spec](Plant-models#record-a-session-into-a-spec).

## Tests a person takes part in

Some behaviour needs a person: pressing Start on the HMI, or reading what a screen shows.
Mark the spec `attended: true` and give it `ask` steps; [Ask a person](Test-spec-reference#ask-a-person) has the fields.

```sh
logicly test run tests/specs --project MotorBench --target echo --attended
```

Each ask waits for an answer. In the terminal, type `done`, `yes`, `no`, the value you read, or `failed` followed by why.
The run's page in the viewer shows the same ask with **Done**, **Yes** and **No**, or **Answer**, beside **Failed** and a note.
The first answer, from either place, settles it. An ask with `until` is settled by the controller once its conditions hold.

In the viewer, **Attended: ask me** is on by default so runs ask you in their tab; turn it off to skip attended cases as `not-run`.
CLI and CI runs leave attended specs out unless you pass `--attended`, recording them `not-run` so a directory can hold attended specs and still run unattended.
A run of nothing but attended specs exits `2`.

## Start every run from a start state

A case's models start fresh, but the controller holds whatever the last run, session or person left. A controller left mid-sequence, such as an elevator waiting for an item the fresh plant never had, fails every case at its first wait, and nothing in those failures names the cause.

Declare a [start state](Files-and-configuration#start-state) in the harness, then record it once on the Echo controller:

```sh
logicly harness start record --target echo
```

The reset fragment runs as one case with the models hosted, and the controller is saved as the snapshot the harness names. From then on every run starts from that snapshot, and each case restores it at its end. Record it again after each download.

A run is refused before anything is held, naming the controller and both sides, when:

- no start state is recorded, or it was recorded under another snapshot name or on another target;
- the snapshot is not on the Echo box, or was saved over since it was recorded;
- the target was loaded after the start state was recorded, so the snapshot would put back the program from before;
- the reset fragment has changed since the start state was recorded from it, or cannot be read.

`logicly test run` ends the refusal with what to do: `Run logicly harness start record, or --as-found to start from what it holds`.

`--as-found` starts from whatever the controllers hold, as a harness without `start` does, and `--from <snapshot>` from another saved snapshot. The report says which under **Start**, with the target's last load, whatever the run started from:

```text
Start:    start state: snapshot stacking-ready, recorded at 2026-11-26T10:00:01Z after load 20261126-090000-aa01 (StackingChainSim, loaded at 2026-11-26T09:00:00.000Z)
Start:    as found, last load 20261126-090000-aa01 (StackingChainSim, loaded at 2026-11-26T09:00:00.000Z)
```

A start state proves the program was not loaded again since it was recorded, not that it is the tree you are checking. `logicly check` reads the run's last load for that: a check fails when the target's last load is of another tree, or none is recorded. See [check](CLI-check).

### From the viewer

In the project's **Tests** view, **Start from** offers the start state, which runs start from, and **As found**. Below it, **Record start state** runs the reset and records the start state on the tab's target, as `logicly harness start record` does. A harness without `start` has neither; a target that is not an Echo controller runs as found, and cannot record.

![The Tests view with Start from and Record start state](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tests-start-state.png)

A run the start state refuses says why, with **Record start state** and **Run as found** below:

![A refused run offering Record start state and Run as found](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tests-start-refused.png)

Recording opens its run's page, which says **Recording** while the reset runs. Once it ends, the page says **Start state recorded** with each controller's snapshot and the load it was recorded after, or why nothing was recorded. Then run the specs again from the Tests view.

![A recording's page saying Start state recorded](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/run-start-recorded.png)

A run's header ends with what it started from: `Start state ready`, `Snapshot saved` or `As found`.

A model can say what its fresh state needs the controller to hold, with [`assumes`](Python-model-reference). Once the run has started, and before the first case writes anything, each assumed tag is read. One that does not hold makes every case `setup-failed`, and the run says why once, naming the tag, what it held and the model: under **Cause** in the report `test run` prints, and above the cases on the run's page:

```text
Elev.Phase is 2, and plant assumes 0: the run started from what the controllers held (as found), which is not the state the models start in, so no case ran
```

When at least three cases, and at least half of those that did not pass, first failed at the same fragment step, or at the first check of their steps, the report `test run` prints says a shared or setup cause is likely under **Cause** (`sharedCause` in `--json`). The run's page does not say it. A modelled case that did not pass shows the last 20 lines of its models' log under its steps.

## Test a system of controllers

When the harness names [`controllers`](Files-and-configuration#a-system-of-controllers), each case runs on all of them at once, on one clock.
Every controller must be an Echo controller, and one engine must step them all; otherwise the run is refused before anything is held, naming the controller.

Each controller runs on the registered target of its own name.
Bind another with `--target <controller>=<target>`, and start one from a saved snapshot with `--from <controller>=<snapshot>`:

```sh
logicly test run tests/specs --target line=LineEcho --target skid=SkidEcho
```

- Before holding anything, the run checks that each link module in the project each target last loaded reaches the target its partner runs on. Load the project derived with [`--link`](Simulation-projects#link-two-controllers) when it does not.
- Each pause steps every controller together, one link step at a time: the shortest RPI of the system's links, or the harness's [`link: { step }`](Files-and-configuration#a-system-of-controllers). After each step the run waits the longest RPI plus 5 ms of wall time, so data one controller produces reaches the other before either steps again. A system without links steps each pause whole.
- If a controller's clock ends a step more than 1 ms behind the others, the case is an error naming it.
- Each case restores every controller from its own starting snapshot.
- A [start state](#start-every-run-from-a-start-state) names a snapshot for each controller, and `logicly harness start record` saves each one. A refusal names the controller it is about.
- Echo will not save a paused controller, so the controllers are saved in the harness's order, as a run saves its own snapshots: the first as the reset left it, and each later one while those before it are paused. A later controller's start state therefore holds its links to the earlier ones as lost, until its logic sees them back.
- After a restore, whether from the start state or a run's own snapshot, a link usually runs again in under 1 s of controller time, and sometimes takes 4 to 15 s. A spec that needs a link waits for it in its steps, with a window longer than that, for example until a heartbeat has crossed each way:

  ```yaml
  steps:
    - capture: { lineBeat: skid/FromLine.Heartbeat, skidBeat: line/FromSkid.Heartbeat }
    - expect:
        { skid/FromLine.Heartbeat: { gt: $lineBeat }, line/FromSkid.Heartbeat: { gt: $skidBeat } }
      within: 20s
  ```

  A link-healthy bit is no wait: it can read healthy for as long as its own timeout while the link is still down.

- Where a controller latches an alarm when a link is lost, its start state holds it latched. Use the harness's reset as a precondition to clear it; from the start state it changes little else. A model that `assumes` such a tag names it as the run's cause, and no case runs.
- The report names each controller's project and target under **System**.

## Time and cleanup

Durations use controller time. Echo tests step the clock; other targets use wall time.
The report states which clock and sampling interval were used.
A 100 ms poll can miss a shorter pulse or violation. A pass describes the samples, not every controller scan.
On an Echo controller the run steps, an expect with [`every: millisecond`](Test-spec-reference#sample-every-millisecond) is sampled after every millisecond instead, and the report says so.

By default, each case restores what it set when it ends, including after a failure.
On supported Echo runs, this is a full starting-snapshot restore.
Elsewhere it restores only tags written by the spec, not changes made by logic, a model or the physical plant.
`restore: false` leaves the case's changes in place.
Read any restore or clock-cleanup failure before relying on the final state.

Ctrl+C on `test run` requests cancellation and waits for cleanup.
Closing the viewer does not cancel a run. Use its **Cancel** action or `logicly test cancel <id>`.

**Next:** [Read results](Results-and-history) · [Every spec field](Test-spec-reference) · [Test command options](CLI-test)
