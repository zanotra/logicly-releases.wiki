# Echo controllers

Create and manage FactoryTalk Logix Echo controllers from Logicly.
The selected Windows engine must have Echo and its SDK available.

## Create a controller

In the **Targets** view, choose **Register a target > New Echo controller**.
Choose the family, firmware, address, chassis and slot, then **Create and register**. Where more
than one engine has Echo, choose the **Engine** to create it on. **Address** offers the free
addresses of that machine's network adapters, and **Slot** the free slots of the chassis chosen. A
**New chassis** is named in its own field. Leave **Netmask** empty to take the adapter's.

```sh
logicly echo list --via studio
logicly echo create echo --family controllogix-5580 --firmware 38 --chassis Demo --slot 0 --address 192.0.2.10 --via studio
```

Replace the address with a free address of that machine's network adapters. `logicly echo list`
shows each with the controller holding it, and `echo create` refuses any other, naming the free
ones.
Creation also registers the target with the correct **Via** setting.
It registers it on this machine alone, in `.logicly/state/targets.json`, which Git ignores, so making and removing a controller leaves what Git tracks as it was.
For a controller the team shares, such as the one [CI](Run-specs-in-CI) runs on, add `--shared`: the target goes in `.logicly/targets.json`, to commit.
If Studio is on another machine, creation lists that machine's engine after the Echo machine's
when it is connected, so the controller is loaded from there and run from the Echo machine. One
connected later is added by registering the target again (here `studio-pc`):

```sh
logicly target add echo 192.0.2.10 --via studio --via studio-pc
```

`target add` registers the target in `.logicly/targets.json`, shared, moving it out of this machine's file.

The available families and firmware depend on the installed Echo release.

## Register a controller Echo already holds

Choose **Register a target > Find Echo controllers**. It lists the controllers on the engine with
Echo, or on the **Engine** you choose where several have it: each with its address, emulator,
firmware revision, mode and the project it holds. **Register** fills in the registration through
that engine, and a connected engine with Studio after it where that engine has none. A controller a
target already names is marked **Registered**, and **Edit** opens that target.

A controller is marked **Off** when it is turned off, and **Low fidelity** when its continuous task
falls behind its own clock, so its timing is not what hardware's would be. Where Echo says something
went wrong with the emulator itself, a red badge says what: **Not started** (Echo could not start
it), **Closed** (it was closed outside Echo) or **Not removed** (Echo could not remove it).

Load a matching [simulation project](Simulation-projects), then put the controller into Run mode.

## Save a starting state

```sh
logicly echo snapshot save echo Ready
logicly echo snapshot list echo
logicly echo snapshot restore echo Ready
```

A snapshot includes logic, tag data, time and execution state.
Saving and restoring restart the controller. Saving while paused is refused.
Restore returns its clock to PC time. Multi-controller snapshots are not supported by this interface.
Under a test run or a session in lockstep, the **Snapshots** dialog disables **Save**, **Restore**
and **Delete** and names the holder.

Use **Start from** at the top of the project's **Tests** view, or `logicly test run ... --from Ready`, to run from a saved snapshot. A harness that declares a [start state](Run-tests#start-every-run-from-a-start-state) offers it there too, with **As found**.
The named snapshot is kept for later use.

## Pause and step time

```sh
logicly echo clock echo
logicly echo pause echo
logicly echo step echo 500ms
logicly echo resume echo
```

Pausing stops execution while leaving tag access available.
Step requires a paused controller and advances by the specified duration.
Resume synchronizes with PC time.

A test run, or a session in lockstep, owns the controller clock while it plays. The status bar says the controller is **stepped**, and manual clock changes are disabled, the lock beside them naming the run or session.
A session in lockstep steps the controller with the models, and its own `pause`, `resume` and `speed` move the clock. A session on the wall clock leaves the clock, power, key and snapshots to you. See [Play the plant in a session](Plant-models#play-the-plant-in-a-session).

## Turn a controller off and on, or turn its key

In the **Targets** view, open an Echo target's menu (**More**) and choose **Turn off** or
**Turn on**, or **Key switch > Run**, **Program** or **Remote**. The card of a controller that is
off says **Off**.

```sh
logicly echo stop echo
logicly echo start echo
logicly echo key echo program
logicly echo key echo remote
```

A controller turned off keeps its program and tag values, and runs its first scan again when it is
turned on. Turning it on returns once it answers. Echo can lose the program of a controller left off
for minutes: it then starts in Remote Program and no tag reads. Restore a snapshot or download the
project again. With the key in **Run** or **Program** the
controller stays in that mode: mode changes and downloads are refused until the key is back in
**Remote**, which keeps the mode the key left it in.

Turning off and the key switch are refused while the controller is paused: resume it first. The key
switch is refused while the controller is off. A test run or a session in lockstep holds all three,
and the menu disables them, the card naming the holder; a spec turns the key or power-cycles the
controller with its own `mode` and `power` steps.

## After the Echo engine restarts

An engine that stops with a controller paused, or in the middle of a run, puts that controller back when it starts again. It puts a paused one back on PC time. For a run, it puts the controller back on PC time and deletes the snapshot the run took, without restoring it: what the run wrote stays in the controller. Until a controller is back, the engine holds it back. It serves the rest of Echo, and it tries the held one again every 30 seconds.
An agent that loses its link to the daemon in the middle of a run ends the run the same way at once, and holds back a controller it could not end yet, such as one Echo is still restoring.

A held controller is named, with why, under the engine's Echo SDK line in `logicly status`, under the agent in `logicly agent list`, and as a `held back` line in the agent's row in Settings > Engines. Every command on it is refused `echo_held`, with the same reason. The one exception is `logicly echo remove`. A held controller usually comes back by itself within a minute. If Echo cannot start it (Echo says it `unexpectedly stopped during startup`), the line is red and the controller will not come back by itself:

- Power-cycle the controller in Echo's dashboard. The engine sees it at its next try.
- Or remove it with `logicly echo remove` and make it again. The engine then forgets it, and deletes the snapshot a run of it took.

A run over several controllers is put back one controller at a time. Only a controller Echo will not take back stays held.

## Remove a snapshot or controller

```sh
logicly echo snapshot delete echo Ready
logicly echo remove echo
```

Removing a controller deletes it, unregisters its target, drops the target's pairing with it and removes its chassis if empty. Echo gives each controller it makes a new serial, and `echo create` pairs the name with the one it made, so a controller removed and made again under its name takes writes with nothing to re-pair.
Active tests, sessions or downloads block removal.

[Every Echo option](CLI-echo) · [Run tests](Run-tests)
