# Results and history

The **Tests** view's **History** lists current and completed tests, Studio verifications and downloads, newest first.
Fold the specs under the **Tests** title to give **History** the whole view.
A finished job's notification opens **History** on its record.
Open a test run, a tab of its project, for its cases, steps, observed values, models, timing and cleanup results.
A run whose records name no project, which another producer can write, has no tab: read it with `logicly test show`.
A step's tags open their tag tabs, which list the rungs that use them.
While a run goes on an Echo controller, **Light up its rungs** puts the tab online against its target, so the rungs it drives light up in the ladder.

## Understand a result

| Result         | Meaning                                                                                                                       | Test command exit      |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| `pass`         | Every sampled assertion passed                                                                                                | `0`                    |
| `fail`         | An assertion in `steps` failed                                                                                                | `1`                    |
| `setup-failed` | Preconditions or `require` did not establish a valid starting state                                                           | `2`                    |
| `error`        | The case could not execute, such as a refused write, unreadable tag or model fault                                            | `2`                    |
| `not-run`      | The case was not reached after cancellation, fail-fast or a model fault, or is an attended spec in a run not started attended | No independent verdict |

The run uses its worst result: `error`, then `setup-failed`, then `fail`, then `pass`, then `not-run`.
A failed step aborts that case; dependent steps are shown as skipped.
Fail-fast operates on cases, including later `each` combinations within one spec.
An operational error is not evidence that the ladder's behavior failed.

Check the report in this order:

1. **Project and target:** the intended program, controller identity and project hash.
2. **First non-passing step:** expected condition and actual readings.
3. **Timing:** poll interval, controller time and wall time.
4. **Models:** names, log, tick rate, skipped polls or faults.
5. **Cleanup:** restored tags or snapshot, clock restoration and run-end errors.

A validation refusal before reaching the target creates no run record.
A journal write failure is reported separately from a test that already happened.
In an attended run, each ask's step says who answered, what they answered and how long it waited.
A step the spec names shows its name beside its place, in the report and on the run's tab.

## Read and follow from a terminal

```sh
logicly test runs
logicly test show <run-id>
logicly test follow <run-id>
logicly test cancel <run-id>
```

Use a full ID or unique prefix for saved records.
Ctrl+C in `follow` stops following, not the run.
`cancel` acknowledges the request before cleanup completes; keep following until the run settles.
A cancel records the case in flight as `error`, cancelled, and later cases as `not-run`.
A cancel that lands before the first case, or between two, records the case it kept from starting as `error`, cancelled.

## Read a case's trace

Each case whose models play is traced from its first tick: what the engine read, the tags its lamps and pairs showed, each model's frame and each world's poses, and its steps on the same time axis.
From a terminal, `test trace` reads its tags and its steps:

```sh
logicly test trace <run-id>                          # the run's first case that did not pass: the tags it holds and its steps
logicly test trace <run-id> <case> --tag Motor.Sts.Running --from 2s --to 5s
logicly test trace <run-id> <case> --tag Motor.Sts.Running --before 3s
logicly test trace <run-id> 3 --json                 # the run's third case, by its turn
```

```text
Run 20261208-100000-tr01, tests/specs/b.yaml (turn 2), fail, 0.000 s to 4.400 s, 45 ticks, in lockstep, world 0.21.0 identity 7
   0.000 s  infeed/SortIn.Heartbeat=1038  infeed/Link.Fault=1
   0.100 s  > pass     preconditions[0]  expect after 0ms
   0.200 s  infeed/SortIn.Heartbeat=1038  infeed/Link.Fault=0
```

- The first line names the case and its turn, its verdict, the span and ticks the trace holds, its clock and the world it stepped under.
- With `--tag`, each line is a tick where a named tag changed, with every named tag's value. `>` lines are the steps where they settled, named as `test show` names them.
- In a system, name a tag as `<controller>/<Tag>`, as the trace lists them. A tag the trace did not read is refused, naming those it did.
- In lockstep each tick reads every controller at one case time. On the wall clock a system ticks on its first controller's polls, and each other controller's values are from its last poll.
- A tag the controller would not read shows `(unread: <why>)` in place of its value, and its case runs on.
- `--before` reads the last span of the case before first, so you see how the controllers came into this one.
- With no case named, `test trace` reads the first case that did not pass and has a trace, naming those it passed over; else the case under way, or the one a daemon ended in, which has no record yet.
- A case named twice in a run is named by its turn.
- To trace a tag nothing else reads, name it in the harness's [`trace.tags`](Files-and-configuration#trace-more-tags), or with `--trace <tag>` on `test run` or `session`.
- A session's segments are traced the same way: `logicly session trace <id> [segment]`, its latest segment where none is named, the one playing where one is.

### Replay a trace

In the viewer, a run's page has **Replay** on each case with a trace, and opens it under the case; a session's page, from the history icon at the end of the [session bar](Plant-view#sessions), lists its segments and replays one, the latest with a trace first, and says where its latest recording's draft went, as the session bar does.
A replay draws the plant as the case ran it: the layouts and drawings its trace recorded, moved by its ticks as they were followed live.

![A session's segment replayed part way through, the box picked and its card saying where it is on the belt](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/replay.png)

- The scrubber seeks along the case's time, read to the millisecond. Each step's begin is a mark on it, and a step that failed or faulted is marked in red where it settled.
- The lines under it name the steps at the time the replay has reached, as `test show` names them: the step or steps that settled last, from when each began to when it settled, with its outcome and what was not met, a failure before the steps it skipped; then each step still running, with **Running**.
- While a trace is still being written, a step running at its end is listed once it settles: until then the lines say the step before it.
- **Play** plays at the speed picked, 0.25x to 8x. Through a cut it jumps from the last tick before to the first after. At the end of a trace still being written it waits and goes on as the trace grows; at the end of any other it stops, and Play starts again from the first tick. Played into a part of the trace that could not be read, it pauses there, and Play reads it again.
- **Previous step** and **Next step** go to the step before or after: where it began, or where it failed.
- `Space` plays or pauses, `Left` and `Right` step a tick, `Shift+Left` and `Shift+Right` a step, and `Home` and `End` go to either end, while focus is on the scrubber or a control beside it other than the speed list.
- A part, device or item picked stays picked as you seek and step, so its card reads it across the case's time.

| Said                                                | Means                                                                                                        |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Lockstep**, **Wall clock**                        | The clock the case ran on                                                                                    |
| **Writing**                                         | The trace is still being written; the replay follows it as it grows                                          |
| **Partial**                                         | The trace lacks ticks, said in its hint; a band on the scrubber marks a cut, and `Cut after <time>` its size |
| **Edited**                                          | A layout changed since the case ran: the replay draws it as it ran, and the Plant view now would differ      |
| **Not drawn**                                       | A layout the trace recorded could not be drawn; its hint says why                                            |
| **Frame unread**, **2 frames unread**               | A model's frame or a world's poses in the trace that this viewer cannot read; the hint names each            |
| **Not refreshed**                                   | A trace still being written could not be read again; the replay draws what it read last                      |
| **Reading**                                         | The replay is reading the part of the trace it needs                                                         |
| `No ticks yet`, `No ticks`                          | The trace holds no tick to draw: none yet, as it is still written, or none at all                            |
| `Could not read the trace here: <why>`              | That part of the trace could not be read; a seek or Play reads it again                                      |
| `Wiring unknown`, in a card                         | The trace's wiring of that part's model does not read; the part is drawn without its tags                    |
| **Running**, on a case; **Playing**, on a segment   | It is under way                                                                                              |
| **No trace**                                        | It ran models but has no trace to replay; its hint says why. One that ran no models has no **Replay**        |
| **No record**                                       | No record names it, such as a case its daemon ended in; its hint says why                                    |
| `No case <n> to replay`, `No segment <n> to replay` | The address names a case or segment the run or session does not have                                         |
| `Could not list the traces: <why>`                  | The run's traces could not be listed; its cases are still shown                                              |
| `Could not read the sessions: <why>`                | A session's page could not read the sessions; its segments are still listed                                  |

### When a trace holds less

`test trace` reads such a trace and exits `0`: one that stopped, is still being written or was never closed says so on its last line, and a cut says so where it falls and in the heading's count. `test show` and the end of `test run` list each case whose trace is cut, stopped, never closed, not written or missing under `Traces`, and a session says it of a segment once the segment ends. A trace let go is not listed there. The rest `test trace` refuses, and exits `2`.

| Said                                 | Why                                                                        | Do                                   |
| ------------------------------------ | -------------------------------------------------------------------------- | ------------------------------------ |
| `Trace stopped at <time>: <why>`     | Its writer fell behind or a write failed; the ticks after are not there    | Run the case again                   |
| `Cut after <time> and before <time>` | A long case keeps its first 64 MiB and its latest 192 MiB; the middle went | Shorten the case                     |
| `Trace still being written`          | Its case or segment is under way                                           | Read it again once it ends           |
| `Trace never closed`                 | Its daemon stopped while writing it; it reads to its last whole tick       | Nothing before that tick is lost     |
| `was not traced: <why>`              | The trace could not be made, or the case never started its models          | Act on its reason, then run it again |
| `was let go on <date>`               | A workspace keeps 4 GiB of traces, the oldest let go first                 | Run the case again                   |
| `is not there`                       | The file is missing, and nothing let it go                                 | Run the case again                   |

## Rerun and compare

Use **Re-run** on a run's tab for the same specs, target, fail-fast setting and attendance.
The new run reads files from disk again, so edits are included.
A recording of the start state has no **Re-run**: record again from the **Tests** view.
Where the harness does not read, the tab cannot tell a recording from another run, so **Re-run** is disabled and the tab says why.
Use the failed-case action, or:

```sh
logicly test run --failed-from <run-id>
logicly test diff <before-id> <after-id>
```

Failed-case reruns select the previous non-passing cases and report cases that disappeared or cannot be recovered.
Comparison aligns cases and identifies regressions, improvements and added or removed cases.
`test diff` exits `1` if it finds a regression, otherwise `0`.
The viewer also provides run selection and comparison controls.

A case whose model builds a line steps a world, and each of its world's advances leaves a pose hash, a 16-digit hash of where every item and moving part is.
The comparison names, for each case both runs ran and each world of it, the first time that world parted, with both hashes, even where the verdicts agree.
It compares a world in two parts, split where the case's steps began, since two runs on a controller may wait for the steps for different lengths (a linked pair's connection takes seconds to reopen after a restore, and not the same each time):

- Before the steps, advance by advance for as long as both waited. A different hash there is a parting at that time.
- From the steps, the steps' advances in turn. The first that differs is the parting, given as the time since the steps' first advance and each run's own time.
- Where the worlds agreed before the steps and one waited longer, the comparison says what each run's world did before them: waited until its last advance there, first advanced in the steps, or made no advance. That is not a parting.
- A world only one run's record names is listed as that, under `Worlds only one run stepped`.

```text
Worlds parted:
  tests/specs/starts.yaml: 0.100 s into its steps on tests/layouts/belt.layout.yaml, at 0.200 s before and 0.200 s after, 9f2c41d07a3be815 before, 0000000000000000 after

Worlds that waited differently:
  tests/specs/zone-3.yaml: waited 6.000 s and 7.800 s before its steps on tests/layouts/line.layout.yaml
```

A world's first advance is made as the case's clock starts, before its preconditions, so a case with no preconditions counts one advance before its steps, not a wait.
A case that ended a poll sooner in one run, a safety trip on a controller say, reads `only before reached` or `only after reached`, and every advance both reached is compared.

A case with no hashes on a side is listed under `No pose hashes to compare` with why, never taken for the same: its record names no world, its hashes were not written, or its file is damaged, holding fewer steps than its record counts.
A run whose hashes could not be written says so when it runs and in `logicly test show`, on a `Worlds` line naming the case and the error, and the run page says it under the case.
Where every verdict is the same, the viewer's comparison says how many cases' worlds parted, so equal verdicts never read as two runs alike.
The run page's comparison lists the partings, the waits and the worlds only one run stepped as `test diff` does, `there` the earlier run and `here` this one.
A case whose line in the journal is malformed is named on stderr and left out, so a comparison has it as new or gone.
Two runs under different worlds say how on a `Worlds` line, since a result may have moved with the world and not the program: each world identity that differs, and each workspace definition whose hash differs or that only one run's layouts placed, with its hash on each side cut to twelve digits (`turntable 74138519355b before, 0123456789ab after`).
The viewer's comparison says the same.

### When two runs on an Echo controller part

On an Echo controller a case runs on the whole milliseconds of the controller's clock, starting on the first one after the run takes it, so up to a millisecond of scans runs before the case's zero.
Two runs of a case then take the same steps at the same controller times, with the program's timers ticking at the same place within them.
A parting between them points at the program, except in these cases:

- **The runs started from different snapshots.** A run `--as-found` saves a snapshot of its own, whose timers tick at a place of their own. Record the [start state](Run-tests#start-every-run-from-a-start-state) and run both from it, or both `--from` the same snapshot.
- **The worlds part at or after a `power: cycle` or `download` step.** A restart starts the program's timers again wherever it left the controller's clock, which differs between runs. Compare the advances before the restart.
- **The runs waited different lengths before the steps.** A linked pair's connection reopens at its own pace after a restore, so two runs of a system can wait differently. The comparison lists that as waiting differently, not as a parting, and compares the steps from their start.
- **The worlds part at the steps' first advances, and a `wait`, poll or window is not a whole number of model ticks.** The steps can then begin up to a tick apart in phase between runs. Make each span a whole number of ticks: the 100 ms defaults with windows of whole tenths of a second are.
- **The worlds part a poll apart where a timer finishes, with none of the above.** A step runs past what it asks by the rest of the scan under way: up to 8 µs for the small program measured on the bench, and another program's scan may run longer. A snapshot whose timers tick within that much after the controller's whole millisecond can finish a timer on either side of a step. Runs from it then part this way in some runs and not in others, with nothing in the program different. A start state recorded again may put the timers elsewhere in the millisecond.

A spec's workspace-relative path is its identity in history.
Renaming or moving the file creates a new identity; parameter values distinguish cases of an `each` spec.

## Read all kinds of history

```sh
logicly history list --since 2d
logicly history list --kind run --verdict fail --verdict error
logicly history show <record-id>
```

History reads local workspace records without a running daemon.
Filter by kind, project, target, verdict or time using the [history options](CLI-history).
Session records have no project or verdict, so those filters exclude them.

Verification results name the engine, revisions, import warnings and tree hash.
The viewer marks a verdict stale after the tree changes.
Load records identify the last successful download. **Correlate** checks the current controller independently.

## Session history

Each segment of a [session](Plant-models#play-the-plant-in-a-session), from its start or a Reset to the next Reset or its end, is recorded with every step it took, in order, against case time from the segment's start, and how the segment ended. A segment that ended before it was ready, such as one whose run on Echo could not begin or whose models did not start, is recorded too, with `ready: false` and why it faulted.

```sh
logicly session list
logicly history list --kind session
logicly history show <session-id>
logicly session follow <session-id>
```

`session list` shows each session playing and those recorded. History reads them without a daemon.
A record is bounded: a session that takes very many steps keeps its first and latest, and says how many it left out.
On the wall clock a record also keeps the latest eight whiles a controller stood the models still, `still` in `history show --json`, each with when it began, its `cause` (`notAnswering` or `notRunning`), why or the mode it was in, and the case time it ended.
Model logs and each segment's trace go under `.logicly/state/sessions/<id>/`; `logicly session trace <id> [segment]` reads a trace as `test trace` reads a case's.
A session whose daemon died has no record of the segment it was in; see [Troubleshooting](Troubleshooting#a-session-ended-when-the-daemon-died).
History reads the journal alone, so it lists a session whose last recorded segment ended in a Reset as `unfinished`: it is playing its next segment, or its daemon died, and `session list` says which.
A record whose start or speed will not read, such as one a later release wrote, is shown saying so, never guessed.
Records left by a release before sessions, `.logicly/state/sims.jsonl`, are not read.
They show model execution, not a test verdict.

## Check reports

A check report is the sections the checking layers wrote for one tree: each section has its own verdict, results, suppressions and coverage. [`logicly check`](Check-a-change) writes one.

```sh
logicly check
logicly history list --kind report
logicly history show <report-id> --json
logicly report merge validate.json test.json > report.json
```

The report's ID is its tree hash. The list shows its overall verdict, `pass`, `warn` or `fail`, under the workspace's profile. A later section for a layer replaces the earlier one, which is listed under it with the baseline and configuration it was computed from.
`report merge` merges report files of one tree, earliest first, and exits `1` naming both hashes when a file is of another tree. Reports of two checkouts of one commit merge, and a section that did not run never replaces one that ran.
Reports follow [report.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/report.schema.json).

## Keep evidence

Workspace journals rotate at 8 MiB and retain one previous file.
Copy reports and needed run artifacts elsewhere when you need longer retention.
Malformed journal lines are reported with their file and line number rather than silently skipped.
If the previous file cannot be read, `test runs`, `test show` and `history list` stop with exit `2` and name it.
The viewer's **History** and run tabs show what they could read, with a warning naming the file above it.
See [Files and configuration](Files-and-configuration) for the local paths.

[Test commands](CLI-test) · [History commands](CLI-history)
