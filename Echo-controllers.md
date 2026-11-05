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

Use **Start from** at the top of the project's **Tests** view, or `logicly test run ... --from Ready`, to run from a saved snapshot.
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

## Remove a snapshot or controller

```sh
logicly echo snapshot delete echo Ready
logicly echo remove echo
```

Removing a controller deletes it, unregisters its target and removes its chassis if empty.
Active tests, simulations or downloads block removal.

[Every Echo option](CLI-echo) · [Run tests](Run-tests)
