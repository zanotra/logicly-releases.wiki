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

## The activity rail

The left rail opens side-panel views (**Project**, **Files**, **Tests**, **Targets**) and full tabs (**Review**, **Standard**). On Logix projects, [**Plant**](Plant-view) opens the drawing in a tab and its object tree in the left sidebar. Press an open side-panel icon or `Alt+[` to fold the panel, and use **Inspector** (`Alt+]`) to toggle the right panel.

| Icon    | Badge                                             |
| ------- | ------------------------------------------------- |
| Review  | Finding count                                     |
| Tests   | `…` while a run is active, else last-run failures |
| Targets | `!` while a target in this workspace is armed     |

If a project tree cannot be watched or read, the **Project** panel shows **Not watched**, **Tree will not read**, or **Unread** with the reason beside it.

## Read a routine

Open a routine in the project tree.
Ladder routines draw as rungs. Structured-text routines show source text.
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
Double-click a call of an add-on instruction for its properties: every parameter, what the call passes and the value held.

## Keep several views open

Routines, tags, data types, modules, AOIs, files, and docked desktop [terminals](Desktop-app#terminal) open in tabs. Overflow tabs collect in the menu at the end of the strip (the active tab stays visible).

- Right-click a tab to close, **Split Below**, **Split Right**, or **Move to Pane** (any pane can split further; narrow side-by-side panes stack vertically).
- Drag tabs to reorder, move between panes, or drop onto a pane edge to split. Drag dividers to resize panes. The Inspector follows the active routine view.

## Share exactly what you are reading

Use **Copy link** on a rung, or copy the page URL.
A recipient needs access to the same daemon and workspace.

Use **Copy as context** in the Inspector to paste the selection into a chat.
For a marked-up picture, choose **Annotate** from the rung menu.
Draw with the pen, rectangle or arrow, then copy or save the PNG.
Annotations are not saved in the project. Save the image before closing the annotation view.

**Next:** [Browse a project](Browse-a-project) · [Review changes](Review-changes) · [Settings and shortcuts](Settings-and-shortcuts)
