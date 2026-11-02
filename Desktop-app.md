# Desktop app

The desktop app opens the same viewer that you can use in a browser.
Both connect to Logicly's background service, called the **daemon**.

## Start and stop

- Opening Logicly starts the bundled daemon or reuses one already running.
- Closing the window leaves the daemon and its controller sessions running.
- The menu-bar or tray icon shows status and has **Open Logicly**, **Settings** and **Check for updates**. **Open Logicly** starts the daemon again if it was stopped.
- **Quit Logicly** stops an idle daemon and quits. If the daemon holds controllers, has armed targets or has engine work running, it asks first: **Stop and Quit**, **Keep Running** or **Cancel**.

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

Choose **Check for updates** in the menu-bar or tray menu, or **Check now** in **Settings > Updates**.
When a newer release is available, choose **Update** in the update card or in **Settings > Updates**. The update starts at once. The card says **Downloading update**, then **Installing update**, with a bar and the percentage downloaded; on **Settings > Updates** the page shows the same bar instead of the card.
Logicly verifies the release, stops an idle daemon and installs over the current installation, keeping your PATH setting and scripting. The app closes while it installs and opens again once the daemon is back. On Linux the installation asks you to authenticate.
Nothing is installed without your choosing **Update**, and active runs, holds and armed targets refuse it. If the update stops before it installs, the card and Settings say why, and **Update** tries again.

If you also installed a standalone CLI, keep both installations on the same release.

[Install and update](Install-and-update) · [Settings and shortcuts](Settings-and-shortcuts)
