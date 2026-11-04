# Connect a target

A **target** is a saved name for a controller or emulator address.
Register it once, then use its name in the viewer, commands and Python scripts.

## Register and probe

Open the workspace's **Targets** page and choose **Register a target**.
Enter a name, address and controller slot. Enter **Via** if a Windows engine owns the connection.
An Echo controller may name two engines, separated by a comma: the one with Echo and the one with
Studio.

Terminal equivalent:

```sh
logicly target add echo 192.0.2.10 --slot 0 --via studio
logicly target probe echo
```

Replace `192.0.2.10` with the controller's reachable address and `studio` with your enrolled engine name.
For the local engine, omit `--via` entirely.

Repeat `--via` to name more than one engine, in order. Tag reads, writes and arms go through the
first. A download or a mode change goes through the first that has Studio. Echo's clock, its
snapshots and test runs go through the first that has Echo. This lets one Echo controller be loaded
from the Studio machine and run from the Echo machine:

```sh
logicly target add echo 192.0.2.10 --via echo-box --via studio
```

Only an emulator may name more than one engine. Arming a hardware target that names two is
refused.

Probe reports:

| Field    | What to check                                                               |
| -------- | --------------------------------------------------------------------------- |
| Identity | Product name, serial number and firmware match the intended controller      |
| Class    | `emulator` or `hardware`, determined from the controller's reply            |
| Mode     | `run`, `program`, `test`, `faulted` or `unknown`                            |
| Pairing  | This target name still identifies the controller first seen under that name |

In the viewer, the **Targets** view probes each target it can reach as it opens, and **Probe** in a target's menu asks again.
The first probe pairs the name with the controller. A later identity mismatch blocks writes.
Read the refusal and confirm the replacement controller before changing the named pairing entry.
Changing firmware alone does not change the pairing.

## Choose a target

Select **Target** in the project header before going online.
In commands, use `--target echo`. If exactly one target is registered, most commands choose it automatically.
With several targets, name one explicitly.

```sh
logicly target list
logicly target mode --target echo
```

Reading mode needs only tag connectivity. Changing mode needs Studio support and passes the hardware write gate:

```sh
logicly target mode --target echo --set program
logicly target mode --target echo --set run
```

## An engine on another release

The **Engine** column says **Version mismatch** when a Windows engine runs another release than the server; nothing is routed to it until it matches.
Where it can take an update from the server, the cell offers **Update to** the server's release.
Confirm, and the engine fetches that release from the server, installs it and restarts; the cell shows it offered, downloading, installing and reconnecting, then the release it is on, or why it failed.
An engine busy with a run, an arm or a Studio operation is offered the update once it is free.
An engine on a release from before this offer existed says to upgrade it on its box with `logicly upgrade`.
**Settings > Engines** offers and follows the same update.

## Change or remove a registration

Run `target add` again with the same name and all the intended settings to replace its entry.
It reports the old entry. Include any `--via` you still need.

```sh
logicly target remove echo
```

Removal disconnects the saved name, not the controller itself.
Use [Echo operations](Echo-controllers) to delete an Echo controller.

**Next:** [Live tags](Live-tags) · [Hardware writes](Hardware-writes) · [All target options](CLI-target)
