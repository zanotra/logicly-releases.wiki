# Viewer tour

The viewer is where you read the project, review edits and operate tests.
An editor, AI agent or Python script changes the project files. The viewer refreshes as those files change.

![Logicly viewer showing the project tree, ladder and Inspector](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/ladder.png)

## Find your way around

| Area           | Use it to                                                                   |
| -------------- | --------------------------------------------------------------------------- |
| Breadcrumbs    | Switch workspace or project                                                 |
| Navigation     | Open Ladder, Tags, the workspace or Runs                                    |
| Project panel  | Browse the controller structure, files, Git changes and findings            |
| Main area      | Read routines, tag references, definitions and files                        |
| Inspector      | Read a selection, manage pins and watch tags                                |
| Header actions | Search, verify, export, convert, select a target and go online              |
| Status bar     | Read project revision, Git baseline, findings, engine state, holds and arms |

Hover over an icon to see its action name.
Use **Project tree** and **Inspector** to show or hide those panels.
Drag their dividers to resize them.

## Read a routine

Open a routine in the project tree.
Ladder routines draw as rungs. Structured-text routines show source text.
Other routine formats remain available as files but are not drawn as ladder.

The ladder toolbar provides:

- **Descriptions:** show tag descriptions.
- **Rung comments:** show comments above rungs.
- **Zoom out**, **Zoom in**, and the percentage button to reset to 100%.
- **Changes:** compare the routine with the current baseline.

Select a rung or instruction to fill the Inspector.
Right-click it for pinning, cross-references, watch actions, copying and annotation.

## Keep several views open

Routines, a scope's tags and tag-reference views open in tabs.
Switch tabs without losing your place.

Right-click a tab for **Close**, **Close Others**, **Close All** or **Close Tabs to the Right**.
Choose **Split Below** or **Split Right** to compare two views.
Drag tabs to reorder them or move them between panes.
Use **Move to Other Pane** from the tab menu when split.

Drag the divider to resize panes. A narrow window stacks panes vertically.
The Inspector follows the active routine view.

## Share exactly what you are reading

Use **Copy link** on a rung, or copy the page URL.
A recipient needs access to the same daemon and workspace.

Use **Copy as context** in the Inspector to paste the selection into a chat.
For a marked-up picture, choose **Annotate** from the rung menu.
Draw with the pen, rectangle or arrow, then copy or save the PNG.
Annotations are not saved in the project. Save the image before closing the annotation view.

**Next:** [Browse a project](Browse-a-project) · [Review changes](Review-changes) · [Settings and shortcuts](Settings-and-shortcuts)
