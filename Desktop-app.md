# Desktop app

The desktop app opens the same viewer that you can use in a browser.
Both connect to Logicly's background service, called the **daemon**.

## Start and stop

- Opening Logicly starts the bundled daemon or reuses one already running.
- Closing the window leaves the daemon and its controller sessions running.
- Use the menu-bar or tray icon to reopen the window or check status.
- Choose **Stop Logicly** to end the background service. The confirmation shows active work and arms.

Terminal equivalents:

```sh
logicly start
logicly status
logicly stop
```

Stopping cancels active tests, ends simulations and drops interactive arms.
Allow controller work to finish before stopping or replacing an installation.

## Open the browser viewer

Run `logicly start` and open the printed URL.
The browser and desktop app see the same project files, pins, targets and results.
Each viewer keeps its own selection, open views and online target.

## Notifications

Open **Settings > Notifications** and enable **Tell me when a long job finishes**.
Notifications cover verifications, test runs, imports and downloads started in that window.
Click a notification to open the result.

The desktop app uses system notifications. Browsers need site permission and a secure origin.

## Updates

Use **Settings > Updates** to check availability.
Use **Upgrade Logicly** in the menu-bar or tray menu to install.
The app does not replace a running daemon automatically.

If you also installed a standalone CLI, keep both installations on the same release.

[Install and update](Install-and-update) · [Settings and shortcuts](Settings-and-shortcuts)
