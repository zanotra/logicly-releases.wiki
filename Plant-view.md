# Plant view

The Plant view draws the harness's [layouts](Plant-layouts): every part, device and item, still when nothing plays, and moving as a run or a session plays.
Lamps and pairs show what the PLC holds over the parts they are on.

![The stacking chain in Plan while a run plays, each station's status over it](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-run-plan.png)

## Open it

Select **Plant** in the activity rail to draw the plant in the side panel.
**Open in tab** at the panel's top right opens it as the project's `~plant` tab, beside a routine's ladder.
Each has a camera and a selection of its own.

The view is on a project whose vendor offers simulation, which is a Logix project.
On any other project the rail has no **Plant**, and its `~plant` address finds nothing.

## Cameras

| Camera | How it looks                                          | Mouse                                                      |
| ------ | ----------------------------------------------------- | ---------------------------------------------------------- |
| Plan   | Straight down, the line's long axis along the panel's | Drag to pan, wheel to zoom                                 |
| 3D     | In perspective, from above one corner                 | Drag to orbit, right-drag to pan, wheel to move in and out |

Plan opens first. Each camera frames the whole plant when it is picked and when the layouts change.
Resizing the panel keeps the camera where you put it, and frames one you have not moved again for the new size; **Fit plant** frames the whole plant again.
On a touch screen one finger pans and two zoom.

![The same run in 3D](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-run-3d.png)

## What is drawn

Each part and device is drawn as the line's world builds it, at the sizes its definition works out to, a stock kind's or one your workspace [defines](Define-your-own-parts):

- A surface is drawn by its `look`: `belt` as a bed with its drum at the end it carries to (one drum round a curve, on its last piece), `rollers` across the way it carries, `chains` as two strands along it, and a plain bed where it has none.
- A part's guides and end wall, and an exit's gate, are drawn where the world places them.
- Legs stand under a part whose surface carries along its path.
- A part with no path, such as a panel, is a cabinet, with the devices on it on its face.
- A body that goes round a loop, such as an elevator's carrier, is drawn inside a frame round the box it travels, and every such body of a part inside the one frame.
- A plate marks each side port a feed uses.
- An eye's beam or zone is drawn where the world casts it.
- A device the world builds nothing of is a small cylinder at its place, lit while its signal is on: a position switch an actuator names, which its stroke makes, or a prox on an elevator, beside the place on the loop where its carrier passing makes it.
- A control device (a motor, valve, horn, beacon, button, relay, pressure switch, interface or stack light) is drawn as its marker, since the world builds none.
- A device's marker stands where the layout puts it: at its `at_mm`, beside its part on its `side`, the left where it gives none, as the world stands a device; on a part with a loop, such as an elevator, beside where the carrier is at its `at_mm` round the loop; on a panel, out from its face. None stands under the floor or inside its part.

## What plays

The line beside the cameras says what the drawing shows:

| It says                   | Meaning                                                                                            |
| ------------------------- | -------------------------------------------------------------------------------------------------- |
| `Still`                   | Nothing plays: the plant at rest, lamps and pairs unread                                           |
| `Run <id> <case> 3.2 s`   | A run in flight: its case and the case's clock                                                     |
| `Session <id> 3.2 s`      | A session playing, and its clock                                                                   |
| **Stale** badge           | The stream broke and is dialled again; hover it for why. The drawing holds still                   |
| **Unknown** badge         | The runs or sessions did not list, so what plays is not known; hover it for why                    |
| **2 frames unread** badge | A model's frame or a world's poses did not read; hover it for which and why. That one is not drawn |
| **3 fell** badge          | Items left the world by no exit; hover it for how many are drawn                                   |

The newest run in flight is drawn, else the newest session playing.
Each item is drawn where the line's world has it after the tick's step, tipped or skewed as it lies, and so is each body the world moves, such as a stop's plate, a turntable's deck or an elevator's carrier.
An item moves between the places two ticks put it, one tick behind, so it never shows anywhere the world did not put it.
When no tick comes, nothing moves: a held or paused controller looks held.

An item that falls off the line stays drawn in red where it fell, with the latest 64 drawn and the badge counting all.
They go when the run's case ends, or the session's segment ends with a Reset or a stop.
A Reset places every item afresh, as a run's next case does.

| It shows                | Meaning                                                                                                                                                                                                                                                                                                                                                     |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **No layout**           | The harness names no layouts                                                                                                                                                                                                                                                                                                                                |
| **Did not read**        | A layout has findings, each with its line; fix them as `logicly harness check` reports them                                                                                                                                                                                                                                                                 |
| **Not refreshed** badge | The layouts did not read again; the last drawing stays, and hover says why                                                                                                                                                                                                                                                                                  |
| **Not drawn**           | A layout's world could not draw it, or this viewer cannot read its drawing; hover says why for each, and where none is drawn, why stands in place of the drawing. Its parts, devices and items are still listed, and the others are drawn. A failed draw is tried again only once the layout changes, or a minute later where it was not the layout's fault |
| **3 unplaced** badge    | A frame or a world names a layout or item kind the harness lacks, or moves a body the drawing has still or does not pose one it moves: the layout changed since the run started. A world built from the layout as it was before an edit is said so in one sentence                                                                                          |

## Sessions

Under the head, a bar starts a [session](Plant-models#play-the-plant-in-a-session) where nothing plays, and controls the one that plays.
While a run plays there is no bar.

![The session bar of a session in lockstep at 4x, with Pause, Reset and Stop](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-session.png)

- **Start** plays the harness's models on the target; pick it where the workspace registers several. In a system, pick a target for each controller; each starts on the target of its own name. With no models, **Start** is disabled; `logicly session` plays one without.
- On an Echo controller, choose **Start state** or **As found**. Any other emulator plays on the wall clock, and only **As found**.
- While it starts, while a Reset takes it back to the start state, and while it stops, the bar says **Starting**, **Resetting** or **Stopping**, and its controls wait. **Stopping**'s hint says what the stop waits for, such as Echo finishing a restore.
- In lockstep the bar has the speed, 0.25x to 8x, or the one asked where it is another, **Pause** or **Resume**, and **Reset**. Where the controller and the plant cannot keep the speed asked, **Reached 1.2x** beside it says the speed they keep. On the wall clock it says **Wall clock** and has only **Stop**.
- In lockstep from the start state, **Record** records the segment into a spec, as the prompt's `record` does, to the default path under the harness's first spec root, a later one in the segment beside it. While it records, the bar says **Recording**, its hint naming where the draft goes, and **Stop recording** ends it. Once a recording ends, by **Stop recording**, a Reset or a stop, the bar says where its draft went, or why it was not written and the command that writes it; after a stop the line stays beside **Start** until the next session starts, naming `logicly session draft` alone for a draft not written. Once that command has written it, the line says where it went within 5 seconds, beside **Start** or in the bar of a session still playing. The bar gives no mark, so a recording made from it alone is badged **Expects nothing**: watch tags and give `mark` from the prompt or `logicly session send <id> mark <name>` while it records, or add an `expect` to the draft. In a session started as found, **Record** is disabled; on the wall clock, as **Pause** and **Reset**, it is absent. See [Record a session into a spec](Plant-models#record-a-session-into-a-spec).

  ![The session bar recording from the start state, with Recording and Stop recording](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/plant-recording.png)

- A system's segment that began with nothing waiting for its links to come up says **Links unwaited**.
- On the wall clock a controller that stops answering says **Not answering:** and its name, and one that answers but does not run its logic **Not running:** and its name, until it answers and runs again, the models standing still; its hint says since when and why, or the mode it is in. A cause this viewer does not know says **Still:** and the name. See [the wall clock's limits](Python-model-reference#restarts).
- **Stop** ends the session. Leaving the view leaves it playing.
- The history icon at the bar's end opens the page of the session playing, or of the last one where none plays: its segments, each with how it ended, and a [replay](Results-and-history#replay-a-trace) of each from its trace.
- **Trace partial** says a segment's trace, once closed, lacks ticks or was not written; its hint says which segment and what it lacks.
- A step or control that does not come out ok, or a refusal, says why under the bar, as does a segment that went unrecorded.
- A session that faulted says why under the bar, naming the model that threw, and what its end left undone on a controller. Once it has ended, the bar says **Last faulted** with the same words, and what any last session's end left undone stays under it until the next start.

## Actions

Under the session bar, the view has a button for each [action](Plant-models#actions) the harness's models declare: a jam, the air lost, an item taken off by hand.
Beside them, **Fragments** has a button for each fragment in the harness's `fragments` folder, offered even where the layouts do not read.

- The buttons act on the session that plays, once it is ready, each a step it records in order. While a run plays, nothing does or the session starts or resets, they are disabled.
- An action with no parameter runs when you press it.
- One whose only parameter takes a few values, such as a station from 1 to 8, offers those values; press one to run it.
- Any other asks for its parameters in a small form; **Run** runs it once each field holds a value of its type.
- Hover a button for what the action does, from its model's docstring.
- A refused action says why under the buttons, such as a station out of range, and goes on saying it after the session ends, until another plays. One refused because the session was starting, resetting or stopping goes once it has ended.
- Where the `fragments` folder does not list, a line under the buttons says **Fragments unread** and why.
- An action with a parameter of a type this viewer does not know, from a newer daemon, is disabled, and a line under the buttons says **Cannot run** it and why.
- With no models, or where scripting is not prepared or the models did not load, there are no action buttons. A card then says **Wiring and actions unknown**, and why.

In lockstep an action lands on the controller's next tick; on the wall clock, at the tick after the press.
To run an action in a test, use a spec's [`do` step](Test-spec-reference#run-an-action).

## Colours

Parts are drawn in the drawing theme's colours (Settings, Appearance).
A running part or motor is lit, an eye's beam is amber while it sees an item, a jammed part is red, and items are blocks of their size.
What a valve strokes, such as a stop's plate or a lift's chains, is in the busy colour while it moves and lit at rest out; back, it is unlit. An item that fell is red.
A lamp shows its state's word in its tone, or its name while nothing plays.
A pair shows its truth and the PLC's belief, `Items 2|2`, and says **Parted** in amber where they differ.
A lamp or pair whose tag did not read says **Unread**.
Where two lamps' or pairs' words would cover each other, one stands a row higher; a crowd of more than four is thinned until you zoom in.
In Plan each part's name is drawn at its middle, under the lamps and pairs, and hidden where one of their words covers it.

A harness with a layout and no model draws the plant still.
Its lamps and pairs are checked by `logicly test validate` and never read, since only a model's tick reads them.

## The card

Click a part, device or item to open its card; click empty space, **Close** or press Escape to close it.

| Row          | Shows                                                                                                                                                                                                                                    |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Head         | Its name, its kind, the part it is on and, in a harness of several controllers, the one that runs it                                                                                                                                     |
| State        | What the latest tick says of it: Moving, Running, At 2355 mm along its part, Fell from CV203 at 12.3 s; a device with a valve Out, Back or Moving; a part with a valve, such as a turntable, its stroke's end after its word: Still, Out |
| Wired        | Each signal, its tag, the tag's value at the tick, and whose value it is: **PLC** or **Model**                                                                                                                                           |
| Lamps, pairs | Each lamp's and pair's word on it                                                                                                                                                                                                        |

A **PLC** value is what the controller held at the tick; a **Model** value is the model's last write the controller acknowledged.
Before a model's first write its value says **Not written yet**, and a write that failed says why.
A model writes every wired word on its first turn, so this lasts one tick.
A bit wired on a REAL says the REAL has no such bit.
A tick carries the wired words' values only up to 64 KiB with the lamps' and pairs'; past it each value says **Not carried**, with why.

## Keyboard and screen readers

Every part, device and item is also in a list a screen reader reads, with its state, its lamps and pairs and its wired values.
The list is one Tab stop: move through it with the arrow keys, Home and End, and press Enter to open an entry's card.
The card takes focus, and Escape closes it and returns to the list.

## How big a plant

A line's world, not the drawing, sets how big a plant can be:

- The world steps a tick of 512 moving items in about 60 ms; at 4,096 a tick takes several times the 100 ms a tick has.
- Items and moving parts reach the view from the world, not in a model's frame: the frame's 64 KiB bounds only its jams and the devices its model drives, never how many items a line has.

The drawing holds a frame under 33 ms with room to spare up to about 256 such belts, 5,000 devices and 2,000 items, on the slower of the two GPU machines it was measured on. It reaches the limit at 512 belts.
The limit is the browser's main thread, not the GPU, so a faster graphics card does not raise it.
