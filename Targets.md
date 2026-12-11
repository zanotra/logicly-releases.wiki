# Connect a target

A **target** is a saved name for a controller or emulator address.
Register it once, then use its name in the viewer, commands and Python scripts.

## Register and probe

Open the workspace's **Targets** page and choose **Register a target**.
Enter a name, address and controller slot. Under **Via**, tick the Windows engines that own the
connection, or none for this server's own engine. Each engine is marked with what its machine has:
**Echo**, **Studio**, or **Not enrolled** for a name this server does not know. Ticks keep their
order, a new one after the rest, and the lines under the field say which engine each kind of work
goes through. An Echo controller may tick two engines: the one with Echo and the one with Studio.

Terminal equivalent:

```sh
logicly target add echo 192.0.2.10 --slot 0 --via studio
logicly target probe echo
```

Replace `192.0.2.10` with the controller's reachable address and `studio` with your enrolled engine name.
For the local engine, omit `--via` entirely.

Registering a target writes it to `.logicly/targets.json`, which the team shares through Git.
An Echo controller made with **New Echo controller** or `logicly echo create` is registered on this machine alone, in `.logicly/state/targets.json`, unless it is created with `--shared`. Registering one of those again moves it to `.logicly/targets.json`. See [Target register](Files-and-configuration#target-register).

Repeat `--via` to name more than one engine, in order. Tag reads, writes and arms go through the
first. A download, a mode change and **Correlate** go through the first that has Studio. Echo's
clock, its snapshots and test runs go through the first that has Echo. Where none listed can, the
refusal names a connected engine that can and the `logicly target add` that lists it. This lets one Echo controller be loaded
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
The viewer names what answered by the emulator Echo runs it as (for example
`CompactLogix 5380 Emulator`), or else by the controller's product name, beside its serial and
firmware revision.
The first probe pairs the name with the controller. A later identity mismatch blocks writes.
Confirm the controller that answers is the one you mean, then run `logicly target repair <name>` in
a terminal and type the target name. Changing firmware alone does not change the pairing.
`logicly echo create` pairs the name with the Echo controller it makes, and `logicly echo remove`
drops the pairing with the one it deletes, so an Echo controller removed and made again under its
name needs no re-pair.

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

A target a run, a session or the daemon's own operation holds says so on its card, naming the
holder. Its menu then disables what that hold refuses: **Download…** under any hold, and **Set to
Run…**, **Set to Program…**, **Turn off** and **Key switch** under a test run or a session in
lockstep. A session on the wall clock leaves those to you. See
[Play the plant in a session](Plant-models#play-the-plant-in-a-session).

## An engine on another release

The **Engine** column says **Version mismatch** when a Windows engine runs another release than the server; nothing is routed to it until it matches.
Where it can take an update from the server, the cell offers **Update to** the server's release.
Confirm, and the engine fetches that release from the server, installs it and restarts; the cell shows it offered, downloading, installing and reconnecting, then the release it is on, or why it failed.
An engine busy with a run, an arm or a Studio operation is offered the update once it is free; until then the button's tip names each thing to end first and since when.
An engine on a release from before this offer existed says to upgrade it on its box with `logicly upgrade --version <the server's release>`, then `logicly agent install`.
**Settings > Engines** offers and follows the same update.

## Change or remove a registration

In the viewer, choose **Edit…** in a target's menu. The name stays fixed; change the address,
slot, engines or description, then **Save and probe**. Saving ends any arm on the target and
restarts its live views. A tab working against the target keeps it, unless the address or slot
changed, which makes it another controller.

![Editing Line1, with the echo and studio engines ticked under Via](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/target-edit.png)

A download, a mode change or **Correlate** that no engine the target lists can do says so before
it is asked, and offers **Edit target** with a connected engine that can already ticked after the
others.

In a terminal, run `target add` again with the same name and all the intended settings to replace
its entry. It reports the old entry. Include any `--via` you still need.

```sh
logicly target remove echo
```

Removal disconnects the saved name, not the controller itself.
Use [Echo operations](Echo-controllers) to delete an Echo controller.

**Next:** [Live tags](Live-tags) · [Hardware writes](Hardware-writes) · [All target options](CLI-target)
