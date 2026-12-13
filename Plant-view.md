# Plant view

The Plant view draws your harness's [layouts](Plant-layouts) in Plan and 3D: still when idle, and live while a test run or session plays. Lamps and pairs overlay PLC state directly on parts and devices.

![The mixing tank and bottling conveyor in Plan, with their equipment in the sidebar](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/process-plan.png)

## Open it

Select **Plant** in the activity rail to open the project's full-width `~plant` tab beside your routines. Plant is available for Logix projects.

## Cameras

| Camera | View                                            | Controls                                                 |
| ------ | ----------------------------------------------- | -------------------------------------------------------- |
| Plan   | Straight down, line's long axis across the view | Drag to pan, wheel to zoom (touch: 1 finger pan, 2 zoom) |
| 3D     | Perspective from above one corner               | Drag to orbit, right-drag to pan, wheel to zoom          |

Plan opens first and frames the whole plant automatically (and whenever layouts change). Click **Fit plant** to reframe at any time.

![A mixing tank and bottling conveyor in 3D with level, flow, pressure and temperature readings](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/process-3d.png)

## What is drawn

Each part and device is drawn directly from the physics world's geometry (stock or [workspace-defined](Define-your-own-parts)):

- **Carrying parts:** Drawn by `look` (`belt` with drive drum, `rollers`, `chains`, or plain bed), with legs, guides, end walls, exit gates, and side-feed plates. Panels draw as cabinets.
- **Actuators & loops:** Moving bodies (stop plates, lift chains, turntable decks, elevator carriers) animate to their world poses each tick; cycling bodies draw inside a frame bounding their loop.
- **Sensors & controls:** Photo-eye beams and zones draw where cast; position switches and elevator proxes draw as lit cylinders when active; control devices (`motor`, `valve`, `button`, `relay`, `interface`, `stack_light`, etc.) draw as status markers beside their part (or on a panel's face).
- **Process equipment & pipes:** Tanks render as translucent shells with rising, color-blended liquid columns; pumps, control valves, heat exchangers, headers, sources, drains, fillers, and dumpers show distinct silhouettes and fault/active states; routed 3D pipes color by live fluid and show flow direction collars while flowing. Process transmitters display live numeric callout badges (`%`, `L/min`, `kPa`, `C`) in both Plan and 3D.
- **Fallen items:** Items that leave the line without an exit stay drawn in red where they fell (up to the latest 64; cleared on Reset, stop, or the next case).

## What plays

The view animates the newest active test run, or the newest active session if no run is in flight. Items interpolate one tick behind so they never render where the world did not place them; when paused or stalled, motion stops cleanly.

Key header statuses:

| Status / badge                             | Meaning                                                                                   |
| ------------------------------------------ | ----------------------------------------------------------------------------------------- |
| `Still`                                    | Idle: plant at rest, lamps and pairs unread                                               |
| `Run` / `Session`                          | Active run case or session and its current clock                                          |
| **N fell**                                 | Items fell off the line without an exit (hover for count)                                 |
| **No layout** / **Did not read**           | Harness has no layouts, or a layout has check findings (fix with `logicly harness check`) |
| **Stale** / **Not drawn** / **N unplaced** | Live stream broke, world draw failed, or layout changed mid-run (hover badge for details) |

## Sessions

Below the header, the session bar starts and drives a [session](Plant-models#play-the-plant-in-a-session) (hidden while a test run plays).

![The session bar of a session in lockstep at 4x, with Pause, Reset and Stop](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-session.png)

- **Start:** Pick a target (or one per controller in a system). On Echo, choose **Free-run** (wall clock, default) or **Lockstep**, and **Start state** or **As found**. Non-Echo emulators run on the wall clock **As found**. (**Start** requires at least one model in the harness; use `logicly session` without models.)
- **Playback controls:** Lockstep shows **Speed** (`0.25x` to `8x`, showing **Reached Nx** if the plant cannot keep up), **Pause** / **Resume**, **Reset**, and **Stop**. Free-run shows **Wall clock**, **Reset** (when started from an Echo start state), and **Stop**. Leaving the tab leaves the session running.
- **Record (lockstep from start state only):** Click **Record** to capture the segment as a draft test spec under your first spec root, and **Stop recording** (or **Reset** / **Stop**) to write it. Because the bar cannot add `mark` assertions, recordings made from the UI alone badge **Expects nothing**: send `logicly session send <id> mark <name>` (with tags watched) while recording, or edit `expect` steps into the draft afterwards. If writing fails, the bar shows the `logicly session draft` command to recover it. See [Record a session into a spec](Plant-models#record-a-session-into-a-spec).

  ![The session bar recording from the start state, with Recording and Stop recording](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-recording.png)

- **Status & history:** Wall-clock controller stalls show **Not answering** or **Not running** (see [wall-clock limits](Python-model-reference#restarts)); faults and refusals appear beneath the bar. Click the history icon at the bar's end to view segments and open [Replay](Results-and-history#replay-a-trace).

## Outliner

Select **Plant** on the activity rail to open the `~plant` tab and its object tree in the left sidebar. Choose another sidebar view to keep the drawing open beside it. Select **Plant** again to return to the tree or fold it. **Alt+[** toggles the sidebar. On narrow screens the sidebar starts folded. In a split view, the tree follows the active drawing. Each drawing keeps its search, filters and collapsed branches.

- Expand a layout to see its parts. Devices and resting items sit under their part. Unattached and fallen items appear below the parts. Use the arrow keys to move between rows and open or close branches.
- Search by name, kind, state, or wired PLC tag, and filter with status chips (**Jammed**, **Faulted**, **Parted**, **Forced**, **Items**).
- Row and canvas clicks sync selection and open the object's card. Double-click a row or click **Focus** to frame it smoothly in Plan or 3D without resetting your viewing angle. Press **Escape** to return focus to the row or drawing that opened the card.
- During a session, hover over a row or focus it with the keyboard to show buttons to spawn an item, toggle a jam or device override, or remove an item.

## Direct plant controls

During any layout-backed session, manipulate items, parts, and devices directly without writing custom `@action` methods:

- **Select | Spawn:** Switch to **Spawn** in the header and click any carrying part to drop an item at that spot (with a ghost preview; press `Escape` to return to **Select**). **Clear items** removes all items from the line.
- **Context menu & Selection Card:** Right-click any part, device, or item (or use its Selection Card) for **Spawn here**, **Clear items**, **Remove**, **Jam / Unjam**, simulator-side boolean overrides (**Dead**, **Stuck**, **Fault**, **Press**, **Trip**, **Air off**, **Not ready**, **No feedback**, **Allow**), and simulator-side analog **Force / Release** inputs on process equipment and transmitters (for example forcing `V_WATER.command_pct` or `LT_MIX.value`).
- **Outliner readouts:** Process tanks, valves, pumps, and transmitters display live numeric readouts beside their Outliner rows.
- **Simulator-only boundary:** Manual overrides stay simulator-side (never writing PLC output tags), display a **Manual** badge, and clear on **Release**, **Reset**, or **Stop**.
- Every direct control runs as a `plant` step, so lockstep recordings draft your interactive spawns, jams, and overrides directly into the generated test spec.

![The water valve with a manual command of 15% while the PLC command remains at 80%](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/process-analog-force.png)

## Actions

Under the session bar, buttons trigger model [`@action`](Plant-models#actions) methods and harness `fragments` during an active session (hidden during test runs; disabled while idle, starting, or resetting).

- Actions with no parameters run immediately; small discrete ranges offer one-click choices; multi-field actions open a small parameter form. Hover a button to read its docstring.
- Actions apply on the next controller tick (lockstep) or next poll tick (wall clock) and are recorded in order. To run actions inside specs, use [`do`](Test-spec-reference#run-an-action).

## Colours

Parts follow the active drawing theme (**Settings > Appearance**):

- **Lit:** running motor/conveyor or actuator extended at rest (**busy** colour while stroking).
- **Amber:** blocked photo-eye beam, or a **Parted** pair where plant truth and PLC belief disagree (`Items 2|2`).
- **Red:** jammed part or fallen item.
- **Lamps & pairs:** Show each state's label and tone (or **Unread** if its tag failed to read). Crowded labels thin automatically until you zoom in. A layout with no model draws still and does not read lamp/pair tags.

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
