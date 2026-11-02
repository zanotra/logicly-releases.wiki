# Install and update

The desktop app includes the viewer, command-line tool and controller engine.
You do not need to install Python, Node.js or .NET first.

## Install the desktop app

1. Choose the installer for your operating system and processor.
2. Install the app.
3. Open **Logicly**.

| Computer                    | Download                                                                                                           | Install                                              |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------- |
| macOS 15+, Apple Silicon    | [ARM64 DMG](https://github.com/zanotra/logicly-releases/releases/latest/download/logicly-desktop-darwin-arm64.dmg) | Drag Logicly into Applications                       |
| macOS 15+, Intel            | [x64 DMG](https://github.com/zanotra/logicly-releases/releases/latest/download/logicly-desktop-darwin-x64.dmg)     | Drag Logicly into Applications                       |
| Windows 11, Intel or AMD    | [x64 EXE](https://github.com/zanotra/logicly-releases/releases/latest/download/logicly-desktop-win-x64.exe)        | Run the installer                                    |
| Windows 11, ARM64           | [ARM64 EXE](https://github.com/zanotra/logicly-releases/releases/latest/download/logicly-desktop-win-arm64.exe)    | Run the installer                                    |
| Ubuntu 24.04+, Intel or AMD | [x64 DEB](https://github.com/zanotra/logicly-releases/releases/latest/download/logicly-desktop-linux-x64.deb)      | `sudo apt install ./logicly-desktop-linux-x64.deb`   |
| Ubuntu 24.04+, ARM64        | [ARM64 DEB](https://github.com/zanotra/logicly-releases/releases/latest/download/logicly-desktop-linux-arm64.deb)  | `sudo apt install ./logicly-desktop-linux-arm64.deb` |

On macOS, **About This Mac** shows your chip. On Windows, use **Settings > System > About > System type**.
On Linux, `uname -m` returns `x86_64` for x64 or `aarch64` for ARM64.

Mac builds are ad hoc signed, not notarized. If macOS blocks a verified download, use **System Settings > Privacy & Security** to allow it.
Windows builds are unsigned and can trigger SmartScreen. The installer downloads WebView2 if it is missing.

### Make the command available in your terminal

| System  | Action                                                                         |
| ------- | ------------------------------------------------------------------------------ |
| macOS   | Choose **Install command-line tool** on first launch or from the menu-bar icon |
| Windows | Select the installer option to add Logicly to your user PATH                   |
| Linux   | The package installs `logicly` in `/usr/bin`                                   |

Open a new terminal, then run:

```sh
logicly --version
```

## Install command-line tools only

**macOS and Linux**

```sh
curl -fsSL https://github.com/zanotra/logicly-releases/releases/latest/download/install.sh | sh
```

**Windows PowerShell**

```powershell
irm https://github.com/zanotra/logicly-releases/releases/latest/download/install.ps1 | iex
```

The installer selects your platform and checks the archive against `checksums.txt`.
It installs under `~/.logicly/bin`, or `%LOCALAPPDATA%\logicly\bin` on Windows.
Follow its PATH instructions and open a new terminal.

## Manual or offline installation

Download the files for one release from the [release page](https://github.com/zanotra/logicly-releases/releases/latest).

| File                                  | Purpose                                                  |
| ------------------------------------- | -------------------------------------------------------- |
| `logicly-desktop-*`                   | Desktop installer with CLI and engine                    |
| `logicly-<platform>.tar.gz` or `.zip` | Standalone CLI and engine                                |
| `logicly-scripting-<platform>.tar`    | Optional offline scripting kit                           |
| `logicly-<version>-*.whl`             | Python SDK package for a compatible existing environment |
| `checksums.txt`                       | SHA-256 checksums for manual downloads                   |
| `install.sh`, `install.ps1`           | CLI installation scripts                                 |
| `latest.json`                         | Update metadata used by Logicly                          |

GitHub's **Source code** archives are not installers.

Check a manual download with `sha256sum <file>` on Linux, `shasum -a 256 <file>` on macOS, or `Get-FileHash <file> -Algorithm SHA256` in PowerShell.
Compare the result with that release's `checksums.txt`.

For a standalone archive, extract it and keep `logicly` beside `Logicly.Engine`.
Both filenames end in `.exe` on Windows. Add their directory to PATH.

For offline scripting setup:

```sh
logicly scripting prepare --kit /absolute/path/to/logicly-scripting-linux-x64.tar
```

Use the kit for the daemon machine's platform and installed Logicly release.
The file must be on that machine.

### Installer options

Set these environment variables before running an installer when needed:

| Variable                 | Purpose                                                              |
| ------------------------ | -------------------------------------------------------------------- |
| `LOGICLY_VERSION`        | Install a specific release, such as `0.8.1`                          |
| `LOGICLY_INSTALL`        | Installation root. Executables go in its `bin` directory             |
| `LOGICLY_REPO`           | Release repository. Default: `zanotra/logicly-releases`              |
| `LOGICLY_DOWNLOAD_BASE`  | Mirror containing release assets                                     |
| `LOGICLY_ARCHIVE`        | Local CLI archive. Check its checksum yourself before installation   |
| `LOGICLY_WITH_SCRIPTING` | `1` sets up scripting on a first install, as `--with-scripting` does |
| `LOGICLY_SCRIPTING_KIT`  | Offline scripting kit to set up from, as `--kit <file>` does         |

## Update Logicly

1. Finish active runs, simulations and controller work.
2. Disarm any hardware targets.
3. Install the update.
4. Refresh your agent's instructions in **Settings > Agent skill**, or with `logicly skills install --user` (or `logicly skills install` in a repository that keeps its own).

**Desktop:** choose **Update** in the update card or **Settings > Updates**, or **Check for updates** in the tray or menu-bar menu, then **Update**. The card shows the download as a bar with its percentage, as does Settings, and the app installs over itself and opens again; on Windows nothing is uninstalled first and the installer asks no questions. See [Desktop app](Desktop-app#updates).

**Browser:** in **Settings > Updates**, choose **Check now**, then **Update**. The server installs the release, restarts with the same options and every viewer reconnects. If the update does not install, Settings says why and names the log on the server.

**Windows engines with the server:** where a Windows engine is enrolled, the viewer's **Update** first lists what the update covers: the server, then each engine.
A connected engine is checked, and is updated to the same release once the server is back; uncheck it to leave that box as it is.
An engine busy with a run, an arm or a Studio operation starts unchecked, with the reason. One not connected cannot be included; update it from its target once it is back.
After you confirm, the dialog shows a row for the server and each engine, with a bar while each downloads. It says **Server restarting, reconnecting** while the server is away and picks the rows up again from the server once it answers, including after a page reload.
Closing the dialog leaves the update running; the update card sums it up in a line and links back to it.
In the desktop app the app's own update follows the list, and the engines' rows resume when the window opens again.

**Standalone CLI:**

```sh
logicly upgrade
```

An upgrade refuses to interrupt active work. It restarts a daemon that it stopped.
Keep the desktop app, standalone CLI and Windows engines on the same release.
A Windows engine on another release than the server offers **Update to** the server's release on the [Targets](Targets#an-engine-on-another-release) page and in **Settings > Engines**.
Reinstall the Windows engine service after updating its CLI and engine files.

Automatic checks are optional and do not install updates:

```sh
logicly updates check
logicly updates automatic on
```

Scripting, where it is set up, is prepared again for the new release.
If preparation fails, follow the reported recovery command.
To return to an earlier release, stop Logicly and install that release. Configuration and history are not rolled back.

**Next:** [Open your first project](First-project) · [Upgrade options](CLI-upgrade)
