# Settings and shortcuts

Open **Settings** from the header, or from the activity rail's foot on a project's pages. **Help** beside it links here, to the [keyboard shortcuts](#keyboard-shortcuts).

![Appearance settings with a live ladder preview](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/settings.png)

## Settings sections

| Section    | Use it for                                                                                                                  |
| ---------- | --------------------------------------------------------------------------------------------------------------------------- |
| General    | Alerts for long jobs started here, the release and its updates; in the desktop app also login, the window and network reach |
| Appearance | Ladder theme, color overrides, fonts, text sizes, display defaults, the trees' icon set and the project lists               |
| Engines    | Local engine, enrolled Windows engines, capability status and updating an engine to the server's release                    |
| HTTPS      | Current certificate, daemon CA download and custom certificate                                                              |
| Agents     | Whether Logicly's instructions are installed for your user's coding agents, and installing them                             |

**General** also shows **Scripting** with **Repair** when scripting is not ready.
Completion alerts and the desktop app's settings apply to this browser or app; the rest apply to everyone using the server.

## Appearance

Select a dark or light preset and inspect the preview before continuing.
The presets include Logicly, High Contrast, Gruvbox, Nord, Catppuccin Mocha and Solarized variants.
Expand **Colour overrides** to customize individual colors or reset overrides.

Choose an installed ladder font and text sizes for tags, comments, descriptions, instructions, values and rung numbers.
Sizes are pixels at 100% ladder zoom. The preview includes a change, a finding and live values so you can check each state.

Display settings choose heavier energized strokes and the default visibility of descriptions.
The routine's tab bar can change those views per tab.
Ladder zoom belongs to this browser, not the shared server theme.

**Icons** chooses the icon set of the project and file trees:

- **Built-in** draws line icons in the text's color.
- **Material** colors each kind of row: a yellow ladder for a ladder routine, other icons for structured text, function block and SFC routines, tasks by what starts them, programs, the controller and its handlers, motion groups, axes and coordinate systems, add-on instructions, data types, buses, modules and tags. Files and folders take the [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme)'s icons, matched by name and extension as in VS Code: `uv.lock`, `.gitignore` and a `.github` folder each have their own. The folders of an exploded export, such as `Programs` and `Routines`, take folders that match the project tree.

![The project tree in the Material icon set](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tree-icons.png)

**Projects** has **Show derived projects**, on by default: the simulations, copies and generated trees the list of workspaces and the project menu show beside the source projects.
Turn it off to list the source projects alone. The list of workspaces sets it with **Sources** and **All** beside **Add a workspace**, and the project menu of a workspace that has derived projects with **Show derived projects**.
A hidden project still opens by name and is still checked. See [List the projects](Workspaces-and-projects#list-the-projects).

## Keyboard shortcuts

| Key                           | Action                                            | Where                                   |
| ----------------------------- | ------------------------------------------------- | --------------------------------------- |
| `Ctrl+K` or `Cmd+K`           | Open search                                       | Project view                            |
| `Alt+[`                       | Show or hide the side panel                       | Outside editable text                   |
| `Alt+]`                       | Show or hide Inspector                            | Outside editable text                   |
| ``Ctrl+` ``                   | Show or hide the terminal                         | Desktop app, anywhere                   |
| `Tab`, `Shift+Tab`            | Move between controls                             | Anywhere                                |
| `Up`, `Down`                  | Previous or next rung                             | Ladder focused                          |
| `Shift+Up`, `Shift+Down`      | Grow or shrink the selected rungs by one          | Ladder focused                          |
| `Left`, `Right`               | Move between a rung, its branches and elements    | Ladder focused                          |
| `Page Up`, `Page Down`        | Move by a visible page of rungs                   | Ladder focused                          |
| `Home`, `End`                 | First or last rung                                | Ladder focused                          |
| `Ctrl+E`                      | Open the focused element's first declared operand | Ladder element focused                  |
| `Menu` or `Shift+F10`         | Open context menu                                 | Focused rung, element or supported item |
| `]`, then `c`                 | Next change                                       | Ladder focused, Changes on              |
| `[`, then `c`                 | Previous change                                   | Ladder focused, Changes on              |
| `]`, then `f`                 | Next finding, into the next routine               | Ladder focused                          |
| `[`, then `f`                 | Previous finding                                  | Ladder focused                          |
| `Ctrl` + mouse wheel          | Zoom the ladder                                   | Over the drawing                        |
| `Ctrl` + click, `Cmd` + click | Add a rung to the selection, or take it out       | Over the drawing                        |
| `Shift` + click               | Select every rung from the last one clicked       | Over the drawing                        |
| `Space`                       | Play or pause the replay                          | Replay's scrubber focused               |
| `Left`, `Right`               | Previous or next tick                             | Replay's scrubber focused               |
| `Shift+Left`, `Shift+Right`   | Previous or next step, or where one failed        | Replay's scrubber focused               |
| `Home`, `End`                 | First or last tick                                | Replay's scrubber focused               |
| `Escape`                      | Close an open menu or dialog                      | Menu/dialog                             |
| `Escape`                      | Leave Settings, or a section on a narrow window   | Settings                                |
| `Left`, `Right`               | Previous or next tab                              | Tab focused                             |
| `Home`, `End`                 | First or last tab                                 | Tab focused                             |
| `Delete`                      | Close the tab                                     | Tab focused                             |

On macOS, Alt is Option. Panel shortcuts use the physical bracket keys.
Ctrl+` is Ctrl on macOS too, and works from inside a terminal. A terminal's own copy and paste keys are in [Desktop app](Desktop-app#terminal).
The tree also supports arrow-key navigation and Enter to open an item.
Middle-click a view tab to close it. Its context menu offers splitting, moving and bulk close actions.

## Notifications

In **General**, enable **Tell me when a long job finishes**, then grant browser permission if requested.
Alerts cover verifications, runs, imports and downloads started in that window.
Click an alert to open its result.
Desktop alerts use the operating system's notification settings; browser alerts need a secure origin.

[Viewer tour](Viewer-tour) · [Network access](Network-access)
