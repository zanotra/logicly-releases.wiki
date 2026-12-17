# Settings and shortcuts

Open **Settings** from the header, or from the activity rail's foot on a project's pages. Choose **Help** then **Keyboard shortcuts** for a quick reference in the viewer. **All shortcuts** opens the [full list](#keyboard-shortcuts).

Workbench follows your device’s reduced motion setting. Tab and panel markers appear in place, switches and arrows change position immediately, and panels open without sliding. A brief fade can still show which view opened.

The status bar reads **Global settings** while Settings is open. In **Engines**, unavailable or pending capabilities appear first. The SDK status names the affected operations. Open its details for the diagnostic.

**Back** returns to the page you left, including the selected tag scope. On a narrow window, **Escape** leaves the current section first.

In Search, choosing a page focuses its tab. A rung jump focuses the rung itself. **Escape** closes Search and returns focus to where you started.

![Appearance settings with a live ladder preview](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/settings.png)

## Settings sections

| Section    | Use it for                                                                                                                  |
| ---------- | --------------------------------------------------------------------------------------------------------------------------- |
| General    | Alerts for long jobs started here, the release and its updates; in the desktop app also login, the window and network reach |
| Appearance | Ladder theme, color overrides, fonts, text sizes, display defaults, the trees' icon set and the project lists               |
| Engines    | Local engine, enrolled Windows engines, capability status and updating an engine to the server's release                    |
| HTTPS      | Current certificate, daemon CA download and custom certificate                                                              |
| Agents     | Whether Logicly's instructions are installed for your user's coding agents, and installing them                             |

In **General**, switches save changes immediately. Enable automatic update checks before turning on **Install automatically**.

**General** shows **Scripting** with **Repair** when scripting is not ready. **Repair** uses the Python kit bundled with the installation and needs no download. To see the installation folder, expand **Location** in General or **Scripting** beside **Not prepared** in Tests.
Completion alerts and the desktop app's settings apply to this browser or app; the rest apply to everyone using the server.

## Appearance

Select a dark or light preset and inspect the sample ladder in **Preview** before continuing.
The presets include Logicly, High Contrast, Gruvbox, Nord, Catppuccin Mocha and Solarized variants.
Expand **Colour overrides** to customize individual colors or reset overrides.

Choose an installed ladder font and text sizes for tags, comments, descriptions, instructions, values and rung numbers.
Sizes are pixels at 100% ladder zoom. The preview includes a change, a finding and live values so you can check each state.

Display settings choose heavier energized strokes and the default visibility of descriptions.
The routine's tab bar can change those views per tab.
Ladder zoom belongs to this browser, not the shared server theme.

**Icons** chooses the icon set of the project and file trees:

- **Built-in:** monochrome line icons matching the text colour.
- **Material:** colour-coded icons for PLC objects (routines by language, tasks, programs, motion, AOIs, data types, I/O) and VS Code [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) icons for workspace files and folders.

![The project tree in the Material icon set](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tree-icons.png)

**Projects > Show derived projects** (on by default, shared on the server) controls whether derived projects appear in the workspace list and project menu (also toggled via **Sources only** / **All projects**; hidden projects still open by name and run in checks). See [List the projects](Workspaces-and-projects#list-the-projects).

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
| `Shift+M`                     | Open Watch or mark the confirmed list             | Plant and its tree while recording      |
| `Shift+Space`                 | Pause or resume the session                       | Live Plant and its tree in Lockstep     |
| `Shift+Space`                 | Play or pause the recording                       | Replay, including the recorded tree     |
| `Space`                       | Play or pause the replay                          | Replay, including the inspector         |
| `Left`, `Right`               | Previous or next tick                             | Replay, including the inspector         |
| `Shift+Left`, `Shift+Right`   | Previous or next step, or where one failed        | Replay, including the inspector         |
| `Home`, `End`                 | First or last tick                                | Replay, including the inspector         |
| `Escape`                      | Close an open menu or dialog                      | Menu/dialog                             |
| `Escape`                      | Leave Settings, or a section on a narrow window   | Settings                                |
| `Left`, `Right`               | Previous or next tab                              | Tab focused                             |
| `Home`, `End`                 | First or last tab                                 | Tab focused                             |
| `Delete`                      | Close the tab                                     | Tab focused                             |

In replay, fields and menus keep their keys, the equipment tree keeps its navigation keys and Space activates a focused button.

On macOS, Alt is Option. Panel shortcuts use the physical bracket keys.
Ctrl+` is Ctrl on macOS too, and works from inside a terminal. A terminal's own copy and paste keys are in [Desktop app](Desktop-app#terminal).
The tree also supports arrow-key navigation and Enter to open an item.
Middle-click a view tab to close it. Its context menu offers splitting, moving and bulk close actions.

## Notifications

In **General**, select **Enable notifications**, then grant browser permission if requested.
Alerts cover verifications, runs, imports and downloads started in that window.
Click an alert to open its result.
Desktop alerts use the operating system's notification settings; browser alerts need a secure origin.

[Viewer tour](Viewer-tour) · [Network access](Network-access)
