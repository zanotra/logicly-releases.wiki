# Settings and shortcuts

Open **Settings** from the header.
Each section's badge says who it is saved for: **Server**, everyone using the daemon; **This browser** or **This app**, only here. Hover the badge for what that means.

![Ladder appearance settings with a live preview](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/settings.png)

## Settings sections

| Section     | Use it for                                                                                                     | Saved for        |
| ----------- | -------------------------------------------------------------------------------------------------------------- | ---------------- |
| Ladder      | Theme, color overrides, fonts, text sizes and display defaults                                                 | Server           |
| Engines     | Local engine, enrolled Windows engines, capability status and updating an engine to the server's release       | Server           |
| HTTPS       | Current certificate, daemon CA download and custom certificate                                                 | Server           |
| Scripting   | Whether scripting is ready, and preparing it again                                                             | Server           |
| Standards   | The standard each workspace carries, and your library's standards: their rule settings and conventions         | Server           |
| Agents      | Whether Logicly's instructions and MCP server are installed for your user's coding agents, and installing them | Server           |
| Updates     | Availability, automatic check preference and updating the server with its Windows engines                      | Server           |
| Workstation | Completion alerts for long jobs started here; in the desktop app also login, the window and network reach      | This browser/app |

## Ladder appearance

Select a dark or light preset and inspect the preview before continuing.
The presets include Logicly, High Contrast, Gruvbox, Nord, Catppuccin Mocha and Solarized variants.
Expand **Colour overrides** to customize individual colors or reset overrides.

Choose an installed ladder font and text sizes for tags, comments, descriptions, instructions, values and rung numbers.
Sizes are pixels at 100% ladder zoom. The preview includes a change, a finding and live values so you can check each state.

Display settings choose heavier energized strokes and the default visibility of descriptions and contact values.
The routine's tab bar can change those views per tab.
Ladder zoom belongs to this browser, not the shared server theme.

## Keyboard shortcuts

| Key                    | Action                                            | Where                                   |
| ---------------------- | ------------------------------------------------- | --------------------------------------- |
| `Ctrl+K` or `Cmd+K`    | Open search                                       | Project view                            |
| `Alt+[`                | Show or hide the side panel                       | Outside editable text                   |
| `Alt+]`                | Show or hide Inspector                            | Outside editable text                   |
| ``Ctrl+` ``            | Show or hide the terminal                         | Desktop app, anywhere                   |
| `Tab`, `Shift+Tab`     | Move between controls                             | Anywhere                                |
| `Up`, `Down`           | Previous or next rung                             | Ladder focused                          |
| `Left`, `Right`        | Move between a rung and its elements              | Ladder focused                          |
| `Page Up`, `Page Down` | Move by a visible page of rungs                   | Ladder focused                          |
| `Home`, `End`          | First or last rung                                | Ladder focused                          |
| `Ctrl+E`               | Open the focused element's first declared operand | Ladder element focused                  |
| `Menu` or `Shift+F10`  | Open context menu                                 | Focused rung, element or supported item |
| `]`, then `c`          | Next change                                       | Ladder focused, Changes on              |
| `[`, then `c`          | Previous change                                   | Ladder focused, Changes on              |
| `]`, then `f`          | Next finding, into the next routine               | Ladder focused                          |
| `[`, then `f`          | Previous finding                                  | Ladder focused                          |
| `Ctrl` + mouse wheel   | Zoom the ladder                                   | Over the drawing                        |
| `Escape`               | Close an open menu or dialog                      | Menu/dialog                             |

On macOS, Alt is Option. Panel shortcuts use the physical bracket keys.
Ctrl+` is Ctrl on macOS too, and works from inside a terminal. A terminal's own copy and paste keys are in [Desktop app](Desktop-app#terminal).
The tree also supports arrow-key navigation and Enter to open an item.
Middle-click a view tab to close it. Its context menu offers splitting, moving and bulk close actions.

## Notifications

In **Workstation**, enable **Tell me when a long job finishes**, then grant browser permission if requested.
Alerts cover verifications, runs, imports and downloads started in that window.
Click an alert to open its result.
Desktop alerts use the operating system's notification settings; browser alerts need a secure origin.

[Viewer tour](Viewer-tour) · [Network access](Network-access)
