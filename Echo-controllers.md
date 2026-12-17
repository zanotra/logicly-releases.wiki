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
went wrong with the emulator itself, a red badge says what, in place of the mode: **Not started**
(Echo could not start it), **Closed** (its emulator has exited, which Echo lists as closed outside
it) or **Not removed** (Echo could not remove it).
A **Closed** controller answers nothing until its emulator starts again: **Turn on** in its
target's menu, or `logicly echo start`, turns it off and back on. Its target's card says **Closed**
too, as does the header while that target is selected.
A test run or an Echo command that reaches for one is refused `emulator_exited`, saying so and
naming `logicly echo start`. A run that loses its emulator [stops there](Run-tests#time-and-cleanup)
and does not start it again.
A **Not started** controller answers nothing either, and its target's card and the header say
**Not started**. Check it in Echo. Where Echo lists it as on, nothing here turns it:
`logicly echo start` finds it on and changes nothing, `logicly echo stop` is refused because it
answers nothing, and its menu shows **Turn off** and **Key switch** disabled. Where Echo lists it
as off, **Turn on** or `logicly echo start` asks Echo to start it.

Load a matching [simulation project](Simulation-projects), then put the controller into Run mode.

## Save a starting state

```sh
logicly echo snapshot save echo Ready
logicly echo snapshot list echo
logicly echo snapshot restore echo Ready
```

A snapshot includes logic, tag data, time and execution state.
Saving and restoring restart the controller. Saving while paused is refused.
If Echo reports that it saved the snapshot without returning its ID, check the
snapshot in the Echo dashboard. Several snapshots can share a name. A run stops
before restoring a snapshot it cannot identify and leaves it for you to check.
Even in this case, the engine waits up to 30 seconds for the restarted controller
to answer before run cleanup. If it times out, the report includes both problems.
If you already cancelled, check the engine log for a restart timeout. It names
the target address, slot and operation.
Restore returns its clock to PC time. Use Echo's dashboard to restore a snapshot of several controllers.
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

Open **Clock** in the workbench status bar for controller time and the **Pause clock**, **Step** and **Resume clock** controls. In a narrow window, open **More status** first. A lock beside **Clock stepped** means a test run or Lockstep session owns the clock. Open it to see the owner and why manual changes are disabled.
A session in lockstep steps the controller with the models, and its own `pause`, `resume` and `speed` move the clock. A session on the wall clock leaves the clock, power, key and snapshots to you. See [Play the plant in a session](Plant-models#play-the-plant-in-a-session).

## Turn a controller off and on, or turn its key

In the **Targets** view, open an Echo target's menu (**More**) and choose **Turn off** or
**Turn on**, or **Key switch > Run**, **Program** or **Remote**. The card of a controller that is
off says **Off**, and the card of one whose emulator has exited says **Closed**. Either is offered
**Turn on**, and its **Key switch** is disabled until it is on. The header says the card's word
beside the selected target.

```sh
logicly echo stop echo
logicly echo start echo
logicly echo key echo program
logicly echo key echo remote
```

`logicly echo start` returns once the controller answers. Even a brief stop can bring back
older tag values. For example, a counter can return to the value it had at the previous
startup. Read the values you need after the first scan.
Echo can lose the program of a controller left off for minutes. If it starts in Remote Program
and no tag reads, restore a snapshot or download the project again.

In a stepped test, even a single power cycle can bring back the tag values from the start of
the case. For both commands and tests, restart time cannot tell you which values survived.
See [A plant across a restart](Test-spec-reference#a-plant-across-a-restart).

With the key in **Run** or **Program** the
controller stays in that mode: mode changes and downloads are refused until the key is back in
**Remote**, which keeps the mode the key left it in.

Turning off and the key switch are refused while the controller is paused: resume it first. The key
switch is refused while the controller is off. A test run or a session in lockstep holds all three,
and the menu disables them, the card naming the holder; a spec turns the key or power-cycles the
controller with its own `mode` and `power` steps.

## When Echo is busy

Two engines on the same box can reach the same controller under different target names.
If one is still saving, restoring or changing the controller, a competing command can report
`controller_busy`. Listing, creating or removing controllers needs the whole box free.
A case refused before it takes the controller's clock leaves that clock alone.
Wait for the operation to finish before trying again.

Once a case has the clock, its steps can wait up to two minutes for a busy box
or controller. Listing controllers between steps can delay the case briefly.
Cancelling the case stops the wait.

Cancelling a case before cleanup still restores its starting snapshot. If you
cancel while Echo is restoring, or Echo takes more than a minute to confirm
the result, logicly asks Echo to cancel the restore. After 15 more seconds
without a result, it asks Echo to abort. Echo can still apply the snapshot.
Check the case report for the outcome and controller mode. If the outcome is
unknown, wait for confirmation in the agent log before relying on the program.

At the end of a case, the engine waits up to two minutes in total for Echo to
restore the controllers and return their clocks. Cancelling the case limits the
remaining wait to 90 seconds. If the case reports that the engine is still
waiting, cleanup continues in the background. The engine waits for any work Echo
already accepted, including clock changes during a power cycle. If the connection
drops during a download step on this engine, it waits for Studio to finish
before restoring the controller and deleting the run snapshot. Check the agent
log for a refused restore. Only one engine on the box can download to the controller
at a time. While the restore is pending, writing to that controller, removing it
or deleting its snapshots can report `controller_busy`, even through another
target name. Retry once the restore finishes.

If you stop a run during startup or a session during **Reset**, Echo may still
finish returning the controller to PC time. The same engine skips that step
during cleanup unless a restore, pause or another case changes the clock again.
This also applies when another target name reaches the same controller.
Stopping while Echo checks whether the controller is paused leaves the clock
alone. The engine can also retry a failed snapshot deletion without resetting it.

If you cancel a resume, Echo may still finish it. Once Echo confirms the controller
is running, the agent clears the recorded pause. Check the agent log for a refused
time update. The controller can run on its own time even when Echo could not set PC time.

When you stop the agent, it waits up to 20 seconds for pending work,
including clock returns for cases that took no snapshot.

## After the Echo engine restarts

An engine that stops with a controller paused, or in the middle of a run, puts that controller back when it starts again. It puts a paused one back on PC time. For a run, it puts the controller back on PC time and deletes the snapshot the run took, without restoring it: what the run wrote stays in the controller. Until a controller is back, the engine holds it back. It serves the rest of Echo, and it tries the held one again every 30 seconds.

Cleanup deletes a run snapshot only when its name and Echo ID match the record.
A new snapshot with the same name stays on the box. If the engine stopped before it
could record the ID, or the record predates that check, the engine logs why it
left the snapshot. Check the named snapshot in Echo before deleting it yourself.

An agent that loses its link mid-run holds back the affected controllers and reconnects while it ends the run in the background. Other controllers remain available.

A held controller is named, with why, under the engine's Echo SDK line in `logicly status`, under the agent in `logicly agent list`, and as a `held back` line in the agent's row in Settings > Engines. Every command on it is refused `echo_held`, with the same reason. The one exception is `logicly echo remove`. A held controller usually comes back by itself within a minute. If Echo cannot start it (Echo says it `unexpectedly stopped during startup`), the line is red and the controller will not come back by itself:

- Power-cycle the controller in Echo's dashboard. The engine sees it at its next try.
- Or [remove it](#remove-a-snapshot-or-controller) and make it again. If a run left a snapshot, check the names before using `--with-snapshots`. The engine forgets the removed controller.

A run over several controllers is put back one controller at a time. Only a controller Echo will not take back stays held.

## Remove a snapshot or controller

```sh
logicly echo snapshot delete echo Ready
logicly echo remove echo
```

Removing a controller deletes it, unregisters its target, drops the target's pairing with it and removes its chassis if empty. Echo gives each controller it makes a new serial, and `echo create` pairs the name with the one it made, so a controller removed and made again under its name takes writes with nothing to re-pair.
Active tests, sessions or downloads block removal.

If the controller has snapshots, `echo remove` lists their names and leaves everything in place.
Use `logicly echo remove echo --with-snapshots` only if you want to delete every snapshot of this controller.
If a snapshot also holds another controller, removal stops before deleting anything, even with this flag.
Deleting that snapshot explicitly with `echo snapshot delete` deletes it for **all** its controllers.
If two controllers report the same serial or Echo cannot identify every snapshot's controllers, removal also stops.
When Echo reports no serial for the controller, removal requires an empty snapshot list on the box.
If a snapshot deletion fails, the controller stays registered. The error names any snapshots already deleted.
After cancellation or a timeout, `outcome_unknown` means Echo may still delete the named snapshot
or controller. Check the box before retrying. The report includes snapshots already deleted.
If only chassis removal is unconfirmed, the controller is already gone and its target is unregistered.
Use `logicly echo list` on the same box to see whether the chassis remains.
If unregistering the target fails, the error still reports any snapshots deleted
and what happened to the chassis. Remove the stale entry with `logicly target remove Line1`.

### Clean up after a controller is gone

A snapshot name stays taken across the Echo box. Recreating a controller under the same name
gives it a different serial, so the old snapshot belongs to the earlier controller.
List orphan snapshots and delete one by its name without a registered target.

```sh
logicly echo snapshot list --orphans
logicly echo snapshot delete --orphan Ready
```

The list names the engine it used. Pass that name to `--via` on both commands to select the
same box, for example `--via local` for the daemon's own engine or `--via studio` for the
agent named `studio`. Deletion requires `--via` whenever any agent is enrolled, even offline.

Listing stops if Echo omits a serial. Deletion checks the box again and refuses if any saved serial still
belongs to a controller there, even one powered off or missing from your workspace.
If several snapshots have the same name, resolve the duplicate in Echo's dashboard first.

[Every Echo option](CLI-echo) · [Run tests](Run-tests)
