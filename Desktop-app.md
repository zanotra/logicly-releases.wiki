# Desktop app

The desktop app runs the same viewer available in a browser. Both connect to Logicly's background service, the **daemon**.

## Start and stop

- Opening Logicly starts its bundled daemon or reuses one already running.
- Closing the window leaves Logicly running in the menu bar or system tray (keeping controller sessions alive). Change this in **Settings > General**.
- The menu-bar or tray icon shows daemon status and opens **Open Logicly**, **Settings**, and **Check for updates**.
- **Quit Logicly** (or `Cmd+Q` / Dock **Quit** on macOS) stops the daemon and quits. If runs, holds, armed targets, or engine jobs are active, Logicly asks before stopping (**Cancel** is the default on Return/Esc; OS logout/shutdown quits without prompting).
- **Help > Restart** stops and restarts the daemon and app, asking first if active work is running.
- Starting the app's `logicly start` from a terminal shows the tray/menu-bar icon without opening the window (skipped over SSH with no desktop session).

Terminal equivalents:

```sh
logicly start
logicly status
logicly stop
```

## The window

The viewer's header doubles as the native window title bar (supporting standard window drag, double-click maximise, and Windows 11 Snap Layouts).

![The Linux desktop app, its header holding Minimise, Maximise and Close at the right end](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/desktop-window.png)

## Terminal

The desktop app includes a built-in terminal running your local shell (PowerShell/`pwsh` on Windows, login shell on macOS and Linux) with built-in Nerd Font glyph rendering. A browser viewer has no terminal.

- Press ``Ctrl+` `` (or **Terminal** in the header) to toggle the bottom shelf; the first terminal opens in the workspace folder (or your home folder outside a workspace).
- Use **+** to open more terminals and the bin icon to close one. Drag a terminal into the panes to dock it as a tab or split, and use **Move to Shelf** from its tab menu to return it.
- Hiding the shelf, switching tabs, or reloading the window keeps shells running. Closing a terminal's tab or quitting Logicly ends its shell. Shells that exit nonzero stay visible with their exit code until closed.
- Copy and paste use `Ctrl+Shift+C` / `Ctrl+Shift+V` on Windows and Linux (`Ctrl+C` copies a selection and `Ctrl+V` pastes on Windows), and `Cmd+C` / `Cmd+V` on macOS.

![Two terminals in the shelf under the Conveyor ladder, one showing logicly search LineRunning](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/terminal.png)

## General settings

**Settings > General** in the desktop app (Windows and Linux show "tray" instead of "menu bar"):

| Setting                            | When off                                                            |
| ---------------------------------- | ------------------------------------------------------------------- |
| Open at login                      | Logicly starts only when you open it (default)                      |
| Show the window (at login)         | Login launches Logicly in the menu bar/tray only                    |
| Close to the menu bar              | Closing the window quits Logicly and stops the daemon               |
| Reachable from other computers     | Daemon listens on loopback only (off blocks remote Windows engines) |
| Tell me when a long job finishes … | Notifications disabled (default)                                    |

**Open at login** and notifications start off; the rest start on. **Reachable from other computers** takes effect on the next daemon start. A browser's **Settings > General** shows only notifications and updates.

Stopping the daemon cancels active tests, ends sessions, and drops interactive arms. Let controller work finish before stopping or upgrading.

## Open the browser viewer

Run `logicly start` and open the printed URL. Browser and desktop viewers share workspace files, pins, targets, and history, while keeping separate selections, open tabs, and online targets.

## Notifications

Enable **Tell me when a long job finishes** in **Settings > General** to get OS notifications when verifications, test runs, imports, or downloads finish. See [Settings and shortcuts](Settings-and-shortcuts#notifications).

## Updates

Choose **Check for updates** from the tray/menu-bar icon or **Settings > General**, then click **Update** to download, verify, and install in place (preserving your PATH and scripting; Linux prompts for authentication).

To install found updates automatically on quit when idle, turn on **Install automatically** under **Check automatically** in **Settings > General**. Active runs, holds, and armed targets block updates until they finish; if a quit-time update fails, Logicly explains why and retries on the next quit.

The `logicly` command on your PATH belongs to the desktop app and updates with it. See [Install and update](Install-and-update#update-logicly) for carrying remote Windows engines and CLI upgrades.

## Uninstall

- **Windows:** Quit Logicly from the tray icon, then uninstall **Logicly** from **Settings > Apps > Installed apps**.
- **macOS:** Quit Logicly, move the app (from `/Applications` or `LOGICLY_APPLICATIONS`) to Trash, and delete `~/.local/bin/logicly`.
- **Linux:** Quit Logicly, then run `sudo apt-get remove logicly`.

Uninstalling keeps your projects, configuration, and settings (`~/.logicly` on macOS/Linux, `%APPDATA%\logicly` on Windows; see [Per-user locations](Files-and-configuration#per-user-locations)). For standalone CLI installs, see [Install and update](Install-and-update#install-the-command-line-tool-alone).

[Install and update](Install-and-update) · [Settings and shortcuts](Settings-and-shortcuts)
