# Desktop app

The desktop app opens the same viewer that you can use in a browser.
Both connect to Logicly's background service, called the **daemon**.

## Start and stop

- Opening Logicly starts the bundled daemon or reuses one already running.
- Closing the window leaves Logicly in the menu bar or tray, with the daemon and its controller sessions running. **Settings > General** can make closing quit instead.
- The menu-bar or tray icon shows status and has **Open Logicly**, **Settings** and **Check for updates**. **Open Logicly** starts the daemon again if it was stopped.
- **Quit Logicly** stops the daemon and quits. If the daemon holds controllers, has armed targets or has engine work running, it asks first: **Stop and Quit** or **Cancel**, where Return and Esc answer **Cancel**. On macOS, Cmd+Q and the Dock's **Quit** do the same; logging out, restarting or shutting down quits without asking.
- **Help > Restart** in the viewer stops the daemon and opens Logicly again, which starts it. Where work is in hand it asks first, as **Quit** does: **Stop and Restart** or **Cancel**.
- While Logicly is starting the daemon, checking for updates or asking one of these questions, the icon's actions, closing the window when that quits, and **Update** and **Restart** do nothing and say another Logicly action is under way. Try again once it ends.
- A daemon started from a terminal with the app's `logicly start` brings up the menu-bar or tray icon too, without opening the window. Over ssh there is no desktop to show it on, so `logicly start` says so and the daemon runs without it.

Terminal equivalents:

```sh
logicly start
logicly status
logicly stop
```

## The window

The window has no title bar of its own: the viewer's header is it.

- Drag the header to move the window, and double-click it to maximise or restore it.
- On macOS the window's buttons sit at the header's left end. In full screen they hide, and the header uses the room.
- On Windows and Linux, **Minimise**, **Maximise** and **Close** sit at the header's right end. On Windows 11, rest the pointer on **Maximise** for Snap Layouts.

![The Linux desktop app, its header holding Minimise, Maximise and Close at the right end](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/desktop-window.png)

## Terminal

The desktop app has a terminal: your own shell on this computer, drawn in the window. On Windows it
is PowerShell (`pwsh` where it is installed); on macOS and Linux it is your login shell, with its
own prompt and colours. Nerd Font icons in a prompt or a tool draw without installing a Nerd Font.

- Press **Ctrl+`**, or **Terminal** in the header, to show or hide the shelf along the bottom of the page, under the panes. Showing it with no terminal in it opens one in the workspace's folder (your home folder outside a workspace).
- In the shelf's top right corner, **+** opens another terminal and the bin kills the one shown. With more than one, they are listed down the shelf's right side: click one to show it, and drag the list's left edge to widen or narrow it.
- Drag a terminal into a project's panes to make it a tab: by its row in the list, or by the grip in the corner when it is alone. Drop it on a tab strip or on a pane's edge to split, as with any tab. Its tab's menu has **Move to Shelf** to put it back.
- Closing a terminal's tab ends its shell. Hiding the shelf, switching tabs or reloading the window keeps it running, with what it printed.
- A shell that exits with an error stays on screen with its exit code until you close it.
- Drag the shelf's top edge to make it taller or shorter.
- Copy and paste are Ctrl+Shift+C and Ctrl+Shift+V on Windows and Linux (Ctrl+C copies a selection and Ctrl+V pastes on Windows), and Cmd+C and Cmd+V on macOS.

Quitting Logicly ends every terminal. A browser viewer has none.

![Two terminals in the shelf under the Conveyor ladder, one showing logicly search LineRunning](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/terminal.png)

## General settings

**Settings > General** in the desktop app (Windows and Linux say tray where macOS says menu bar):

| Setting                            | Off                                                   |
| ---------------------------------- | ----------------------------------------------------- |
| Open at login                      | Logicly starts when you open it (the default)         |
| Show the window (at login)         | A login starts Logicly in the menu bar only           |
| Close to the menu bar              | Closing the window quits Logicly and stops the daemon |
| Reachable from other computers     | Only this computer reaches the daemon the app starts  |
| Tell me when a long job finishes … | No notifications (the default)                        |

**Open at login** and notifications start off; the rest start on. **Show the window** is for a login launch alone: opening Logicly yourself always shows the window, and `logicly start` brings up the icon alone. **Reachable from other computers** applies the next time the app starts the daemon; Windows engines need it on. A browser's **Settings > General** has the notifications switch and updates alone.

Stopping cancels active tests, ends sessions and drops interactive arms.
Allow controller work to finish before stopping or replacing an installation.

## Open the browser viewer

Run `logicly start` and open the printed URL.
The browser and desktop app see the same project files, pins, targets and results.
Each viewer keeps its own selection, open views and online target.

## Notifications

Open **Settings > General** and enable **Tell me when a long job finishes**.
Notifications cover verifications, test runs, imports and downloads started in that window.
Click a notification to open the result.

The desktop app uses system notifications. Browsers need site permission and a secure origin.

## Updates

Choose **Check for updates** in the menu-bar or tray menu, or in **Settings > General**.
When a newer release is available, choose **Update** in the **Update available** card or in **Settings > General**. The update starts at once. The card says **Downloading update**, then **Installing update**, with a bar and the percentage downloaded; on **Settings > General** the page shows the same bar instead of the card.
Logicly verifies the release, stops an idle daemon and replaces the installed app, keeping your PATH setting and scripting. The app closes while it installs and opens again once the daemon is back. On Linux the installation asks you to authenticate.
Nothing is installed without your choosing **Update**, unless you turn on **Install automatically** under **Check automatically** in **Settings > General**: the app then installs the release a check found as you quit, when nothing is running, and stays closed. Active runs, holds and armed targets refuse an update. If the update stops before it installs, the card and Settings say why, and **Update** tries again; an install as you quit that cannot download or verify the release says why in a dialog, then Logicly quits, and the next quit tries again.

The `logicly` on your PATH is the app's own, so it updates with the app.

## Uninstall

- **Windows:** in **Settings > Apps > Installed apps**, choose **Logicly**, then **Uninstall**. Quit Logicly from its tray icon first. If the daemon has work running, you are asked before it stops.
- **macOS:** quit Logicly, move it from its folder (Applications, or the one `LOGICLY_APPLICATIONS` named) to the Trash, and delete `~/.local/bin/logicly`.
- **Linux:** quit Logicly, then run `sudo apt-get remove logicly`.

Uninstalling keeps your projects, the daemon's configuration and the app's settings, all in `~/.logicly` on macOS and Linux and in `%APPDATA%\logicly` on Windows; see [Files and configuration](Files-and-configuration#per-user-locations). To uninstall a CLI installed alone, see [Install and update](Install-and-update#install-the-command-line-tool-alone).

[Install and update](Install-and-update) · [Settings and shortcuts](Settings-and-shortcuts)
