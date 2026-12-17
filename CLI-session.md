# session

Play the plant a step at a time: the harness's models against a target, with your sets, waits, actions and fragments recorded in order.

## Example

```sh
logicly session --target echo
logicly session --target echo --as-found --speed 4x < scenario.txt
logicly session start --target echo
logicly session send <session-id> jam station=4
logicly session send <session-id> record tests/specs/jam.yaml
logicly session draft <session-id> 1 --to tests/specs/jam.yaml
logicly session list
logicly session follow <session-id>
logicly session stop <session-id>
logicly session trace <session-id> 2 --tag Motor.Sts.Running
```

## What to know

Jump to: [Clocks and startup](#clocks-and-startup) · [Prompt and scripts](#prompt-and-scripts) · [Holds and stopping](#holds-and-stopping) · [Recording and drafting](#recording-and-drafting) · [Exit codes](#exit-codes) · [JSON output](#json-output) · [Command reference](#session-1)

### Clocks and startup

A session holds its target(s) and plays the harness's models interactively; its first line prints which clock it uses. Hardware targets are refused before anything is held. For multi-controller bindings (`--target <controller>=<target>`), see [Play a system in a session](Plant-models#play-a-system-in-a-session).

| Target / mode                                                                        | Clock                                                                                                      | Starting state                                                                        | Supported controls                                                                                                 |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Echo (default in CLI)                                                                | Lockstep                                                                                                   | Harness [start state](Run-tests#start-every-run-from-a-start-state) (or `--as-found`) | `speed`, `pause`, `resume`, `reset`; `record` and `record stop` (from start state only; refused with `--as-found`) |
| Echo with `--wall-clock` (default **Free-run** in [Plant view](Plant-view#sessions)) | Wall clock (`--tick-ms` 20 to 1000 ms; default: fastest declared model interval down to 20 ms, else 50 ms) | Start state (or `--as-found`)                                                         | `reset` (from start state only; refused with `--as-found`); refuses `speed`, `pause`, `resume`, `record`           |
| Other emulators                                                                      | Wall clock (1x)                                                                                            | As found (`--as-found` required if harness declares a start state)                    | Refuses `speed`, `pause`, `resume`, `reset`, `record`                                                              |

- **Lockstep pacing:** If the controller and plant cannot keep the requested speed, the session runs as fast as possible and prints `Reached <x> of <asked>`, then `Back at <asked>` when caught up. A stalling step (such as `expect` polling) is forgiven rather than caught up in a burst.
- **Wall-clock tag reads** can take about 15 s to time out if a controller stops answering. Models wait for the first controller's poll. If another controller stalls, models can keep ticking with its last readings until the failed poll returns. A short outage can pass without a warning.
- **Wall-clock pauses and recovery:** If a controller stops answering or leaves Run mode (Program/faulted), models stand still and `session list` shows `running; <controller> not answering` or `not running its logic`. The segment record keeps the **latest 8 pauses** (plus a dropped count). After contact loss, the daemon retries at 1 s, then every 5 s for one minute, then every 30 s (if models read no tags, loss is detected after 3 unanswered probes, ~17 s). When contact or Run mode returns, each model gets a [restart turn](Python-model-reference#restarts) that rewrites its owned tags. Controller mode is checked every 10 polls.
- **Wall-clock startup fault:** Models wait for every controller to finish a poll covering the requested model tags, then tick on the first controller's polls. If polling or a controller's state prevents the first tick for 10 s, the session faults before becoming ready.

### Prompt and scripts

Once ready, the prompt accepts one step per line:

- **Plant & tag steps:** model actions (`do <action>` if the name collides with a built-in step such as `reset`), direct controls (`plant spawn <kind> on=<part> [at_mm=N] [across_mm=N]`, `plant remove <item>`, `plant clear [<part>]`, `plant force <target>.<signal>=<value>`, `plant release <target>[.<signal>]`), `use <fragment>`, `set`, `expect`, `wait`, `watch`, `mark`.
- **Session controls:** `reset` (ends the segment and restarts cleanly: in lockstep from the session's starting snapshot, or on Echo wall-clock from the harness start state; refused with `--as-found` on wall clock), `speed`, `pause`, `resume` (lockstep only), `record [path]`, `record stop` (lockstep from start state only; refused with `--as-found`), and `quit`.
- **Terminal vs. piped scripts:** At a terminal, control commands (`pause`, `speed`, `reset`, `quit`) act immediately on a running `wait`; other typed steps queue and are dropped if `reset` or `quit` follows. Piped/non-terminal input runs one line after the previous settles and stops the session at EOF. In lockstep, the case clock pauses up to 5 s between piped lines (timing out with `hold out` and letting the clock resume); interactive lines and `session send` do not hold the clock.
- **Normal exit vs. force-kill:** `quit`, script EOF, or Ctrl+C at the prompt stops the session. A session started by `session start`, the [Plant view](Plant-view#sessions), or a force-killed CLI continues running in the daemon until stopped.

### Holds and stopping

- **Active holds:** Interactive `logicly tag write` and viewer writes are allowed (in lockstep the session dispatches them on the next tick as outside `set` steps; writes during start, reset, or stop are refused). Test runs, other sessions, downloads, and (in lockstep) mode changes or Echo commands are refused while held.
- **Automation (`start` / `send` / `stop`):** `session start` prints the session ID once ready and leaves it running (stopping it if stdout closes before printing). `session send` accepts `--json` before or after the step words.
- When any client stops a session, the prompt stops accepting steps and reports any queued lines it drops. A stop from another client that cuts a step or drops a queued line gives exit code `2`, even if you press Ctrl+C during cleanup.
- While cleanup waits, the prompt and `session follow` print `Stopping: waits for <what>` (`stopping` with `waiting` in JSON). `session list` shows the outcome once the targets are released, even if the last trace is still closing. In lockstep, `segmentEnded` waits for Echo cleanup. If the daemon stops during cleanup, the segment and session both report `faulted`.
- If the final journal write fails, the prompt and Plant view report the error. A provisional record from before Echo cleanup may still contain the steps.
- A failed cancellation during Echo snapshot setup or restore names the request and the affected controller address, including in a system with several targets.
- If the engine link drops during cleanup of a system, `left` names the targets where Echo confirmed the end and those still unconfirmed. It also says which engine handles recovery.
- **Stop timeouts & cleanup:** `session stop` waits for the daemon to finish cleanup (up to 10 s for an active step, at once for a lockstep segment that is not ready yet, 2 min for engine cancel, 2 min per Echo target; if Echo is still restoring after 75 s, the session ends with `left` populated and the controller stays `controller_busy` until Echo finishes, up to 10 min). Losing the engine link or running `logicly stop` ends the session faulted and records the segment; a daemon crash drops the active segment (see [Troubleshooting](Troubleshooting#a-session-ended-when-the-daemon-died)).

### Recording and drafting

- `record` drafts the current segment from its start into a v2 spec when `record stop`, `reset`, `stop`, or a fault ends recording; see [Record a session into a spec](Plant-models#record-a-session-into-a-spec).
- `session send <id> reset` and `session stop` print the resulting `record stop` line (second JSON line for `send`; `recordStop` field for `stop`) and exit `2` if the draft was not written. If the journal lacks the final segment, `session stop` reports which segment is missing and exits `2` after confirming the stop.
- `session draft` regenerates a draft from the journal offline once the segment ends (using the latest recording, the recording matching `--to`, or the full segment if none was recorded). It refuses to overwrite an existing file and journals the written path back to that recording. The Plant view shows the new path even when you chose a different destination.
- In lockstep, an outside write must address the same controller slot. Writes refused at the gate or during validation leave no step. A write that might have landed still appears as an error. Drafts preserve literal dollar signs in strings.
- Send each JSON key only once in a step. The prompt and `session send` also refuse duplicate keys inside a JSON assignment such as `Count={"gt":10,"gt":20}`.
- Marks and outside writes keep all 64 integer bits. Drafts quote decimal digits at or beyond ±2^53, for example `Count: "9007199254740993"`. Older records that flagged a tag in `rounded` leave a comment in the draft.
- Marks or outside writes occurring inside a running `use`, action, or `expect` record `inside` (`kind`, `atMs`) and appear as comments in the draft.

### Exit codes

The prompt, piped scripts, and `session send` share these exit codes (stderr's last line names the failing lines):

| Exit  | When                                                                                                              |
| ----- | ----------------------------------------------------------------------------------------------------------------- |
| `0`   | All steps succeeded, or remaining steps were cut/dropped by an interactive `reset`, `quit`, or Ctrl+C             |
| `1`   | An `expect` was not met                                                                                           |
| `2`   | A step failed or was refused/dropped by another client; a draft failed to write (including on `stop`); or faulted |
| `130` | Ctrl+C during `session start` (stops the session), or a second Ctrl+C (exits without waiting; use `follow`)       |
| `141` | Stdout closed at the prompt or before `session start` printed the ID. The command stops its session.              |

### JSON output

With `--json`, the prompt and `follow` emit one NDJSON object per line keyed by `event`:

| `event`         | Fields                                                                                                                                           |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `started`       | `id`, `target`, `controllers`, `models`, `clock`, `speed`, `start`                                                                               |
| `ready`         | `segment`, `from` (`start` or `reset`), `linksUnwaited` (a system with links on the wall clock with no harness reset, so nothing waits for them) |
| `step`          | `record` (same shape as `session send --json`)                                                                                                   |
| `pace`          | `asked`, `reached`                                                                                                                               |
| `watched`       | `t`, `values` (`{tag, value}` or `{tag, unread}`)                                                                                                |
| `log`           | `model`, `t`, `text`                                                                                                                             |
| `overrun`       | `model`, `t`, `ms`                                                                                                                               |
| `modelsWaiting` | `tick`, `models`, `waitedMs`                                                                                                                     |
| `still`         | `controller`, `since`, `t`, `cause` (`notAnswering`, `notRunning`, `unknown`), `reason`                                                          |
| `moving`        | `controller`, `t`                                                                                                                                |
| `stopping`      | `waiting`                                                                                                                                        |
| `segmentEnded`  | `segment`, `ended` (`reset`, `stopped`, `faulted`), `unrecorded`                                                                                 |
| `traceLacks`    | `segment`, `lacks`                                                                                                                               |
| `ended`         | `state`, `fault` (`model`, `message`, `stack`), `left`                                                                                           |
| `dropped`       | `count`                                                                                                                                          |
| `historyError`  | `message`                                                                                                                                        |
| `--plant` extra | `world`, `poses`, `plant`, `tags` (added when `--plant` is passed; see [Plant models](Plant-models#play-the-plant-in-a-session))                 |

Other subcommands with `--json`:

- `session start --json`: prints `{"id", "clock"}` once ready.
- `session list --json`: returns `{sessions, historyErrors}` with optional `fault`, `left`, `still`, and `waiting` fields per session.
- `session draft --json`: prints the `draft` object (`path`, `expects`, `notes`, `asked`; `record stop` also carries `unwritten`, `again`, `running`, and `by`).
- `session trace`: reads a segment trace offline with the same exit codes (`0` including cut/unclosed, `2` unreadable) and JSON fields as [`logicly test trace --json`](CLI-test#trace-json), replacing `run`/`case`/`turn`/`verdict` with `session`, `segment`, and `segmentEnd` (`reset`, `stopped`, `faulted`, or `null` with `unrecorded`).

## session

```text
logicly session [OPTIONS]
logicly session <COMMAND>
```

### Commands

| Name                        | Description                                                                                             |
| --------------------------- | ------------------------------------------------------------------------------------------------------- |
| [`start`](#session-start)   | Start a session, wait until it is ready, print its id and leave it playing, for steps from session send |
| [`send`](#session-send)     | Give a playing session one step or control, as the prompt takes it, and print how it settled            |
| [`list`](#session-list)     | The workspace's sessions: each one playing, and those recorded, with how each ended                     |
| [`follow`](#session-follow) | Follow a session another client started, printing its lines as the prompt does, until it ends           |
| [`stop`](#session-stop)     | Stop a session, wherever it was started, once its hold has gone                                         |
| [`draft`](#session-draft)   | Write a segment's draft again from its record, as record stop writes it                                 |
| [`trace`](#session-trace)   | A segment's trace, read from its file                                                                   |

### Options

| Name                             | Description                                                                                                                                                                                                                                                   |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--target <[CONTROLLER=]TARGET>` | Which registered target (default: the one registered); for a system, each controller's as &lt;controller&gt;=&lt;target&gt; (default: the target of the controller's own name)                                                                                |
| `--as-found`                     | Play from what the controllers hold rather than the harness's start state                                                                                                                                                                                     |
| `--speed <FACTOR>`               | The speed the case clock is paced to in lockstep: 0.25x, 0.5x, 1x, 2x, 4x or 8x                                                                                                                                                                               |
| `--trace <TAG>`                  | Have each segment's trace read this tag too, as a spec names it, beside the harness's trace.tags; once for each tag                                                                                                                                           |
| `--wall-clock`                   | Run free on the wall clock even on an Echo controller (no co-simulation lockstep), so SCADA/HMI and Studio writes run unobstructed                                                                                                                            |
| `--tick-ms <MS>`                 | Wall-clock model poll interval in milliseconds (20 to 1000; default: fastest declared model interval down to 20 ms, else 50 ms). Refused in lockstep                                                                                                          |
| `--plant`                        | Say each model's plant as the Plant view would draw it: for each tick, a row for each model with its items, the parts that moved, those its model says jammed and how many items fell, then a row of the tags the tick carries for its lamps, pairs and wires |

## session start

```text
logicly session start [OPTIONS]
```

Start a session, wait until it is ready, print its id and leave it playing, for steps from session send

### Options

| Name                             | Description                                                                                                                                                                    |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `--target <[CONTROLLER=]TARGET>` | Which registered target (default: the one registered); for a system, each controller's as &lt;controller&gt;=&lt;target&gt; (default: the target of the controller's own name) |
| `--as-found`                     | Play from what the controllers hold rather than the harness's start state                                                                                                      |
| `--speed <FACTOR>`               | The speed the case clock is paced to in lockstep: 0.25x, 0.5x, 1x, 2x, 4x or 8x                                                                                                |
| `--trace <TAG>`                  | Have each segment's trace read this tag too, as a spec names it, beside the harness's trace.tags; once for each tag                                                            |
| `--wall-clock`                   | Run free on the wall clock even on an Echo controller (no co-simulation lockstep), so SCADA/HMI and Studio writes run unobstructed                                             |
| `--tick-ms <MS>`                 | Wall-clock model poll interval in milliseconds (20 to 1000; default: fastest declared model interval down to 20 ms, else 50 ms). Refused in lockstep                           |

## session send

```text
logicly session send [OPTIONS] <ID> <STEP>...
```

Give a playing session one step or control, as the prompt takes it, and print how it settled

### Arguments

| Name        | Description                                                                             |
| ----------- | --------------------------------------------------------------------------------------- |
| `<ID>`      | The session's id, as session list names it                                              |
| `<STEP>...` | The step, as the prompt takes it: set Conveyor.Run=1, put place=infeed, speed 4x, reset |

## session list

```text
logicly session list [OPTIONS]
```

The workspace's sessions: each one playing, and those recorded, with how each ended

## session follow

```text
logicly session follow [OPTIONS] <ID>
```

Follow a session another client started, printing its lines as the prompt does, until it ends

### Arguments

| Name   | Description                                |
| ------ | ------------------------------------------ |
| `<ID>` | The session's id, as session list names it |

### Options

| Name      | Description                                                                             |
| --------- | --------------------------------------------------------------------------------------- |
| `--plant` | Say each model's plant as the Plant view would draw it, as logicly session --plant does |

## session stop

```text
logicly session stop [OPTIONS] <ID>
```

Stop a session, wherever it was started, once its hold has gone

### Arguments

| Name   | Description                                |
| ------ | ------------------------------------------ |
| `<ID>` | The session's id, as session list names it |

## session draft

```text
logicly session draft [OPTIONS] <ID> <SEGMENT>
```

Write a segment's draft again from its record, as record stop writes it

### Arguments

| Name        | Description                                                  |
| ----------- | ------------------------------------------------------------ |
| `<ID>`      | The session's id, as session list names it                   |
| `<SEGMENT>` | The segment's number, as history and the record stop name it |

### Options

| Name          | Description                                                                                                                                                  |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `--to <PATH>` | Where the draft goes, a .yaml path from the workspace's root under a spec root (default: recorded/&lt;id&gt;-&lt;segment&gt;.yaml under the first spec root) |

## session trace

```text
logicly session trace [OPTIONS] <ID> [SEGMENT]
```

A segment's trace, read from its file: the named tags where any changed, every one's value on each line, the steps where they settled, and where its middle was let go

### Arguments

| Name        | Description                                                                                   |
| ----------- | --------------------------------------------------------------------------------------------- |
| `<ID>`      | The session's id, or any prefix of one that names a single session                            |
| `[SEGMENT]` | The segment, from 1; where none is named, the session's latest: the one playing, where one is |

### Options

| Name                  | Description                                                                                                                      |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `--tag <TAG>`         | A tag to read, repeated for each; as the trace names it, in any letter case. Without one, the tags the trace holds and its steps |
| `--from <DURATION>`   | Segment time to read from, as a spec writes a duration (500ms, 2s)                                                               |
| `--to <DURATION>`     | Segment time to read to                                                                                                          |
| `--before <DURATION>` | Read the segment before's last span of this length first, as the controllers came into this segment                              |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
