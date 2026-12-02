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

Hover over an icon to see its action name.
**Help** (the `?` button) sits beside **Settings**: at the activity rail's foot on a project's pages, and in the header elsewhere. Its menu opens the user guide, the keyboard shortcuts, the changelog and a new issue in your browser, checks for updates in **Settings > General**, restarts Logicly, and opens **About Logicly**. **Restart** asks first; in a browser the server stops and starts again and the tab reloads once it is back, and in the desktop app Logicly closes and opens again. Runs, holds, armed targets and jobs refuse a restart in a browser; the desktop app asks before ending them.
In a narrow window, **Verify**, **Implode** and **Convert revision** are under **More actions** (the `...` button).
The settings pages list their sections down the left. In a narrow window, **Settings** opens on that list, and each section's **Settings** link returns to it.

## The activity rail

The icons down the window's left edge each open one view of the side panel:
**Project**, **Files**, **Tests**, [**Plant**](Plant-view) and **Targets**.
**Tests** is on a project that runs tests, and **Plant** on one that simulates, which is a Logix project.
**Review** and **Standard**, between **Files** and **Tests**, open a page as a tab instead: the [Review page](Review-changes), and the [Standard page](Standards#see-standards-in-the-viewer), what a check holds the project to.
Press the open view's icon, or `Alt+[`, to hide the side panel; the rail stays.
An icon carries a count when its page or view has something to look at:

| Icon    | Count                                              |
| ------- | -------------------------------------------------- |
| Review  | Findings against the project                       |
| Tests   | `…` while a run goes, else the last run's failures |
| Targets | `!` while a target in this workspace is armed      |

While the project's tree does not read, the **Project** view's title says so in a word: **Not watched**, **Tree will not read** or **Unread**. The page beside it says why.

Use **Inspector** to show or hide the Inspector.
Drag the side panel's and the Inspector's dividers to resize them.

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

Routines, a scope's tags, tag references, data types, modules, add-on instruction definitions
and files open in tabs, and in the desktop app so do terminals dragged from the shelf (see
[Desktop app](Desktop-app#terminal)).
Switch tabs without losing your place.

Tabs narrow to fit their strip. When even narrowed tabs do not fit, the rest wait in the menu at
the strip's end, which shows how many it holds. Pick one there to bring it onto the strip in place
of the strip's last tab. The tab you are on always stays on the strip, and the arrow keys move
among the tabs the strip shows.

Right-click a tab for **Close**, **Close Others**, **Close All** or **Close Tabs to the Right**.
Choose **Split Below** or **Split Right** to open the view again in a new pane beside it.
Any pane splits again, as often as you need.
Drag tabs to reorder them or move them between panes. A tab dropped on the left half of another
goes before it, on the right half after it, and past the last tab at the strip's end.
Drag a tab to an edge of any pane's view to split that pane there.
Use **Move to Pane** from the tab menu to send a view to another pane.
A pane whose last tab closes or moves away gives its room to the pane beside it.

Drag a divider to resize the panes on either side of it.
Panes too narrow to sit side by side stack vertically.
The Inspector follows the active routine view.

## Share exactly what you are reading

Use **Copy link** on a rung, or copy the page URL.
A recipient needs access to the same daemon and workspace.

Use **Copy as context** in the Inspector to paste the selection into a chat.
For a marked-up picture, choose **Annotate** from the rung menu.
Draw with the pen, rectangle or arrow, then copy or save the PNG.
Annotations are not saved in the project. Save the image before closing the annotation view.

**Next:** [Browse a project](Browse-a-project) · [Review changes](Review-changes) · [Settings and shortcuts](Settings-and-shortcuts)
