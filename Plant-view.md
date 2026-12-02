# Plant view

The Plant view draws the harness's [layouts](Plant-layouts): every part, device and item, still when nothing plays, and moving as a run or a sim plays.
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

## What plays

The line beside the cameras says what the drawing shows:

| It says                   | Meaning                                                                                             |
| ------------------------- | --------------------------------------------------------------------------------------------------- |
| `Still`                   | Nothing plays: the plant at rest, lamps and pairs unread                                            |
| `Run <id> <case> 3.2 s`   | A run in flight: its case and the case's clock                                                      |
| `Sim <id> 3.2 s`          | A sim playing, and its clock                                                                        |
| **Stale** badge           | The stream broke and is dialled again; hover it for why. The drawing holds still                    |
| **Unknown** badge         | The runs or sims did not list, so what plays is not known; hover it for why                         |
| **2 frames unread** badge | A model's frame is of another version or shape; hover it for which and why. That model is not drawn |

The newest run in flight is drawn, else the newest sim playing.
An item moves between the places two ticks put it, one tick behind, so it never shows anywhere a frame did not put it.
When no tick comes, nothing moves: a held or paused controller looks held.

| It shows                | Meaning                                                                                      |
| ----------------------- | -------------------------------------------------------------------------------------------- |
| **No layout**           | The harness names no layouts                                                                 |
| **Did not read**        | A layout has findings, each with its line; fix them as `logicly harness check` reports them  |
| **Not refreshed** badge | The layouts did not read again; the last drawing stays, and hover says why                   |
| **3 unplaced** badge    | A frame names a part or item kind its layout lacks: the layout changed since the run started |

## Actions

Under the head, the view has a button for each [action](Plant-models#actions) the harness's models declare: a jam, the air lost, an item taken off by hand.

- The buttons act on the sim that plays, from its first tick. While a run plays, or nothing does, they are disabled.
- An action with no parameter runs when you press it.
- One whose only parameter takes a few values, such as a station from 1 to 8, offers those values; press one to run it.
- Any other asks for its parameters in a small form; **Run** runs it once each field holds a value of its type.
- Hover a button for what the action does, from its model's docstring.
- A refused action says why under the buttons, such as a station out of range. It goes once its sim stops.
- An action with a parameter of a type this viewer does not know, from a newer daemon, is disabled, and a line under the buttons says **Cannot run** it and why.
- With no models, or where scripting is not prepared or the models did not load, there are no buttons. A card then says **Wiring and actions unknown**, and why.

A sim runs on the wall clock, so an action lands at the tick after the press. Sessions, in a later release, run actions in lockstep with the controller.
To run an action in a test, use a spec's [`do` step](Test-spec-reference#run-an-action).

## Colours

Parts are drawn in the drawing theme's colours (Settings, Appearance).
A running part or motor is lit, a blocked eye is amber, a jammed part is red, and items are blocks of their size.
A lamp shows its state's word in its tone, or its name while nothing plays.
A pair shows its truth and the PLC's belief, `Items 2|2`, and says **Parted** in amber where they differ.
A lamp or pair whose tag did not read says **Unread**.
In Plan each part's name is drawn at its middle, under the lamps and pairs.

A harness with a layout and no model draws the plant still.
Its lamps and pairs are checked by `logicly test validate` and never read, since only a model's tick reads them.

## The card

Click a part, device or item to open its card; click empty space, **Close** or press Escape to close it.

| Row          | Shows                                                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------- |
| Head         | Its name, its kind, the part it is on and, in a harness of several controllers, the one that runs it |
| State        | What the latest frame says of it: Moving, Running, At 2355 mm                                        |
| Wired        | Each signal, its tag, the tag's value at the tick, and whose value it is: **PLC** or **Model**       |
| Lamps, pairs | Each lamp's and pair's word on it                                                                    |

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

A model's line, not the drawing, sets how big a plant can be:

- A model's frame holds at most 64 KiB. A line of belts with an eye every metre fills it at about 1,150 devices and 460 items.
- At that size the plant library's tick takes close to 100 ms, nearly a whole tick. A larger plant is several models, each with its own layout.

The drawing holds a frame under 33 ms with room to spare up to about 256 such belts, 5,000 devices and 2,000 items, on the slower of the two GPU machines it was measured on. It reaches the limit at 512 belts.
The limit is the browser's main thread, not the GPU, so a faster graphics card does not raise it.
