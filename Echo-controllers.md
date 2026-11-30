# Echo controllers

Create and manage FactoryTalk Logix Echo controllers from Logicly.
The selected Windows engine must have Echo and its SDK available.

## Create a controller

In the **Targets** view, choose **Register a target > New Echo controller**.
Choose the family, firmware, address, chassis and slot, then **Create and register**. Where more
than one engine has Echo, choose the **Engine** to create it on.

```sh
logicly echo list --via studio
logicly echo create echo --family controllogix-5580 --firmware 38 --chassis Demo --slot 0 --address 192.0.2.10 --via studio
```

Replace the address with an unused address reachable from that Windows machine.
Creation also registers the target with the correct **Via** setting.
If Studio is on another machine, creation lists that machine's engine after the Echo machine's
when it is connected, so the controller is loaded from there and run from the Echo machine. One
connected later is added by registering the target again (here `studio-pc`):

```sh
logicly target add echo 192.0.2.10 --via studio --via studio-pc
```

The available families and firmware depend on the installed Echo release.

## Register a controller Echo already holds

Choose **Register a target > Find Echo controllers**. It lists the controllers on the engine with
Echo, or on the **Engine** you choose where several have it: each with its address, emulator and
firmware revision. **Register** fills in the registration through that engine, and a connected
engine with Studio after it where that engine has none. A controller a target already names is
marked **Registered**, and **Edit** opens that target.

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

A test run owns the controller clock while running. The status bar identifies the run, and manual clock changes are disabled.
Interactive simulations run on wall-clock polls; see [Plant models](Plant-models).

## After the Echo engine restarts

An engine that stops with a controller paused, or in the middle of a run, puts that controller back when it starts again. It puts a paused one back on PC time. For a run, it puts the controller back on PC time and deletes the snapshot the run took, without restoring it: what the run wrote stays in the controller. Until a controller is back, the engine holds it back. It serves the rest of Echo, and it tries the held one again every 30 seconds.

A held controller is named, with why, under the engine's Echo SDK line in `logicly status`, under the agent in `logicly agent list`, and as a `held back` line in the agent's row in Settings > Engines. Every command on it is refused `echo_held`, with the same reason. The one exception is `logicly echo remove`. A held controller usually comes back by itself within a minute. If Echo cannot start it (Echo says it `unexpectedly stopped during startup`), the line is red and the controller will not come back by itself:

- Power-cycle the controller in Echo's dashboard. The engine sees it at its next try.
- Or remove it with `logicly echo remove` and make it again. The engine then forgets it, and deletes the snapshot a run of it took.

A run over several controllers is put back one controller at a time. Only a controller Echo will not take back stays held.

## Remove a snapshot or controller

```sh
logicly echo snapshot delete echo Ready
logicly echo remove echo
```

Removing a controller deletes it, unregisters its target and removes its chassis if empty.
Active tests, simulations or downloads block removal.

[Every Echo option](CLI-echo) · [Run tests](Run-tests)
