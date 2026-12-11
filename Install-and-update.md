# Install and update

Logicly installs from your terminal. The command installs the desktop app with its command-line tool and controller engine.
You do not need to install Python, Node.js or .NET first.

## Install Logicly

**macOS 15 or newer**

```sh
curl -fsSL https://github.com/zanotra/logicly-releases/releases/latest/download/install.sh | sh
```

Logicly goes in `/Applications`, or in `~/Applications` if your account cannot write to `/Applications`. To put it in another folder, set `LOGICLY_APPLICATIONS` to that folder; an app already in `/Applications` is then left as it is. Open a new terminal for `logicly` to be on your PATH.

**Windows 11, in PowerShell**

```powershell
irm https://github.com/zanotra/logicly-releases/releases/latest/download/install.ps1 | iex
```

Logicly goes in `%LOCALAPPDATA%\Programs\Logicly`, with a Start menu entry and an entry in **Settings > Apps > Installed apps**. Open a new terminal for `logicly` to be on your PATH.

**Ubuntu 24.04 or newer**

```sh
curl -fsSL https://github.com/zanotra/logicly-releases/releases/latest/download/install.sh | sh -s -- --desktop
```

This installs the desktop package with `sudo apt-get`, which asks for your password. Other Linux distributions take the command-line tool alone: leave out `-s -- --desktop`.

Then open **Logicly**, or run `logicly --version` in a new terminal.

The command picks your processor, checks each download against the release's `checksums.txt` and runs again to update or repair.
macOS and Windows do not ask about Logicly: files the command downloads are not marked as downloaded, so Gatekeeper and SmartScreen do not check them.
A company-managed computer can still block unsigned apps, and so can Smart App Control on Windows 11; Logicly is not signed by Apple or Microsoft.

## Install the command-line tool alone

For a server, an engine box or terminal-only work, install the CLI and engine without the desktop app:

```sh
curl -fsSL https://github.com/zanotra/logicly-releases/releases/latest/download/install.sh | sh -s -- --no-desktop
```

```powershell
$env:LOGICLY_DESKTOP = '0'; irm https://github.com/zanotra/logicly-releases/releases/latest/download/install.ps1 | iex
```

On Linux the command installs the CLI alone unless you pass `--desktop`.
The CLI goes in `~/.logicly/bin`, or `%LOCALAPPDATA%\logicly\bin` on Windows.
Follow its PATH instructions and open a new terminal.

Installing the desktop app later replaces a CLI installed alone: the app's own CLI takes its place on your PATH. Stop its daemon first with `logicly stop`; the install refuses while one runs.

To uninstall a CLI installed alone, run `logicly stop`, then delete its `bin` folder (`$LOGICLY_INSTALL/bin` where you set that). Delete the `~/.local/bin/logicly` link too where the install made one, or take the folder off your PATH. Your projects and the daemon's configuration stay.

## Manual or offline installation

Download the files for one release from the [release page](https://github.com/zanotra/logicly-releases/releases/latest).

| File                                  | Purpose                                                  |
| ------------------------------------- | -------------------------------------------------------- |
| `logicly-desktop-*`                   | Desktop app with CLI and engine, for the install command |
| `logicly-<platform>.tar.gz` or `.zip` | Standalone CLI and engine                                |
| `logicly-<version>-*.whl`             | Python SDK package for a compatible existing environment |
| `checksums.txt`                       | SHA-256 checksums for manual downloads                   |
| `install.sh`, `install.ps1`           | Install commands                                         |
| `latest.json`                         | Update metadata used by Logicly                          |

GitHub's **Source code** archives are not installers.

Check a manual download with `sha256sum <file>` on Linux, `shasum -a 256 <file>` on macOS, or `Get-FileHash <file> -Algorithm SHA256` in PowerShell.
Compare the result with that release's `checksums.txt`.

For a standalone archive, extract it and keep everything it holds together: `logicly`, `Logicly.Engine`, the PLC library the engine reads tags through (`libplctag.so` on Linux, `libplctag.dylib` on macOS, `plctag.dll` on Windows) and the scripting kit, `logicly-scripting-<platform>.tar`.
The two executables' filenames end in `.exe` on Windows. Add their directory to PATH.

Both the archive and the desktop app carry the scripting kit. Logicly prepares scripting from it by itself the first time it starts, with no download, so it works offline.

### Install command options

Set these environment variables before running the install command when needed:

| Variable                | Purpose                                                                                          |
| ----------------------- | ------------------------------------------------------------------------------------------------ |
| `LOGICLY_VERSION`       | Install a specific release, such as `0.8.1`. Ignored where `LOGICLY_DOWNLOAD_BASE` is set        |
| `LOGICLY_DESKTOP`       | `0` installs the CLI alone, `1` the desktop app                                                  |
| `LOGICLY_INSTALL`       | Root of a CLI installed alone, in place of `LOGICLY_HOME`. Executables go in its `bin` directory |
| `LOGICLY_APPLICATIONS`  | macOS: the folder the app goes in, made if missing, in place of `/Applications`                  |
| `LOGICLY_REPO`          | Release repository. Default: `zanotra/logicly-releases`                                          |
| `LOGICLY_DOWNLOAD_BASE` | Mirror holding one release's assets, used in place of the release                                |
| `LOGICLY_ARCHIVE`       | Local CLI archive, installed alone. Check its checksum yourself                                  |

## Update Logicly

1. Finish active runs, sessions and controller work.
2. Disarm any hardware targets.
3. Install the update.
4. Refresh your agent's instructions in **Settings > Agents**, or with `logicly skills install --user` (or `logicly skills install` in a repository that keeps its own).

**Desktop:** choose **Update** in the **Update available** card or **Settings > General**, or **Check for updates** in the tray or menu-bar menu, then **Update**. The card shows the download as a bar with its percentage, as does Settings, and the app replaces itself and opens again. Running the install command again also updates it. See [Desktop app](Desktop-app#updates).

**Browser:** in **Settings > General**, choose **Check for updates**, then **Update**. The server installs the release, restarts with the same options and every viewer reconnects. If the update does not install, Settings says why and names the log on the server.

**Windows engines with the server:** where a Windows engine is enrolled, the viewer's **Update** first lists what the update covers: the server, then each engine.
A connected engine is checked, and is updated to the same release once the server is back; uncheck it to leave that box as it is.
An engine busy with a run, an arm or a Studio operation starts unchecked, with a line for each thing to end first and since when, such as **Held by run 20261026-213339-ab12 in plant since 26 Oct, 21:33**. One not connected cannot be included; update it from its target once it is back.
After you confirm, the dialog shows a row for the server and each engine, with a bar while each downloads. It says **Server restarting, reconnecting** while the server is away and picks the rows up again from the server once it answers, including after a page reload.
Closing the dialog leaves the update running; the update card sums it up in a line and links back to it.
In the desktop app the app's own update follows the list, and the engines' rows resume when the window opens again.

**Standalone CLI:**

```sh
logicly upgrade
```

An upgrade refuses to interrupt active work. It restarts a daemon that it stopped.

On macOS and Linux, an upgrade from a release before 0.22 to 0.22 or later is the exception: it stops the daemon and does not start it again, since 0.22 keeps its files in `~/.logicly` ([Files and configuration](Files-and-configuration)). The first `logicly start` after it refuses once and prints the command that starts the daemon with its earlier options; run that command.
Keep the server, its CLI and Windows engines on the same release.
A Windows engine on another release than the server offers **Update to** the server's release on the [Targets](Targets#an-engine-on-another-release) page and in **Settings > Engines**; from the CLI, `logicly agent upgrade <name>` does the same, and `logicly upgrade --carry <name>` updates the server and then that engine.
`logicly agent list` and `logicly status` say which side is older and what brings them level.
`logicly upgrade` on a Windows engine's computer leaves its service on the release it is on: the engine takes its server's release from that server.

Automatic checks are optional. Automatic installs, which wait on them, are off until you turn them on in **Settings > General** or with `logicly updates install on`. A server that restarts itself then installs a newer release once nothing has run for five minutes; the desktop app installs it as you quit, when nothing is running.

```sh
logicly updates check
logicly updates automatic on
logicly updates install on
```

Logicly prepares scripting again for the new release when it starts.
To return to an earlier release, stop Logicly and install that release. Configuration and history are not rolled back.

**Next:** [Open your first project](First-project) · [Upgrade options](CLI-upgrade)
