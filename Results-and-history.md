# Results and history

An **incomplete** run has at least one planned case with no recorded result. History and
`test show` name each missing case. Its outcome is unknown even if all the recorded cases
passed. A **not run** case has a recorded result saying the run skipped it. Offline history
can also show incomplete while a run is in progress. Older runs without a saved plan show
only the results on file.

**Tests > History** lists test runs, Studio verifications, and downloads newest first (fold the specs above to expand it). Clicking a run opens it in a project tab showing cases, steps, observed values, models, timing, and cleanup; click **Light up its rungs** during an Echo run to watch active rungs live in the ladder. (Runs without a project name open via `logicly test show`.)

## Understand a result

Passing cases in one folder share a folder heading. Open **Run details** for full paths. When all recorded cases failed and the two rerun choices cover the same cases, the header offers **Re-run**. Use **Re-run failed** under **Run details** to limit the next run to previously failed cases if the specs have changed.

Run tabs and **History** identify runs by spec or shared folder and local start time. Across folders, the first filename is followed by the number of other specs. Matching labels gain an ID suffix. Hover over the tab for the full ID and paths.

**History** groups records by local day. Expand the unreadable line count to see each file, line number and reason. Match a run to **Compare with** by its local start time down to the second. When times coincide, use the run ID. The heading shows the spec filename for one case or the case count for several. Open **Run details** for the selectable ID, start time, full path of a single case and a link to History. For a finished run it also shows the models and last load when available. Choose the step count beside a case to expand its passing steps.

For a failed assertion, compare **Expected** and **Actual** on the same row as the linked tag. Open **Run details** for the step number, command and fragment source. If the harness cannot be read, choose **Retry harness** before re-running.

Expand **N steps passed** to inspect two or more consecutive routine passes. Open **Run details** for each case’s clock, polling intervals and recorded durations. After a failure, expand **N steps skipped** to see consecutive skipped steps. Failures, recorded observations and restore warnings stay visible. For passing runs that predate trace recording, **Run details** explains why there is no trace. Inside **Run details**, **Full report** shows the original text from the daemon.

**Run details** also reveals successful restores under their cases, including recorded values and snapshots. Failed restores, skipped restores and unknown prior values stay visible.

When complete records agree, **Verdicts unchanged** shows the earlier run’s start time. Expand it to choose another baseline with **Compare with** or inspect the earlier record with **Open run**. Differences in recorded motion and gaps in the evidence appear separately. **Comparison incomplete** groups unread records. Expand a record for the diagnostic.

The **Tests** tree shows each spec’s latest results. A folded folder shows a check when every case passed. **Current run** in History marks the open run. Opening a run
from History shows the results recorded for that run. The two can differ.

| Result         | Meaning                                                                                            | CLI exit |
| -------------- | -------------------------------------------------------------------------------------------------- | -------- |
| `pass`         | Every sampled assertion passed                                                                     | `0`      |
| `fail`         | An assertion in `steps` failed                                                                     | `1`      |
| `setup-failed` | Preconditions or `require` failed to establish the starting state, or a system's link was down     | `2`      |
| `error`        | Execution failed (refused write, unreadable tag, model fault, or cancellation)                     | `2`      |
| `not-run`      | Skipped after cancellation, `--fail-fast`, a model fault, or an attended spec in an unattended run | None     |

A run's overall result is its worst case (`error` > `setup-failed` > `fail` > `pass` > `not-run`). A failed step aborts its case (remaining steps are skipped); an `error` is an operational failure, not a logic failure. Validation failures before contacting a target create no run record.

Read a failing report in this order:

1. **Project and target:** confirm the intended project hash and controller identity.
2. **First non-passing step:** check expected vs. actual values (named steps show their `name`; attended asks show who answered and how long it waited).
3. **Timing:** poll interval, controller time, and wall time.
4. **Models:** logs, tick rate, skipped polls, or faults.
5. **Cleanup:** restored snapshot/tags, clock restore, and any run-end errors.

The run heading identifies the recorded targets. For a single recorded case, the tag restore warning shows the prior value and the refusal together. Open **Run details** for the full case path and restore rows. During a run or across multiple cases, each refusal names its case and the prior value stays in that case’s row. The current controller state is unknown. Use **Check live value** or **Check live values** below the refusal to see how to verify the reading. Confirm the address and slot before going online. For a single controller, follow the tag link and check **External access** for write restrictions. For a system, use the recorded controller and target names to find the affected project. A cleanup failure can lack a controller name. For a snapshot, expand **Check controller state** to see how to verify the program, mode and values on each affected target.

## Read and follow from a terminal

```sh
logicly test runs
logicly test show <run-id>
logicly test follow <run-id>
logicly test cancel <run-id>
```

IDs accept unique prefixes. Ctrl+C in `follow` detaches without stopping the run. `cancel` returns once accepted (before cleanup finishes); the active case (or blocked next case) records as `error` (cancelled) and later cases as `not-run`.

In `test run --json` and `test show --json`, check each case's `ended` field to see why later cases did not run. A model host fault gives `host`, a simulation world fault gives `world`, an Echo controller's emulator exiting gives `emulator`, and a cancellation gives `cancelled`. Other cases have `null`, including cases skipped by `--fail-fast`. Older records omit the field.

## Read a case's trace

Every case or session segment running models writes a tick-by-tick trace (tags, lamps/pairs, frames, world poses, and steps):

```sh
logicly test trace <run-id>                                # first non-passing case with a trace
logicly test trace <run-id> <case> --tag Motor.Sts.Running --from 2s --to 5s
logicly test trace <run-id> <case> --tag Motor.Sts.Running --before 3s
logicly test trace <run-id> 3 --json                       # 3rd case by turn
logicly session trace <session-id> [segment]               # latest/active segment if omitted
```

```text
Run 20261208-100000-tr01, tests/specs/b.yaml (turn 2), fail, 0.000 s to 4.400 s, 45 ticks, in lockstep, world 0.21.0 identity 7
   0.000 s  infeed/SortIn.Heartbeat=1038  infeed/Link.Fault=1
   0.100 s  > pass     preconditions[0]  expect after 0ms
   0.200 s  infeed/SortIn.Heartbeat=1038  infeed/Link.Fault=0
```

- `--tag` prints each tick where any named tag changed (`<controller>/<Tag>` in systems; unreadable tags show `(unread: <why>)`). `>` lines show settled steps.
- `--before` shows the end of the preceding case. If the span has no steps, tag values or trace warnings, the text skips the empty section. `--json` still includes `before`.
- To capture tags nothing else reads, add them to `trace.tags` in [`logicly.yaml`](Files-and-configuration#trace-more-tags) or pass `--trace <tag>`.

### Replay a trace

**Recorded playback** shows equipment as it was at the selected time. A stopped session can
show a running belt. The clock in the status bar controls the current emulator.

Click **Replay** on any traced run case (or open a session page from **Recent sessions** in [Plant](Plant-view#sessions)) to scrub and animate the recorded plant and steps in the viewer:

![A session's segment replayed part way through, the box picked and its card saying where it is on the belt](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/replay.png)

**Play trace** and **Pause trace** control the recording. **Hide replay** closes the drawing. Session tabs show the model name and local start time when available. For one recorded segment, choose **Recorded** at the end of the tab strip for the model, target, local start time and session ID. The eye icon beside it hides replay. When replay is closed, the button reads **Session details**. For multiple segments, open **Session details** above the list. For a single recorded segment that ended normally, **Stopped** appears there as the segment outcome.

On a session page, select **Plant** on the rail to show or hide the recorded equipment tree. **Recorded** identifies the segment and start time. Select a device or press Enter to inspect its wiring. The tree follows the focused pane. Focus Plant to see **Layout preview** without a simulation or **Live** during a run or session. **Last known** means the viewer could not refresh the simulation status. The recording is read only.

If a session’s segments fail to load, choose **Retry recording** to read them again. **Retry trace** reads the saved trace for a single segment or case. Neither action starts a simulation or changes the recording.

The timeline reads **Segment time** for a session and **Case time** for a test. Use the playback controls beside or above the slider to play, step through ticks or change speed. **End** marks the duration at the right of the slider. **Speed** changes only playback. Traces with steps also offer **Previous recorded step** and **Next recorded step**. Choose the **Keys** keyboard icon for playback shortcuts, including **Shift** with an arrow to jump between recorded steps. **Showing tick** identifies the sample behind the drawing, equipment tree and inspector. Between samples, the drawing keeps the earlier tick. The line below the slider shows how far beyond that tick you are when you focus, hover over or drag the slider, for example **50 ms after tick**. The slider tooltip and accessible value give the exact playhead time. When a seek waits or fails and the times differ, **Playhead** shows the requested time on the same line. It also stays visible when no tick is available. In a split view, **Live** identifies current readings even when the tree follows replay. The inspector marks stale readings **Last known**. When a session ends, the live drawing clears its last sample. Use replay to inspect recorded readings. The recorded tree identifies the segment and start time. Choose **Recorded** in the tab strip or **Session details** above a segment list for the full session ID. If a seek waits or fails, the readings keep their previous tick. Use **Inspect** below the drawing in a case replay or when the session tree is hidden. Move the slider to follow its readings through the trace. Use **Previous tick** and **Next tick** to pause and move one recorded tick at a time.

Choose **Open Plant beside** to compare a recorded session or test case with the current Plant view. Your replay keeps its position and selected device. The panes stack when space is tight. The command disappears while Plant is already visible. Opening Plant does not start a session. The two clocks advance independently. When comparing a recorded session with Plant, the equipment tree folds by default. Select **Plant** on the activity rail to show the focused pane’s tree. Register warnings and your panel choice take priority.

- **Scrubber & step jumps:** Marks show each step start (red at failure). Use **Previous recorded step** / **Next recorded step**, `Space` (play/pause at 0.25x to 8x), `Left`/`Right` (1 tick), `Shift+Left`/`Shift+Right` (1 step), and `Home`/`End`. Selected objects keep their card open as you scrub.
- Arrow presses during a read take effect in order when the ticks arrive. Press `Space` to play from the tick they reach. Seeking elsewhere cancels those presses. At the end of a finished trace, `Space` restarts playback.
- The timeline stays in view as you scroll to the equipment inspector. Where space permits, the segment title and camera controls stay with it. Replay keys also work there. Press `Shift+Space` to play or pause from the recorded tree or a button. The tree keeps its navigation keys. On a tick or step button, `Space` activates the button. When you reach a boundary, the disabled button keeps focus and `Space` plays the trace.
- While **Writing** is shown, playback holds the last available tick until more arrive. Several ticks can share a millisecond. A seek shows the last one there, and the arrow keys let you inspect each one.
- Skipped steps appear only at the instant they settled. The failure stays visible as playback continues.
- **Key badges:** **Writing** (live-growing trace), **Partial** (trimmed middle or incomplete ticks; hover for details), **Edited** (layout changed since capture; replay shows the original), **No trace** (models ran but no trace exists).

### When a trace holds less

`test show` and `test run` list incomplete or unavailable traces under `Traces`. They omit evicted traces. `session follow` gives the reason for each affected segment, for example `Segment 2 trace (not written: disk full)`.

`test trace` reads incomplete traces and exits `0`. Missing, unreadable or evicted traces exit `2`.

| Notice                               | Cause                                                                 | Action                      |
| ------------------------------------ | --------------------------------------------------------------------- | --------------------------- |
| `Trace stopped at <time>: <why>`     | Writer fell behind or failed; later ticks are absent                  | Re-run the case             |
| `Cut after <time> and before <time>` | Long trace exceeded buffer (keeps first 64 MiB and latest 192 MiB)    | Shorten the case            |
| `Trace still being written`          | Case or segment is still running                                      | Re-read once finished       |
| `Trace never closed`                 | Daemon stopped mid-write; valid up to the last whole tick             | Earlier ticks remain usable |
| `was let go on <date>`               | Workspace trace storage exceeded its 4 GiB cap (oldest evicted first) | Re-run the case             |
| `was not traced` / `is not there`    | Trace failed to start, models never ran, or file was deleted          | Check reason and re-run     |

The 256 MiB limit counts compressed ticks and steps. SQLite metadata and its write-ahead log take extra disk space.
Steps count toward the same limit while a session is paused. If the newest chunk and the steps since it no longer fit together, the trace stops and the session continues. Resume between batches of steps to keep recording ticks.

## Rerun and compare

Click **Re-run** on a run tab (re-reads edited specs from disk with the same target, fail-fast, and attendance; unavailable for start-state recordings or unreadable harnesses), or run from a terminal:

```sh
logicly test run --failed-from <run-id>
logicly test diff <before-id> <after-id>
```

`test diff` compares matching cases (identified by workspace-relative spec path plus `each` values) and exits `1` on any regression, `0` otherwise.

In a run comparison, an unreadable record shows its file name and line number. Expand **Details** for the full path and the reason.

**World pose-hash comparison:** Every advance of a layout's physics world records a 16-digit pose hash. `test diff` (and the viewer's run comparison) reports the first tick where two runs' worlds parted, even when verdicts agree, split into two phases so variable pre-step waits (such as linked controllers reconnecting) do not cause false positives:

- **Pre-step advances:** compared advance by advance while both waited; differing wait lengths with matching poses report under `Worlds that waited differently` (not a parting).
- **Step advances:** compared from the first step onward; differing hashes report under `Worlds parted` with both timestamps and hashes.
- **Incomplete or mismatched evidence:** missing/damaged hashes list under `No pose hashes to compare` (never treated as equal); differing world versions or custom-part definition hashes list under `Worlds` (first 12 hex digits); the viewer and CLI identify malformed records by file, line and reason. Cases with missing or ambiguous results appear as **uncertain**. They do not count as new, gone, unchanged or changed. A torn line can belong to either run, so even an unmatched case with a readable result can be uncertain. `--json` includes `malformed` and `uncertain`.

```text
Worlds parted:
  tests/specs/starts.yaml: 0.100 s into its steps on tests/layouts/belt.layout.yaml, at 0.200 s before and 0.200 s after, 9f2c41d07a3be815 before, 0000000000000000 after

Worlds that waited differently:
  tests/specs/zone-3.yaml: waited 6.000 s and 7.800 s before its steps on tests/layouts/line.layout.yaml
```

### When two runs on an Echo controller part

Echo cases start on a whole millisecond of controller time, so repeated runs normally execute identically. A parting points to a logic change unless one of these applies:

- **Different starting snapshots:** `--as-found` saves a new snapshot each run with different timer phase. Use a recorded [start state](Run-tests#start-every-run-from-a-start-state) or pass the same `--from` snapshot.
- **After `power: cycle` or `download`:** restarts reset controller clock alignment; compare advances before the restart.
- **Non-multiple timing windows:** a `wait`, poll, or window that is not a whole multiple of model ticks (for example, 100 ms) can shift step start by one tick.
- **Scan-boundary timer jitter:** if a timer expires within a few microseconds of a whole-millisecond step boundary (the residual scan time on Echo), a case can occasionally part by one poll; re-recording the start state shifts the phase.

## Read all kinds of history

```sh
logicly history list --since 2d
logicly history list --kind run --verdict fail --verdict error
logicly history show <record-id>
```

Reads local workspace records offline without a daemon; see [CLI history](CLI-history) for filters (session records have no project or verdict). Verification records mark stale in the viewer after tree edits; load records track the last successful download (use **Correlate** to check the live controller).

## Session history

```sh
logicly session list
logicly history list --kind session
logicly history show <session-id>
logicly session follow <session-id>
```

Each [session](Plant-models#play-the-plant-in-a-session) segment (start or Reset to next Reset or end) records steps against case time and its outcome (including startup faults with `ready: false`). Long sessions bound their stored steps (keeping first and latest with a dropped count) and, on the wall clock, keep the **latest 8 controller pauses** (`still` in `history show --json`, with `cause` and timestamps). Model logs and traces live under `.logicly/state/sessions/<id>/`. If a session's last recorded segment ended in a Reset, offline history shows `unfinished` (check `session list` to see whether it is still playing or its daemon died; see [Troubleshooting](Troubleshooting#a-session-ended-when-the-daemon-died)).

## Check reports

```sh
logicly check
logicly history list --kind report
logicly history show <report-id> --json
logicly report merge validate.json test.json > report.json
```

Report IDs are the checked tree hash, following [report.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/report.schema.json). `report merge` combines reports of the same tree earliest-first (including across worktrees of the same commit; skipped layers never overwrite executed layers; mismatched tree hashes exit `1`). See [Check a change](Check-a-change) and [Run specs in CI](Run-specs-in-CI#split-the-check-across-two-jobs).

## Keep evidence

Workspace journals rotate at **8 MiB** and keep one previous file; archive reports and run artifacts elsewhere for long-term retention. Malformed journal lines report their file and line number rather than being silently skipped (`test runs`, `test show`, and `history list` exit `2` if the previous file is unreadable; the viewer displays readable entries with a warning). See [Files and configuration](Files-and-configuration) for local paths.

[Test commands](CLI-test) · [History commands](CLI-history)
