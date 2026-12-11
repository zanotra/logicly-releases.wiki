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

A session plays on one of two clocks, and its first line says which. Where an engine steps the target, an [Echo controller](Echo-controllers), it plays in lockstep: the controller and the models tick together, paced to the wall at the speed asked, and it starts from the harness's [start state](Run-tests#start-every-run-from-a-start-state) unless `--as-found`. On any other emulator it plays on the wall clock, at 1x, from what the controller holds, so where the harness declares a start state it needs `--as-found`; `speed`, `pause`, `resume` and `reset` need lockstep and are refused by name, and `record` is refused saying it records only in lockstep from the start state. Hardware is refused before anything is held.

On the wall clock the models tick on the controller's polls, so a controller that stops answering, or answers but does not run its logic (its key in Program, or faulted), stands them still: the session says when it stopped and why, `session list` shows it as `running; <controller> not answering` or `running; <controller> not running its logic` until it answers and runs again, and the segment's record keeps each while it stood them still. The daemon looks again 1 s after it stopped answering, then every 5 s for a minute and every 30 s after, so the models can stand still up to 5 s after a controller back within the minute, and up to 30 s after one back later. Where the models read no tags, a controller that stops answering is noticed after three unanswered probes, about 17 s. A controller that answers but fails every read stands them still as one not answering. When it answers or reads again, or its key turns to Run or Program, each model gets a [restart turn](Python-model-reference#restarts), reading what the controller holds even in Program, that writes again what it owns, undoing your `tag write`, or the session's own `set`, of a tag a model owns. A network gap gives that turn as a power cycle does. The mode is read one poll in ten, so a key turned to Program and back between two mode reads is never heard; see [the wall clock's limits](Python-model-reference#restarts).

At a speed the controller and the plant cannot keep, the session plays as fast as they can and says the speed it reached, `Reached 1.2x of 4x`, and `Back at 4x` once it keeps the speed asked again. A step that stalls the clock, such as an `expect`'s polls, is forgiven rather than caught up in a burst.

Once the session says it is ready, the prompt takes one step a line: an action of the models (`do <action>` for one named like a step, such as `do reset`), `use <fragment>`, `set`, `expect`, `wait`, `watch`, `mark`, and in lockstep `speed`, `pause`, `resume`, `reset`, `record [path]` and `record stop`. `reset` ends the segment and starts a new one from the start state, with the plant built fresh and unpaused. Input that is not a terminal is read as a script, a line once the one before has settled, and the session stops at its end. In lockstep the case clock holds still between a script's lines, as a pause holds it, for up to 5 s, so a script lands at the same case times at any speed; a hold that runs out is said as `the script's next line did not come within 5 s, so the clock went on` (kind `hold out` in `--json`) and the clock goes on, and the session holds nothing more for that script. A line that lands while another client's step runs holds nothing. Lines typed at a terminal and `session send` hold nothing. At a terminal the next line is read while a step runs, so `pause`, `speed`, `reset` and `quit` act on a long `wait` at once; a step typed meanwhile waits its turn, and a `reset` or `quit` typed after it drops it, as the session drops what it has queued. `quit`, the end of a script and Ctrl+C stop the session. However the prompt ends, the session it started stops with it.

The prompt, a script and `send` exit alike:

| Exit  | When                                                                                                                                                                                                                                                                                                   |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `0`   | Every step came out ok, or was cut or dropped by a `reset` or `quit` typed at a terminal, or by Ctrl+C                                                                                                                                                                                                 |
| `1`   | An `expect` was not met                                                                                                                                                                                                                                                                                |
| `2`   | A step was refused or errored, or was cut or dropped by another client; a draft was not written; the session faulted                                                                                                                                                                                   |
| `130` | Ctrl+C while `session start` waited, which stops the session, or a second Ctrl+C at the prompt or in `session start`, which leaves without waiting for the stop and says whether the session may still play, or that the daemon still stops it and `logicly session follow <id>` follows it to its end |
| `141` | `session start`'s stdout closed before its id was printed, which stops the session                                                                                                                                                                                                                     |

The last line on stderr names the lines of each.

A [system of controllers](Files-and-configuration#a-system-of-controllers) binds each controller as `--target <controller>=<target>` and plays them all on one clock; see [Play a system in a session](Plant-models#play-a-system-in-a-session).

The session holds its targets: your `logicly tag write` and the viewer's writes pass, while a run or another session is refused, naming the holder, as is a download and, in lockstep, a mode change or an Echo command. In lockstep the session sends your write itself, as a `set` step of source `outside`, at its next tick (within a poll, inside a running `wait` too) with the clock still, so it lands on a known tick, and the write answers as ever. A session starting, resetting or stopping refuses it, saying so. `start` leaves the session playing for an agent and prints its id once it is ready, and stops it where the id cannot be printed or its frames cannot be read, naming it on stderr. A session on the wall clock faults before it is ready where its first controller's watch gives no poll within 10 s, or the models are held all that while because a controller is not running, saying the models never ticked and why; `send` gives it one step, taking `--json` before or after the step's words. `session stop` of an id no session in the workspace has is refused. From a stop until the session ends, `session list` shows it `stopping; waits for <what>`, such as `Echo to finish restoring snapshot <name> onto <target>, then to end the session there`, and `session stop` waits as long as the daemon may take: 10 s for the step under way, 2 minutes for the engine to answer a cancel, and 2 minutes for each controller's end on Echo. A session is the daemon's: one started from the [Plant view](Plant-view#sessions) or by a killed CLI plays on until stopped. A stop in lockstep waits for the step or poll under way, and one the engine does not answer within 10 s cancels the segment's run and ends the session faulted, naming the targets and the request it waited for, such as `testRunPause` or `testRunWrite`. A start or restore under way is cancelled, and the stop waits for the engine to answer the cancel; one it does not answer ends the session faulted, naming the request. Each target is then ended on Echo, once Echo has finished what the cancelled request asked of it, such as restoring a snapshot, and the controller it restarted answers again. Where Echo is still at it 75 s on, the session ends with `left` saying so: the engine ends the run on Echo itself once Echo has finished, and until then a run or session started on that controller is refused `controller_busy`, naming what Echo is doing. A restore Echo has not finished within a minute is followed for ten, after which the engine lets the controller go. Where the engine's link went before it answered, `ended`'s `left` says so and who ends the run on Echo later: the engine agent, or the next engine started on that box; where the end takes past the link's two minutes, `left` says the engine goes on with it. A session whose engine link ends, as when the engine restarts, has lost its hold and ends faulted, saying so. `logicly stop` ends it at once and records it, faulted because the daemon stopped, even while a stop of yours waits; a daemon that dies ends it without a record of its last segment, see [Troubleshooting](Troubleshooting#a-session-ended-when-the-daemon-died).

Each segment is recorded with every step against case time from the segment's start; `logicly history list --kind session` lists them. See [Plant models](Plant-models#play-the-plant-in-a-session).

`record` drafts the segment into a spec, written at `record stop` or wherever the segment ends; see [Record a session into a spec](Plant-models#record-a-session-into-a-spec). `record stop`'s record has `draft`: `path`, `expects` and `notes`, `asked` where a file that came there put it beside, or `unwritten` saying why and `again` saying what writes it, and `running`, the step still under way as the recording ended, and `by` where the session ended the recording: `reset`, `stop`, `daemon` or `fault` where the segment's end did, `bound` where the segment's record had no room for more. `record`'s own record holds its path in `step`. A `reset` sent with `session send`, and `session stop`, print the `record stop` their end added after their own line, with where the draft went or why it was not written; with `--json`, `send` prints it as a second line and `stop` as `recordStop`. One whose draft was not written exits 2, `session stop` included. `session draft` writes a segment's draft again from the journal, as `record stop` would, once the segment has ended, with or without a daemon: from the segment's start to the end of its latest recording, or the one that drafted to `--to`, or the whole segment where it recorded none. A `--to` that is none of several recordings' paths is refused, naming them. A draft it writes for a recording is journaled as that recording's, so the session's view says where it went, and an open Plant view within 5 seconds; a second `session draft` of it to the same path is refused, as the file is there. Where the journal refuses that, it warns that the session's record still says the draft was not written, and exits 0, as the draft is there. With `--json` it prints the `draft` object a written `record stop` holds: `path`, `expects`, `notes` and `asked`. A watch's, a mark's or a write from outside's record has `rounded`, naming each tag whose LINT or ULINT value past 2^53 the record rounds. A mark, or a write from outside, taken inside a running `use`, action or `expect` has `inside` (the step's `kind` and the case time it began, `atMs`), and the prompt says under it that a draft holds it as a comment.

With `--json`, the prompt and `follow` print one object a line, its `event` saying which:

| `event`         | Fields                                                                                         |
| --------------- | ---------------------------------------------------------------------------------------------- |
| `started`       | `id`, `target`, `controllers`, `models`, `clock`, `speed`, `start`                             |
| `ready`         | `segment`, `from` (`start` or `reset`), `linksUnwaited`                                        |
| `step`          | `record`: the step's record, as `session send --json` prints it                                |
| `pace`          | `asked`, `reached`                                                                             |
| `watched`       | `t`, `values`: each `{tag, value}`, or `{tag, unread}` where it would not read                 |
| `log`           | `model`, `t`, `text`                                                                           |
| `overrun`       | `model`, `t`, `ms`                                                                             |
| `modelsWaiting` | `tick`, `models`, `waitedMs`                                                                   |
| `still`         | `controller`, `since`, `t`, `cause`, `reason`: it stands the models still                      |
| `moving`        | `controller`, `t`: it answers and runs again                                                   |
| `stopping`      | `waiting`: what the stop waits for now, as it moves on                                         |
| `segmentEnded`  | `segment`, `ended` (`reset`, `stopped` or `faulted`), `unrecorded`                             |
| `traceLacks`    | `segment`, `lacks`: once its trace is closed, what it does not hold, or why it was not written |
| `ended`         | `state`, `fault` (`model`, `message`, `stack`), `left`: what its end left undone               |
| `dropped`       | `count`: frames let go past what a follower that fell behind is kept                           |
| `historyError`  | `message`: a record of the journal that would not read                                         |

`session trace` reads a segment's trace as `test trace` reads a case's, with no daemon, and exits as it does: `2` where the trace cannot be read, `0` for one cut, stopped or never closed, which says so: see [Read a case's trace](Results-and-history#read-a-cases-trace). With `--json` it prints one object, as `test trace` does but naming `session`, `segment` and `segmentEnd` (null where the segment has no record yet, `unrecorded` saying why) in place of the run's case:

| Field                | What                                                                                                   |
| -------------------- | ------------------------------------------------------------------------------------------------------ |
| `session`, `segment` | The segment read                                                                                       |
| `segmentEnd`         | `reset`, `stopped` or `faulted`; null with no record yet, `unrecorded` saying why                      |
| `clock`              | `lockstep` or `wall`                                                                                   |
| `world`              | `{version, identity}` its worlds stepped under, `{said}` where its identity does not read, or null     |
| `traced`             | Every tag the trace read                                                                               |
| `tags`               | The tags asked with `--tag`                                                                            |
| `ticks`              | Ticks it held, those cut among them                                                                    |
| `firstMs`, `lastMs`  | Its first and last tick's time, or null with none                                                      |
| `fromMs`, `toMs`     | The span read; no `toMs` without `--to`                                                                |
| `cut`                | `{fromMs, toMs, ticks}`: the middle let go, after `fromMs` and before `toMs`; or null                  |
| `ended`              | `{kind}`: `closed`, `stopped` (with `atMs` and `why`), `writing` or `unclosed` (with `lastMs`)         |
| `lines`              | Each `{tMs, values}`, `{tMs, step}` (the step's record), `{tMs, stepUnread}` or `{cut}`, in time order |
| `before`             | With `--before`: the earlier one's `lines`, span and `ended`, and its `case` or `segment`              |

`--plant` adds `world`, `poses`, `plant` and `tags`. `session start --json` prints `{"id", "clock"}` once the session is ready. `session list --json` is an object with `sessions` and `historyErrors`; a session that faulted has `fault`, as `ended` gives it, one whose end left something undone has `left`, one playing has `still`, as the event gives it, for each controller standing the models still now, and one stopping has `waiting`, what its stop waits for now. A `still` controller's `cause` is `notAnswering`, its `reason` saying why, or `notRunning`, its `reason` naming the mode it is in; `unknown` is a cause from a daemon newer than the CLI, which `session list` says as `still`.

## session

```text
logicly session [OPTIONS]
logicly session <COMMAND>
```

### Commands

| Name     | Description                                                                                                                                                            |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `start`  | Start a session, wait until it is ready, print its id and leave it playing, for steps from session send                                                                |
| `send`   | Give a playing session one step or control, as the prompt takes it, and print how it settled                                                                           |
| `list`   | The workspace's sessions: each one playing, and those recorded, with how each ended                                                                                    |
| `follow` | Follow a session another client started, printing its lines as the prompt does, until it ends                                                                          |
| `stop`   | Stop a session, wherever it was started, once its hold has gone                                                                                                        |
| `draft`  | Write a segment's draft again from its record, as record stop writes it                                                                                                |
| `trace`  | A segment's trace, read from its file: the named tags where any changed, every one's value on each line, the steps where they settled, and where its middle was let go |

### Options

| Name                             | Description                                                                                                                                                                                                                                                   |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--target <[CONTROLLER=]TARGET>` | Which registered target (default: the one registered); for a system, each controller's as &lt;controller&gt;=&lt;target&gt; (default: the target of the controller's own name)                                                                                |
| `--as-found`                     | Play from what the controllers hold rather than the harness's start state                                                                                                                                                                                     |
| `--speed <FACTOR>`               | The speed the case clock is paced to in lockstep: 0.25x, 0.5x, 1x, 2x, 4x or 8x                                                                                                                                                                               |
| `--trace <TAG>`                  | Have each segment's trace read this tag too, as a spec names it, beside the harness's trace.tags; once for each tag                                                                                                                                           |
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
