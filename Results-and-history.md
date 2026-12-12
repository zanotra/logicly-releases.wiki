# Results and history

**Tests > History** lists test runs, Studio verifications, and downloads newest first (fold the specs above to expand it). Clicking a run opens it in a project tab showing cases, steps, observed values, models, timing, and cleanup; click **Light up its rungs** during an Echo run to watch active rungs live in the ladder. (Runs without a project name open via `logicly test show`.)

## Understand a result

| Result         | Meaning                                                                                            | CLI exit |
| -------------- | -------------------------------------------------------------------------------------------------- | -------- |
| `pass`         | Every sampled assertion passed                                                                     | `0`      |
| `fail`         | An assertion in `steps` failed                                                                     | `1`      |
| `setup-failed` | Preconditions or `require` failed to establish the starting state                                  | `2`      |
| `error`        | Execution failed (refused write, unreadable tag, model fault, or cancellation)                     | `2`      |
| `not-run`      | Skipped after cancellation, `--fail-fast`, a model fault, or an attended spec in an unattended run | None     |

A run's overall result is its worst case (`error` > `setup-failed` > `fail` > `pass` > `not-run`). A failed step aborts its case (remaining steps are skipped); an `error` is an operational failure, not a logic failure. Validation failures before contacting a target create no run record.

Read a failing report in this order:

1. **Project and target:** confirm the intended project hash and controller identity.
2. **First non-passing step:** check expected vs. actual values (named steps show their `name`; attended asks show who answered and how long it waited).
3. **Timing:** poll interval, controller time, and wall time.
4. **Models:** logs, tick rate, skipped polls, or faults.
5. **Cleanup:** restored snapshot/tags, clock restore, and any run-end errors.

## Read and follow from a terminal

```sh
logicly test runs
logicly test show <run-id>
logicly test follow <run-id>
logicly test cancel <run-id>
```

IDs accept unique prefixes. Ctrl+C in `follow` detaches without stopping the run. `cancel` returns once accepted (before cleanup finishes); the active case (or blocked next case) records as `error` (cancelled) and later cases as `not-run`.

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
- `--before` prepends the tail of the preceding case so you see how controllers entered this one.
- To capture tags nothing else reads, add them to `trace.tags` in [`logicly.yaml`](Files-and-configuration#trace-more-tags) or pass `--trace <tag>`.

### Replay a trace

Click **Replay** on any traced run case (or open a session page from the [session bar's](Plant-view#sessions) history icon) to scrub and animate the recorded plant and steps in the viewer:

![A session's segment replayed part way through, the box picked and its card saying where it is on the belt](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/replay.png)

- **Scrubber & step jumps:** Marks show each step start (red at failure). Use **Previous step** / **Next step**, `Space` (play/pause at 0.25x to 8x), `Left`/`Right` (1 tick), `Shift+Left`/`Shift+Right` (1 step), and `Home`/`End`. Selected objects keep their card open as you scrub.
- **Key badges:** **Writing** (live-growing trace), **Partial** (trimmed middle or incomplete ticks; hover for details), **Edited** (layout changed since capture; replay shows the original), **No trace** (models ran but no trace exists).

### When a trace holds less

`test trace` reads degraded traces and exits `0` (printing the reason on its last line; `test show` and `test run` summarize degraded cases under `Traces`). Missing, unreadable, or evicted traces exit `2`:

| Notice                               | Cause                                                                 | Action                      |
| ------------------------------------ | --------------------------------------------------------------------- | --------------------------- |
| `Trace stopped at <time>: <why>`     | Writer fell behind or failed; later ticks are absent                  | Re-run the case             |
| `Cut after <time> and before <time>` | Long trace exceeded buffer (keeps first 64 MiB and latest 192 MiB)    | Shorten the case            |
| `Trace still being written`          | Case or segment is still running                                      | Re-read once finished       |
| `Trace never closed`                 | Daemon stopped mid-write; valid up to the last whole tick             | Earlier ticks remain usable |
| `was let go on <date>`               | Workspace trace storage exceeded its 4 GiB cap (oldest evicted first) | Re-run the case             |
| `was not traced` / `is not there`    | Trace failed to start, models never ran, or file was deleted          | Check reason and re-run     |

## Rerun and compare

Click **Re-run** on a run tab (re-reads edited specs from disk with the same target, fail-fast, and attendance; unavailable for start-state recordings or unreadable harnesses), or run from a terminal:

```sh
logicly test run --failed-from <run-id>
logicly test diff <before-id> <after-id>
```

`test diff` compares matching cases (identified by workspace-relative spec path plus `each` values) and exits `1` on any regression, `0` otherwise.

**World pose-hash comparison:** Every advance of a layout's physics world records a 16-digit pose hash. `test diff` (and the viewer's run comparison) reports the first tick where two runs' worlds parted, even when verdicts agree, split into two phases so variable pre-step waits (such as linked controllers reconnecting) do not cause false positives:

- **Pre-step advances:** compared advance by advance while both waited; differing wait lengths with matching poses report under `Worlds that waited differently` (not a parting).
- **Step advances:** compared from the first step onward; differing hashes report under `Worlds parted` with both timestamps and hashes.
- **Incomplete or mismatched evidence:** missing/damaged hashes list under `No pose hashes to compare` (never treated as equal); differing world versions or custom-part definition hashes list under `Worlds` (first 12 hex digits); malformed journal lines warn on stderr and omit that case.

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
