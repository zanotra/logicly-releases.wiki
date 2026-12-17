# Plant models

A plant model supplies the physical response an emulator lacks: it reads controller outputs and writes simulated inputs, while a test spec checks whether the program behaved correctly.

For example, the MotorBench ladder owns `Motor.Sts.Running`. The model watches that bit and sets a separate `SIM_MotorFeedback` tag after a short delay, never writing the PLC's own running bit.

Jump to: [Write a model](#write-a-model) · [Model a line](#model-a-line) · [Actions](#actions) · [Scaffold from IOMap](#scaffold-a-model-from-the-mapping-routine) · [Declare](#declare) · [Sessions](#play-the-plant-in-a-session) · [Recording](#record-a-session-into-a-spec) · [Tests](#use-models-in-tests) · [Offline bench](#check-a-model-offline)

## Write a model

Save this as `tests/models/motor_feedback.py`:

```python
import logicly


class MotorFeedback(logicly.model.Model):
    watchTags = ("Motor.Sts.Running",)
    ownedTags = (logicly.model.TagDeclaration("SIM_MotorFeedback", "BOOL"),)
    intervalSeconds = 0.1

    def setup(self, turn):
        self.runningFor = 0.0

    def tick(self, turn):
        running = logicly.model.requireValue(turn, "Motor.Sts.Running")
        self.runningFor = self.runningFor + turn.deltaSeconds if running else 0.0
        logicly.model.write(turn, {"SIM_MotorFeedback": self.runningFor >= 0.2})
```

Each file defines one `logicly.model.Model` subclass:

- `setup(self, turn)` runs once before the first tick; `tick(self, turn)` runs on each delivered poll.
- `turn.deltaSeconds` is elapsed case time in seconds (`0` on the first tick; `power: cycle` and `download` steps add none).
- `logicly.model.write` queues a batch of writes applied when the turn finishes.

## Model a line

For conveyors, stops, pushers, and sensors, describe the geometry in a [layout](Plant-layouts), set `layout` and `wiring` on your model, and let `self.line` step items and sensor signals automatically.

See [Build a plant from a layout](Build-a-plant-from-a-layout) for a full walkthrough and [Python model reference](Python-model-reference#lines) for the `Line` API.

## Actions

An action is an intentional fault or intervention declared with `@logicly.model.action` (such as a jam, tripped overload, air loss, or hand-removed item):

- In a test spec: [`do` step](Test-spec-reference#run-an-action).
- In a [session](#play-the-plant-in-a-session): prompt (`do <action> [k=v ...]`), `logicly session send`, or the **Actions** menu in the [Plant view](Plant-view#actions).
- Offline: [`logicly.bench.act`](Python-model-reference#create-and-bench).

See [Break a plant with an action](Break-a-plant-with-an-action) for a worked example and [Python model reference](Python-model-reference#actions) for parameter rules.

## Scaffold a model from the mapping routine

If your program copies physical I/O to program tags in a mapping routine (such as `IOMap`), build the simulation project first and scaffold the model:

```sh
logicly model init --out tests/models/plant.py
```

This generates an `IO` dictionary mapping each plain-copy program tag to its `SIM_` input or output tag:

```python
IO = {
    # in
    "Stn04.Prox": "SIM_Local_1_I.Data.3",  # Local:1:I.Data.3, MainProgram/IOMap:3
    # out
    "Line.Siren": "SIM_Local_3_O.Data.12",  # Local:3:O.Data.12, MainProgram/IOMap:38
}
```

- Refuses to overwrite an existing file. Non-plain rungs (inverted contacts, branches, latches, structured text) are listed as comments to map manually.
- Multi-controller systems get one table per controller with qualified names (`sort/DivertCtl.TallEye`). If the harness declares a layout, its signals are listed for wiring through `IO`.
- `logicly harness check`, `logicly test validate`, and every run verify `IO` against the mapping routine and verify every wired tag's type against the project before holding a target (writing to an untyped module address like `Local:1:I.Data.0` is refused at runtime; wire the `SIM_` tag instead).

## Declare

Build the simulation copy with any model-owned tags, register your Echo target, and declare the model in `logicly.yaml`:

```sh
logicly project sim MotorBench --name MotorBenchSim --model tests/models/motor_feedback.py
logicly target add echo 192.0.2.10 --via studio
```

```yaml
version: 1
harness:
  project: MotorBenchSim
  models:
    - tests/models/motor_feedback.py
```

Download `MotorBenchSim` onto a compatible Echo controller in Program mode, then switch it to Run mode. Model paths are relative to the workspace root, and every run and session hosts the harness's models. Models are refused on hardware targets. See [Files and configuration](Files-and-configuration#workspace-file).

## Play the plant in a session

Play the harness interactively from the [Plant view](Plant-view#sessions) or a terminal:

```sh
logicly session --target echo
```

At the prompt, enter one step per line: model actions (`jam station=4`), fragments (`use clear-jam`), direct controls (`plant spawn ...`), `set`, `expect`, `wait`, `watch`, and `mark`. Every segment is recorded and traced (`logicly history show <id>`, `logicly session trace <id>`).

| Mode                             | Default in                                       | Clock                                                                                                                             | Start state & `reset`                                                                        | `speed`, `pause`, `resume`, `record`                                                    |
| -------------------------------- | ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Echo lockstep                    | CLI (`logicly session`)                          | Stepped with Echo (0.25x to 8x)                                                                                                   | Uses harness start state (or `--as-found`); `reset` restores the session's starting snapshot | `speed`, `pause`, `resume`; `record` (from start state only; refused with `--as-found`) |
| Echo wall-clock (`--wall-clock`) | [Plant view](Plant-view#sessions) (**Free-run**) | PC clock (SCADA/HMI/Studio stay live; fastest declared model interval down to 20 ms, default 50 ms, or `--tick-ms` 20 to 1000 ms) | Uses start state (or `--as-found`); `reset` restores start state (refused with `--as-found`) | Refused                                                                                 |
| Other emulators                  | CLI & Plant view                                 | PC clock (1x)                                                                                                                     | As found (`--as-found` required if start state declared); `reset` refused                    | Refused                                                                                 |

- **Holds and live writes:** A session blocks test runs, downloads, and other sessions, while allowing your live tag writes (in lockstep, outside writes land on the next tick and are recorded). A session has no verdict and does not restore tags on stop.
- **Wall-clock pauses & restarts:** Models pause if the controller stops answering or leaves Run mode, and receive a [restart turn](Python-model-reference#restarts) rewriting model-owned tags when it recovers.
- **Stopping:** `quit`, script EOF, or Ctrl+C stops a prompt session. Sessions started via `logicly session start` or the Plant view keep running until stopped (`logicly session stop <id>` or **Stop**); `logicly session follow <id>` detaches cleanly on Ctrl+C.
- **Live plant text output:** Add `--plant` to print per-tick items, moving parts, jams, falls, and wired/lamp/pair tags (with `--json`, emits `world`, `poses`, `plant`, and `tags` events; see [CLI session](CLI-session#json-output)).

### Record a session into a spec

In lockstep from the harness start state, `watch` the tags you want asserted, run `record`, exercise the plant, `mark` key moments, and finish with `record stop`:

```text
watch Stack.Count Stack.Full
record
put place=infeed
wait 4s
mark stacked
record stop
```

```text
[   4.1s] record stop  ok
  Draft written to tests/specs/recorded/20261208-101500-a1b2-1.yaml, which the suite's next test run runs
```

Key recording rules:

- **Starts from segment start:** The draft captures the full segment from its start (not from `record`), with a comment marking where `record` ran and `wait` steps for elapsed case time.
- **Assertions come from `mark`:** Each `mark` writes `expect` steps (`within: 0ms`) for currently watched tags. Watch tags first, or the draft will assert nothing.
- **Edge cases flagged as comments:** Failed, errored, cut, or still-running steps, marks or outside writes occurring inside a running `use`/action/`expect`, and values flagged as `rounded` in older records are emitted as comments (the header warns if the draft will not reproduce the session verbatim). Outside writes to model-owned words are omitted because specs cannot write them.
- **File paths & recovery:** Pass `record <path>` (under a spec root, outside `fragments/`) or accept the default `recorded/<session>-<segment>.yaml`. Drafts never overwrite existing files. `reset`, `stop`, or a fault ends recording and writes the draft; if writing fails, re-export after the segment ends with `logicly session draft <session> <segment> --to <path>`.
- **Timing precision:** Piped scripts pause the lockstep clock between lines (up to 5 s) so waits are reproducible at any speed; interactive typing and `session send` land at current case time.

Run the generated draft on Echo to confirm it passes, then tighten or loosen `within` windows and remove unneeded checks.

### Play a system in a session

Bind each controller in a [system of controllers](Files-and-configuration#a-system-of-controllers) (unbound controllers default to targets matching their own name):

```sh
logicly session --target line=echo-line --target skid=echo-skid
```

One session holds all targets through one engine on a shared clock (lockstep with link steps when Echo steps all of them; wall-clock otherwise). Models read across all controllers and route each write to the named controller; `reset` resets each controller in harness order. In lockstep, a system with links is restored together and each segment waits for its links before it is ready, as [a run's case does](Run-tests#test-a-system-of-controllers).

## Use models in tests

Declare models in `logicly.yaml`, not inside specs. Each case gets fresh model instances.

- **Lockstep required:** Test runs with models step Echo's clock and wait for model writes before advancing; targets without lockstep are refused before holding anything. Restarts (`power: cycle`, `download`) add no case time (see [A plant across a restart](Test-spec-reference#a-plant-across-a-restart)). If an Echo clock jumps backwards, the case ends as `error`.
- **Poll cadence and 1000 ms turn cap:** Modelled test runs have a 100 ms minimum poll interval; wall-clock sessions floor at 20 ms (using the fastest declared model interval before falling back to 50 ms, or `--tick-ms`). Models in a harness share the fastest requested interval. On the wall clock, skipped polls accumulate into `deltaSeconds` (reported in `skippedPolls`), and each turn advances a model's clock by at most 1000 ms (logging any lag beyond 1000 ms).
- A model can decline an action with [`logicly.model.ActionRefused`](Python-model-reference#actions). Only that case ends with `error` unless `--fail-fast` is set.
- **Faults stop the run:** Unhandled exceptions, refused model writes, or turns exceeding `tickDeadlineSeconds` end the case as `error` and mark all remaining cases `not-run` even without `--fail-fast`.

## Check a model offline

Run this script beside `motor_feedback.py` in `tests/models/` (or use `tests/bench_feedback.py` from [Examples](Examples)):

```python
import logicly
from motor_feedback import MotorFeedback

bench = logicly.bench.create(MotorFeedback(), initialValues={"Motor.Sts.Running": True})
logicly.bench.advance(bench, seconds=0.3)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is True
```

The offline bench tests Python model behavior against an in-memory tag table without executing Logix ladder.

## Upgrade a workspace to a harness

Workspaces using legacy `harness.yaml`, target-attached models (`target add --model`), `.logicly/harnesses.json`, or pre-0.11 single-string `via` entries are refused until migrated:

```sh
logicly harness init --project MotorBenchSim
```

This consolidates those settings into `logicly.yaml` and removes the legacy files. Commit `logicly.yaml` afterwards.

[Download the examples](Examples) · [Model and bench API](Python-model-reference) · [Session command](CLI-session)
