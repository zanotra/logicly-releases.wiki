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

## Tests a person takes part in

Some behaviour needs a person: pressing Start on the HMI, or reading what a screen shows.
Mark the spec `attended: true` and give it `ask` steps; [Ask a person](Test-spec-reference#ask-a-person) has the fields.

```sh
logicly test run tests/specs --project MotorBench --target echo --attended
```

Each ask waits for an answer. In the terminal, type `done`, `yes`, `no`, the value you read, or `failed` followed by why.
The run's page in the viewer shows the same ask with **Done**, **Yes** and **No**, or **Answer**, beside **Failed** and a note.
The first answer, from either place, settles it. An ask with `until` is settled by the controller once its conditions hold.

A run started from the viewer is always attended.
Any other run leaves attended specs out, records them `not-run` and runs the rest, so a directory can hold attended specs and still run unattended, in CI for example.
A run of nothing but attended specs exits `2`.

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
- The report names each controller's project and target under **System**.

## Time and cleanup

Durations use controller time. Echo tests step the clock; other targets use wall time.
The report states which clock and sampling interval were used.
A 100 ms poll can miss a shorter pulse or violation. A pass describes the samples, not every controller scan.

By default, each case restores what it set when it ends, including after a failure.
On supported Echo runs, this is a full starting-snapshot restore.
Elsewhere it restores only tags written by the spec, not changes made by logic, a model or the physical plant.
`restore: false` leaves the case's changes in place.
Read any restore or clock-cleanup failure before relying on the final state.

Ctrl+C on `test run` requests cancellation and waits for cleanup.
Closing the viewer does not cancel a run. Use its **Cancel** action or `logicly test cancel <id>`.

**Next:** [Read results](Results-and-history) · [Every spec field](Test-spec-reference) · [Test command options](CLI-test)
