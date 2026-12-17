# Viewer tour

The viewer is where you read the project, review edits and operate tests.
An editor, AI agent or Python script changes the project files. The viewer refreshes as those files change.

![Logicly viewer showing the project tree, ladder and Inspector](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/ladder.png)

## Find your way around

| Area           | Use it to                                                                             |
| -------------- | ------------------------------------------------------------------------------------- |
| Breadcrumbs    | Switch workspace or project, add a project, or replace or remove this one             |
| Activity rail  | Open a side panel view, the Review or Standard page, or Help and Settings at its foot |
| Side panel     | Browse the project's structure, files and tests, and work with targets                |
| Main area      | Read routines, tag references, definitions and files                                  |
| Inspector      | Read a selection, manage pins and watch tags                                          |
| Header actions | Search, verify, implode, convert, select a target and go online                       |
| Help           | Open the guide, shortcuts, changelog or an issue; restart; **About**                  |
| Settings       | Change the ladder's look, engines, HTTPS, Python, updates and notifications           |
| Status bar     | Read project revision, Git baseline, findings, engine state, holds and arms           |

Hover any icon for its label. In narrow windows, **Verify**, **Implode**, and **Convert revision** move under **More actions** (`...`). **Help** (`?`) sits beside **Settings** and provides **Restart** (see [Desktop app](Desktop-app#start-and-stop); browser restarts are refused while runs, holds, arms, or jobs are active) and **About Logicly** (with **Copy details** for issue reports).

## Status bar

The status bar stays on one line. When space runs out, choose **More status** at the right edge to show the remaining controls above the bar. A warning triangle beside the arrow means that a hidden group needs attention. Press Escape to close the open panel and return to its control.

- The project name opens the workspace, project revision and server connection. In a very narrow window during a controller hold, select the connection dot.
- The branch opens the change count, comparison and [baseline picker](Review-changes#choose-what-to-compare).
- The load icon opens the target's recorded revision and **Correlate**. **Load differs** means the project has changed since that load.
- **Clock** opens Echo time, the name of any run or session controlling it, and the available clock controls.
- The server icon opens the engine connection for the selected target.
- The finding count opens [Review](Review-changes). The count covers project validation. A check mark beside zero means project validation found no issues. Plant layouts and test specs show their own findings beside the file path.

The bar gives priority to **Disarm**, connection problems and stale project data. The header groups line health and controller mode beside the plug.

**No workspace selected** means the current page has no active workspace. The workspace list can still contain projects.

## The activity rail

The left rail opens side-panel views (**Project**, **Files**, **Tests**, **Targets**) and full tabs (**Review**, **Standard**). On Logix projects, [**Plant**](Plant-view) opens the drawing in a tab and its object tree in the left sidebar. Press an open side-panel icon or `Alt+[` to fold the panel, and use **Inspector** (`Alt+]`) to toggle the right panel.

| Icon    | Badge                                             |
| ------- | ------------------------------------------------- |
| Review  | Finding count                                     |
| Tests   | `…` while a run is active, else last-run failures |
| Targets | `!` while a target in this workspace is armed     |

If a project tree cannot be watched or read, the **Project** panel shows **Not watched**, **Tree will not read**, or **Unread** with the reason beside it.

## Read a routine

Click a routine in the project tree to open it. While reading a routine, a single click lets you browse the tree without switching tabs. Double-click a different routine or press `Enter` to open it.
Ladder routines draw as rungs. Structured-text routines show source text.
After an edit, the viewer reuses unchanged rung drawings and refreshes values and change marks.
If one rung needs more width, the whole routine redraws to keep the rails aligned.
If a refresh fails, the last drawing stays visible in read-only mode with the reason. Baseline rungs you opened stay visible too. Live values resume after a successful refresh.
A link to a baseline rung keeps that rung open until you leave the link.
A rung wider than the pane wraps onto more rows, and so does a branch wider than a row. Each path that breaks ends its row on a lettered flag, and picks up on the next row at the flag with the same letter.
Other routine formats remain available as files but are not drawn as ladder.

The end of the routine's tab bar provides:

- The zoom percentage, shown when the routine is not at 100%. Click it to pick another zoom.
- **Descriptions:** show tag descriptions.
- **Rung comments:** show comments above rungs.
- **Changes:** compare the routine with the current baseline. Hover it for the routine's counts.
- **Text:** show a ladder routine as its file's text instead of rungs. With Changes on, the text shows the comparison. Switching keeps the rung you were reading.

Zoom the ladder with `Ctrl` and the mouse wheel, or pinch on a trackpad, over the drawing.

Select a rung, branch or instruction to fill the Inspector.
To select a whole branch, click its wire or the space between its paths. A click on an instruction inside it selects the instruction.
Right-click it for pinning, cross-references, watch actions, copying and annotation.

To select several rungs of a routine, `Ctrl`+click (`Cmd`+click on a Mac) each one, or `Shift`+click to select every rung from the last one you clicked. `Shift+Up` and `Shift+Down` do the same from the keyboard.
The address then names the set, such as `MainProgram/Main:3,5,9-11`, and the Inspector lists its rungs.
Right-click any rung of the set to pin, copy or link all of it. Pinning a set adds one pin per rung, with your note on the first.
Double-click a call of an add-on instruction for its properties: every parameter, what the call passes and the value held. Expand a structure passed for an InOut to see its members. Double-click a definition in the project tree for the same properties, read as one of its calls.

## Keep several views open

Routines, tags, data types, modules, AOIs, files, and docked desktop [terminals](Desktop-app#terminal) open in tabs. Overflow tabs collect in the menu at the end of the strip (the active tab stays visible).

- Right-click a tab to close, **Split Below**, **Split Right**, or **Move to Pane** (any pane can split further; narrow side-by-side panes stack vertically).
- Drag tabs to reorder, move between panes, or drop onto a pane edge to split. Drag dividers to resize panes. The Inspector follows the active routine view.

## Share exactly what you are reading

Use **Copy link** on a rung, or copy the page URL.
A recipient needs access to the same daemon and workspace.

On a wide screen, the ladder inspector starts closed until there is a selection, a pin, a watch or a list error. Use **Inspector** to open or close it yourself.

Online, select a single-operand instruction to see the tag’s reading labelled **Value** beside its name when the project gives a read address for that exact tag. The value is independent of rung power. Selecting a member never substitutes the whole structure’s value.

To pin or watch a tag, point at its row or focus its name in **Selection**. Touch screens show both actions directly. **Pin element** saves the instruction instead.

The Pins list appears when it has entries. **Watch a tag** remains available when the watch list is empty. Open **More** in Selection to choose **Add note** or **Annotate**. During annotation, open **Annotating** to turn it off. The note goes with the selection when you pin or copy it. Returning to a selection with a draft opens the note automatically.

Use **Copy as context** to paste the selection into a chat. The pin button names the selection, such as **Pin rung** or **Pin element**, and saves it for the agent.
A draft stays with the selected instruction, rung or set while you switch between tabs in the same project. The draft follows the selection while its rung text still matches. Pin it before leaving the project or reloading the viewer.

If a pin is unconfirmed, the inspector keeps the draft and leads with the reason. For a set of rungs, the closed disclosure shows the exact unconfirmed address. The pin button becomes **Check Pins**. Choose it to read the list without writing. To retry the write, open **More**. If you see **Pins unread**, choose **Check Pins** again. A matching pin may predate this attempt, so check for duplicates before retrying.

For several rungs, pinning stops at the first unconfirmed response. Expand **Pin 1 of 2 unconfirmed**, for example, to see each rung address and whether the write was confirmed, unconfirmed or never attempted. With the same selection open, **More** then **Pin remaining rungs** skips confirmed rungs. A new note goes on the first remaining rung.

For a marked-up picture, choose **Annotate** from the rung menu.
Draw with the pen, rectangle or arrow, then copy or save the PNG.
Annotations are not saved in the project. Save the image before closing the annotation view.

**Next:** [Browse a project](Browse-a-project) · [Review changes](Review-changes) · [Settings and shortcuts](Settings-and-shortcuts)
