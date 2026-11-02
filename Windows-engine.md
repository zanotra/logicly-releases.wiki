# Connect a Windows engine

Use a Windows engine when Studio, Echo or the controller network is on another computer.
The engine connects out to your existing Logicly daemon. You keep using the same viewer and workspace.

## 1. Prepare Windows

Install the same Logicly release on both computers.
For the operations you need, install and activate:

- Studio 5000 and the Logix Designer SDK for ACD files, verification, conversion, mode changes, uploads and downloads.
- FactoryTalk Logix Echo and its SDK for Echo controller management, snapshots and clock controls.

Use `logicly engine` on Windows to inspect capabilities and their reported reasons.
An installed SDK is not enough if its activation or version is unavailable.

## 2. Enroll the engine

On the daemon computer:

```sh
logicly start --host 0.0.0.0
logicly agent add studio
```

If a local-only daemon is already running, finish its active work and stop it before changing the host.
Allow the Windows computer to reach the daemon's HTTPS port, normally 4680.

`agent add` prints a one-time token and an installation command.
Copy that exact command into an **elevated Windows terminal**.
Use a daemon hostname or address reachable from Windows, not `127.0.0.1`.

The command has this form:

```powershell
logicly agent install --daemon https://192.0.2.20:4680/ --token <token> --ca <fingerprint>
logicly agent status
```

Use the real URL, token and CA fingerprint from enrollment.
The token is private. The service pins the daemon CA using the supplied fingerprint.

## 3. Check the connection

Back on the daemon computer:

```sh
logicly agent list
logicly status
logicly target add echo 192.0.2.10 --via studio
```

**Settings > Engines** shows connected engines and each capability.
Controller operations follow the target's **Via** setting: each goes to the first engine listed
that can do it. They do not fall back to an engine the target does not list.
File operations such as verification select a capable engine, or the one supplied with `--agent`.

## Service account and upgrades

The Windows service is named `LogiclyEngineAgent` and defaults to LocalSystem.
Use `--account` when Studio activation or network access requires another account.
Installation asks for that account's password interactively.

To upgrade, run `logicly upgrade --version <the daemon's release>` in an elevated Windows terminal.
It asks before stopping a running service, because that ends any engine operation the daemon has routed through it; a script passes `--yes`.
It replaces the CLI, reinstalls the service with the new engine, and starts it again if it was running.
The new engine has 90 seconds to report itself connected; otherwise the previous engine is put back and started, and the command says so.

Running `logicly agent install` again does the service's part alone.
On reinstall, omitted daemon, token and CA settings are retained.

Use `logicly agent status` for the service state and log location.
Use `logicly agent uninstall` in an elevated Windows terminal to remove the service.
Use `logicly agent remove studio` beside the daemon to revoke its enrollment.

[Agent commands](CLI-agent) · [Network access](Network-access) · [Studio operations](Studio-operations)
