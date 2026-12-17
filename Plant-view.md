# Plant view

The Plant view draws your harness's [layouts](Plant-layouts) in Plan and 3D: still when idle, and live while a test run or session plays. Lamps and pairs overlay PLC state directly on parts and devices.

![The mixing tank and bottling conveyor in Plan, with their equipment in the sidebar](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/process-plan.png)

## Open it

Select **Plant** in the activity rail to open the project's full-width `~plant` tab beside your routines. Plant is available for Logix projects.

The equipment panel folds by default when Plant opens without models or layouts or when you compare Plant with a recorded session. An explicit panel choice takes priority. Select **Plant** again or press `Alt+[` to show it. Register warnings keep the panel visible.

When **Set up Plant** appears, use the model and layout guides to configure the harness in `logicly.yaml`.

- A [model](Plant-models) supplies the simulated behaviour. You can start a session without a drawing.
- A [layout](Plant-layouts) draws equipment in Plan and 3D. You can inspect the layout without a model. Lamps and pairs show readings only when a run, session or replay supplies them.

**No layout** means the harness has no drawing. A drawing is optional, but every layout listed by the harness must load before **Start**. If **Could not read plant layouts** appears, follow the linked file and line when available. The file view lists current layout findings and highlights the selected line. For recognised YAML errors, Plant and the file view suggest what to check. Expand **Parser message** for the exact diagnostic. For other errors, check the reported line and the lines above it. Fix the file and run `logicly harness check` before starting a session.

## Cameras

| Camera | View                                            | Controls                                                 |
| ------ | ----------------------------------------------- | -------------------------------------------------------- |
| Plan   | Straight down, line's long axis across the view | Drag to pan, wheel to zoom (touch: 1 finger pan, 2 zoom) |
| 3D     | Perspective from above one corner               | Drag to orbit, right-drag to pan, wheel to zoom          |

Plan opens first and frames the whole plant automatically (and whenever layouts change). Click **Fit** to reframe at any time.

![A mixing tank and bottling conveyor in 3D with level, flow, pressure and temperature readings](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/process-3d.png)

## What is drawn

The Plant view draws only layouts. A Python model can run without one, but it cannot draw
its own shapes. To show custom equipment, [define a part](Define-your-own-parts) and place
it in a [layout](Plant-layouts).

The physics world supplies the geometry for each part and device.

- **Carrying parts:** Drawn by `look` (`belt` with drive drum, `rollers`, `chains`, or plain bed), with legs, guides, end walls, exit gates, and side-feed plates. An end cut at an angle draws along the side it feeds. Panels draw as cabinets.
- **Actuators & loops:** Moving bodies (stop plates, lift chains, turntable decks, elevator carriers) animate to their world poses each tick; cycling bodies draw inside a frame bounding their loop.
- **Sensors & controls:** Photo-eye beams and zones draw where cast; position switches and elevator proxes draw as lit cylinders when active; control devices (`motor`, `valve`, `button`, `relay`, `interface`, `stack_light`, etc.) draw as status markers beside their part (or on a panel's face).
- **Process equipment & pipes:** Tanks render as translucent shells with rising, color-blended liquid columns; pumps, control valves, heat exchangers, headers, sources, drains, fillers, and dumpers show distinct silhouettes and fault/active states; routed 3D pipes color by live fluid and show flow direction collars while flowing. Process transmitters display live numeric callout badges (`%`, `L/min`, `kPa`, `°C`) in both Plan and 3D.
- **Fallen items:** Items that leave the line without an exit stay drawn in red where they fell (up to the latest 64; cleared on Reset, stop, or the next case).

Plan labels parts and points to control devices and sensors with their symbols and names. Plan turns a horizontal line only if a quarter turn makes it at least 50% larger.
In split view, fitted plans centre the equipment at the same height when both panes have room. Sparse plans enlarge device labels and symbols without changing the equipment layout.

The 3D view fits the equipment to the window. Use **Fit** to reframe the live plant. Turn on **Names** to identify equipment in 3D during a session or replay. Turn it off to keep just the readings, status labels and selected name. In Plan, labels stay clear of belts, devices, tanks and pumps where space allows. Readings from instruments on the same part form a column. It leaves room for nearby inlet bends where possible. Longer pipe runs can pass under labels. A nearby override label slides aside to keep the column in place where possible. Selecting equipment highlights its label in place when there is room. Crowded labels can slide or stack. Lines connect displaced names to their equipment. Zoom in to separate crowded labels. With reduced motion enabled, **Focus** jumps directly to the equipment. Above 400 control devices and sensors, the drawing names selected devices and those with status labels.
Select a forced valve to see its command and position together in the drawing. For example, **Forced command 15%** beside **80% open** distinguishes the command from the measured valve position. The selected tree row can shorten the label to **Forced** or **Forced · Pending**. Readings stay visible when you point to a row or select it. Search by a condition such as **Not ready**, **Stopped with run on** or **Stuck** to find affected equipment.
Enter 0 to 100 for a valve, pump or heater percentage. A simulated transmitter can take any finite number, including readings outside its scale. Invalid entries stay editable. **Force** and the **Run** button in action forms stay disabled until their fields are valid.

A motor can be stopped while its PLC run command remains on. A lamp wired to that command, even on another part in the same layout, shows **Run tag** or **Recorded run tag** with the command value (**On** or **Off**) and a dot in the configured colour. When you select a motor, the drawing omits a matching run lamp if its name, motion and direct PLC command agree with the inspector. A different name, warning or mismatch stays visible. In a preview, wired signals show **No reading**. The inspector shows the wired command and its source. Other lamps show **Tag** or **Recorded tag**. The inspector and tree mark a forced fault in red and other simulation overrides in amber.

Selection details sit below the drawing. The left side identifies the equipment. The right side shows the reading source (**Live**, **Last known** or **Recorded**) with the state when available. For each wired signal, read across **Signal**, **Tag**, **Value** and **Source**. The live controls affect only the simulator.
Each switch keeps its own row. After a force or release, the next action for that signal takes keyboard focus if you stayed on the row. For a held switch, choose **Release** followed by the signal name, such as **Release not ready**. This returns control to the model or PLC. The signal may stay on. On an unforced button, **Force press off** forces it off.

Process readings keep their own labels.

In Plan and 3D, an outline follows your selection so the equipment keeps its operating colour. Selecting a labelled part or device also brings its name forward.

## What plays

The view animates the newest active test run, or the newest active session if no run is in flight. Items interpolate one tick behind so they never render where the world did not place them; when paused or stalled, motion stops cleanly.

After a run or session reconnects, **Stale** clears when the stream resumes. The drawing waits for a complete tick before showing positions, even if you join during **Reset**. Split views share that tick.

The status bar appears below the controls while a run or session plays, or when something needs attention. It disappears when the plant is idle and ready.

| Status / badge                             | Meaning                                                                                   |
| ------------------------------------------ | ----------------------------------------------------------------------------------------- |
| `Run` / `Session`                          | Active run case or session and its current clock                                          |
| **N fell**                                 | Items fell off the line without an exit (hover for count)                                 |
| **Stale** / **Not drawn** / **N unplaced** | Live stream broke, world draw failed, or layout changed mid-run (hover badge for details) |

## Sessions

Start a [session](Plant-models#play-the-plant-in-a-session) to try the plant by hand. Both modes let you change inputs and watch the PLC respond. For automated pass/fail checks, open **Tests**. [Tests with models](Plant-models#use-models-in-tests) require lockstep.

Choose an emulator in the workbench header. For a system, choose a different emulator for each controller in Plant, all reachable through one engine. Use Echo for all of them or for none of them. Even in Free-run, all Echo controllers must use the same Echo engine. **Start** stays disabled while Plant checks the harness, models and targets. If anything is missing, the reason appears below the controls. The viewer requires at least one model. For a session without models, use `logicly session`.

For a single emulator, **Load differs** means the project differs from the last recorded download. Open it to compare revisions before **Start** or during the session. During a session, the toolbar shows just the warning shield when the main status row already shows **Load differs** for the same target and project. Open the shield for the session’s load details. If you select another target or the warning moves into **More status**, the toolbar shows the full label. **Review download** opens the existing confirmation dialog before a session. Starting a session always uses the program on the emulator. Stop the session before downloading changes. **No load recorded** means the running program is unknown.

The status line starts with the session state, such as **Running** or **Paused**. **Simulation** (**Sim** in smaller panes) follows model ticks. **Wall** estimates elapsed time from the session start using the browser clock. It spans resets and can be inaccurate if the browser and server clocks differ. Open **More session controls**, then **Lockstep** or **Free-run**, for the starting state, local start time and wall time. During a pause, wall time keeps advancing while simulation time holds. Open **Clock** in the workbench status bar to inspect Echo time. **Pause clock** and **Resume clock** stay disabled while the session holds the clock.

In Lockstep, press **Shift+Space** in Plant or its equipment tree to pause or resume the session. In a replay, the same shortcut plays or pauses the recording. Text fields and lists keep their own keys. **Session details** lists the Lockstep shortcut and links to the session and recording guides.

During single-segment replay, choose **Recorded** at the end of the tab strip for the target, local start time and session ID. When replay is closed, the button reads **Session details**. For multiple segments, open **Session details** above the list. For a single recorded segment that ended normally, **Stopped** appears there as the segment outcome.

Choose **Recent sessions** beside **Start** when idle, or under **More session controls** during a session. It shows the current or last session first, followed by up to nine others, newest first. Open an older one to inspect its recording while the current simulation continues.

A failed equipment command names the action and its target. Look below the selected equipment’s controls, or under the drawing if you selected something else. Check the reported state before trying again.

The status shows simulation time, labelled **Sim** in compact panes. **Actual speed** appears when the simulation runs faster or slower than requested. The speed picker reads **Speed** until the requested rate is known. During a session, **More session controls** groups camera settings, model actions and the session clock. It also offers **Speed** and shortcuts in Lockstep. In **Recent sessions**, **In Plant** identifies the session in the drawing even while the journal catches up.

On Echo, **Start state** stays disabled until the harness declares one. **As found** uses the current controller state. Before **Start**, open **Session setup** to choose the clock and starting state and check recording prerequisites. The setup button shows both choices, for example **Lockstep · Start state**. Expand **Passed checks** to see the prerequisites already met. Missing or uncertain checks stay visible. **Start state declared** checks the project configuration. **Start state recorded on target** checks the snapshot on the selected emulator. A dashed indicator means the check could not establish its state. With Echo and a declared start state, **Choose Lockstep from start state** selects both settings without starting a session. A green check on the setup button means you can start, then choose **Record**.

During a session, choose **More session controls** > **Record setup** to see what is missing. Expand **Missing or outdated?** for recording instructions. Stop the session before recording a new start state. The setup checklist stays available after Stop. Recording a start state runs the reset and replaces the named snapshot.

A draft needs at least one step the spec can keep. Run an action or a fragment during the segment. Elapsed time alone does not create a draft.

During recording, **Record** changes to a highlighted **Stop recording** button. Open **More session controls** to see the draft path. **Recording** stays in the status bar when you switch to Review. Select the session link to return to its controls in Plant. Open **More status** if the link is out of view. Other sessions open on their own session pages. The viewer checks after Record, Stop recording and Reset. While a session holds a controller, it also checks every three seconds for changes from other clients. **Recording unknown** means the check failed. Until the session list is available, each link opens its own session page. Check Plant before assuming recording has ended.

**Stop recording** leaves the session running. During recording, **Stop session** asks for confirmation before ending the session and attempting to save the draft. Check the result and path before leaving. When signals are forced or the drawing is waiting for a reading, **Stop session** asks before clearing any simulation overrides. The confirmation stays open as overrides change and updates what stopping will clear. Cancel to keep the session running.

The recording toolbar groups **Watch**, **Mark** and the latest result beside **Stop recording** when space allows. Choose **Watch** to open **Watch tags**. Until you confirm a list, **Mark** is disabled and **Shift+M** opens the picker.

1. Search by name or description and select the tags to check. For an unlisted address, type it and press Enter or select **As typed**.
2. Check the tag count on **Watch**, then choose it to replace the session’s watch list. Editing the selection alone leaves the list unchanged. After a complete comparison, choose **Edit tags** to change the selection. **Watch again** replaces the list and reads the values again for comparison.
3. Close **Watch tags**, change a plant input and wait for the controller to respond. Choose **Mark** or press **Shift+M** in Plant or its equipment tree. Marking a value just set by the reset may only check the setup. Open **Watch** for the full answer, including any read errors. Another client can change the watch list between marks. For a known scalar BOOL, the viewer shows a numeric 0 or 1 beside its Boolean meaning. The draft keeps the value as read.

When readings change, **Watch tags** shows the mark time and Watch baseline above the values. It compares each readable number or Boolean with the last **Watch** from this view in the same recording and segment. An unchanged value may be intentional. It does not show whether the controller responded. The draft still records that value.

The result appears beside **Mark**. Unsent edits do not change what Mark reads. If another client has set a watch list, use **Watch** here to confirm the tags you want before marking. If the list is empty, the draft gets only a note.

For terminal commands with the current session ID, open **Use the CLI**. Replace `TAG_NAME` with a tag to watch.

Choose **Open draft** to check the saved `expect` steps and any comments about omitted values. A mark uses the tags watched by the session at that moment. A mark with no readable values adds no check. **No expect steps recorded** means the recorder wrote no direct `expect` steps. The file page checks the current spec, including its fragments. If it says **No expect steps**, add an `expect` step or record again with a mark to check a controller value automatically.

**Speed** under **More session controls** sets the requested simulation time per second of wall time.
Open **More session controls** and choose **Reset** to check which state it restores and whether it ends a recording. Confirm **Reset session** to proceed, or **Cancel** to stay in the same segment. Reset keeps your tag selections in the open Plant view. When you record again, answers from an earlier recording are labelled.

Every layout listed by the harness must load before **Start**. If a refresh fails, the equipment tree says **Last valid layout**. The drawing keeps that layout. Check the file and line in the diagnostic,
fix the layout and run `logicly harness check`. **Start** stays disabled until the layout loads again.

On Echo, open **Session setup** from the button showing the clock and starting state. Choose **Start state** to restore the recorded snapshot or **As found** to use the current controller state. If a download or snapshot change invalidates the start state, record it again or choose **As found**. When a paused Echo clock blocks **Free-run**, choose **Resume clock** to resume that emulator or **Use Lockstep** to change modes. Both leave the session waiting for **Start**. Other emulators use **Free-run** and **As found**.

![The session bar of a session in lockstep at 4x, with Pause, More session controls and Stop session](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-session.png)

- **Free-run** is the default. The PLC runs in real time so you can use an HMI or SCADA. **Reset** is available on Echo if you started from a recorded start state.
- **Lockstep** advances the PLC and plant together. **Pause**, **Resume**, **Reset** and **Speed** let you inspect a sequence at 0.25x to 8x.
- **Stop session** ends the session. Leaving the tab keeps it running. During automated test runs, the spec controls playback and Plant hides the session controls.
- **Record** is available in Lockstep from the start state. **Watch** and **Mark** appear while recording. It includes the current segment from its beginning. **Stop recording**, **Reset** or **Stop session** writes the draft under the first spec root. If saving fails, use the `logicly session draft` command shown in Plant. See [Record a session into a spec](Plant-models#record-a-session-into-a-spec).

  ![The session bar recording from the start state with Stop recording highlighted](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-recording.png)

- **Status & history:** Wall-clock controller stalls show **Not answering** or **Not running** (see [wall-clock limits](Python-model-reference#restarts)); session faults appear beneath the bar. Click **Recent sessions** after **Start** or **Stop session** to view segments and open [Replay](Results-and-history#replay-a-trace).

## Outliner

Select **Plant** on the activity rail to open the `~plant` tab and its object tree in the left sidebar. Choose another sidebar view to keep the drawing open beside it. Select **Plant** again to return to the tree or fold it. **Alt+[** toggles the sidebar. On narrow screens the sidebar starts folded. In a split view, the tree follows the active drawing. Each drawing keeps its search, filters and collapsed branches.

- Expand a layout to see its parts. Devices and resting items sit under their part. Unattached and fallen items appear below the parts. Use the arrow keys to move between rows and open or close branches.
- Search by name, kind, state, or wired PLC tag. Open **Filter objects** beside search to select **Jammed**, **Faulted**, **Parted**, **Forced** or **Items**. The button counts active filters. **Clear filters** keeps your search.
- Row and canvas clicks sync selection and open the object's card. Double-click a row or click **Focus** to frame it smoothly in Plan or 3D without resetting your viewing angle. Press **Escape** to return focus to the row or drawing that opened the card.
- During a session, focus a row for inline controls. Select it to open the equipment card. Wider trees also show actions on hover. Narrow trees put the controls below the reading. A closed lock identifies a **Force** button and an open lock identifies **Release**.
- The tree shows the latest reading or state, such as **Not blocked**. With no reading the state stays blank and the inspector says **No reading**.
- Choose **Show only** beside **Forced equipment** to isolate devices with simulated forces. **Show all** restores the tree. If you already had a search or filter, **Back** restores it. The header turns red and shows a fault count when a force holds a fault. After the last release, the tree restores your previous search and filters automatically. The selected equipment stays open. A force that also describes a current fault appears once in red. Use **Force** and **Release** in the open card. The tree keeps those buttons for other devices and for every row in search or filter results. **Force dead** holds a simulated sensor output off. A refused force names the signal and where to check its source. In the inspector, you can retry with Enter if focus stayed on that action. In a split view, the tree names the pane it follows.

## Direct plant controls

During any layout-backed session, manipulate items, parts, and devices directly without writing custom `@action` methods:

- **Select | Spawn:** During a session, open **Item tools** at the bottom of the drawing for **Select**, **Spawn** and **Clear all items**. When folded, it still names the item being spawned. Switch to **Spawn** and click any carrying part to drop an item at that spot (with a ghost preview; press `Escape` to return to **Select**). **Clear all items** asks for confirmation before removing every item on the simulated line. Choose **Cancel** to keep them.
- Right-click a part, device or item to see its actions. You can spawn items, clear a part or remove a single item. Use **Force jam** to block a belt and **Release jam** to return control to its source. On motors, try **Force not ready** or **Force no feedback**. The selection card also offers numeric overrides for process equipment and transmitters.
- **Valve position and command.** When you force a valve command, its row shows the PLC request when available, the forced value and the actual position together. A **Forced** command of **15%** replaces the PLC request in the simulator. **PLC requests 80%** still shows the controller output. A paused valve stays in place until simulation advances.
- In a split view, a single wired reading can sit beside the override controls. Choose **Edit overrides** to force a signal, change a command or inspect priority and release details. Close it to keep only active overrides, pending reasons and release controls in view. Each active force sits beside its own **Release** button. **Force open** holds the binary Open signal on. A percentage command takes priority, so a forced Open or Open off waits until no source sets a percentage. The reason stays beside the pending signal. **Release open** removes only the binary override. A stuck valve cannot follow the percentage command.
- **Draft and release.** Type a value and press **Enter** or **Force** to apply it. **Escape** discards an unsent draft first. If the simulator refuses a value, the draft stays editable. A held switch names the simulated state, such as **Forced ready**. For a held switch, choose **Edit overrides** to see which source takes over after release. For a number, hover over **Release** to see that source.
- **Outliner readouts:** Process tanks, valves, pumps, and transmitters display live numeric readouts beside their Outliner rows.
- **Simulation only.** The card explains the scope before the first force. Forcing a signal changes the simulation and leaves PLC outputs unchanged. **Release** clears one force. **Reset** and **Stop session** clear all forces.
- Every direct control runs as a `plant` step, so lockstep recordings draft your interactive spawns, jams, and overrides directly into the generated test spec.

![The water valve with a forced command of 15% while the PLC command remains at 80%](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/process-analog-force.png)

## Actions

During a session, open **Actions** beside the playback controls to run a model [`@action`](Plant-models#actions) or a harness fragment. The menu appears only when the session has actions or fragments. It waits for the session to finish starting or resetting.

- Each model action shows its description. Actions with no parameters run immediately. For other actions, choose a value or fill in the form.
- Actions apply on the next controller tick (lockstep) or next poll tick (wall clock) and are recorded in order. To run actions inside specs, use [`do`](Test-spec-reference#run-an-action).

## Colours

Parts follow the active drawing theme (**Settings > Appearance**):

- **Lit:** running motor/conveyor or actuator extended at rest (**busy** colour while stroking).
- **Amber:** blocked photo-eye beam, or a **Parted** pair where plant truth and PLC belief disagree (`Parted 2|1`).
- **Red:** jammed part or fallen item.
- **Lamps & pairs:** Show each state's label and tone (or **Unread** if its tag failed to read). Live and replayed readings keep all 64 integer bits, so a pair that differs by one still shows **Parted**. Crowded labels thin automatically until you zoom in. A layout with no model draws still and does not read lamp/pair tags.

## The card

Click any part, device, or item to inspect it (click empty space, **Close**, or `Escape` to dismiss):

| Row          | Shows                                                                                                            |
| ------------ | ---------------------------------------------------------------------------------------------------------------- |
| Head         | Name, kind, host part, and controller (in multi-controller systems)                                              |
| State        | Live state (`Moving`, `Running`, position in mm, fallen info, or actuator `Out`/`Back`/`Moving`)                 |
| Wired        | Each wired signal, its tag, current value, and owner (**PLC** = controller read; **Model** = acknowledged write) |
| Lamps, pairs | Active lamp and pair readings on that object                                                                     |

Note: wired tag values share a 64 KiB per-tick transport budget with lamps and pairs; values beyond that limit show **Not carried**.

## Keyboard and screen readers

Every part, device, and item is mirrored in a single-Tab-stop accessible list: navigate with Arrow keys, `Home`, and `End`, press `Enter` to open its card, and `Escape` to return.

## How big a plant

Practical limits are governed by the physics world and browser main thread:

- **Physics:** ~512 moving items step comfortably (~60 ms/tick); several thousand items exceed a 100 ms tick budget.
- **Rendering:** stays smooth (<33 ms/frame) up to roughly 256 belts, 5,000 devices, and 2,000 items (main-thread bound, not GPU bound).

[Plant layouts](Plant-layouts) · [Plant models](Plant-models) · [Results and history](Results-and-history)
