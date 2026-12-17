# Network access

Logicly can serve a browser on the same computer or on another computer.
An explicit `logicly start` defaults to `0.0.0.0` on port 4680. Automatic startup by a CLI command or the Python SDK binds only to `127.0.0.1` on that port. Both require authentication.

## Local-only use

```sh
logicly start --host 127.0.0.1
```

This serves HTTP on loopback without a login token by default.
Use `--require-auth` when loopback access also needs authentication, such as behind a TLS proxy.
A running daemon keeps its original bind settings: stop it before changing them.

## Open the viewer remotely

1. Start the daemon with a reachable bind address.
2. Allow its port through the host firewall for the computers that need it.
3. On the daemon computer, open **Settings > HTTPS** and download its CA certificate.
4. Trust that CA on the remote computer, or install a site certificate as described below.
5. Open `https://<daemon-host>:4680` and enter the daemon token.

Only `logicly start` prints the token-bearing login URL. Keep that URL private.
The browser exchanges the token for an HttpOnly cookie.
The daemon log and discovery record do not contain the token.

A non-loopback bind requires authentication on every connection, including loopback.
The same port serves HTTPS to remote computers and HTTP on loopback for local clients.
Use the remote hostname or IP in the HTTPS certificate, not a loopback address from another computer.

## Connect a remote CLI

After establishing certificate trust, set these in the terminal running the client:

```sh
export LOGICLY_DAEMON=https://logicly-host.example:4680
export LOGICLY_TOKEN='<daemon-token>'
logicly status
```

In PowerShell:

```powershell
$env:LOGICLY_DAEMON = 'https://logicly-host.example:4680'
$env:LOGICLY_TOKEN = '<daemon-token>'
logicly status
```

Replace both placeholders with your values. Remote daemon URLs must use HTTPS.
The client trusts the OS certificate store. `NODE_EXTRA_CA_CERTS` can name a PEM file containing additional trusted CAs.
Despite its name, that variable is supported by the Logicly CLI itself; Node.js is not required.

Workspace and server-path operations refer to the daemon machine.
Browser uploads are different: choosing **This computer** transfers the selected file from the browser computer.

## Certificates

```sh
logicly certificate show
logicly certificate install fullchain.pem key.pem
logicly certificate remove
```

Install accepts a PEM certificate chain and an unencrypted PEM private key.
It switches certificates without restarting the daemon.
Remove returns to the daemon-issued certificate.
The daemon renews its own certificate when needed; its CA remains the enrollment trust anchor.

Windows engine enrollment uses its own token and the daemon CA fingerprint, not the browser token.
See [Windows engine](Windows-engine).

## Replace a token

Finish active work, stop the daemon, then start it with `--new-token`:

```sh
logicly stop
logicly start --new-token
```

This invalidates existing browser logins and CLI tokens. Distribute the replacement privately.
It does not turn a shared daemon into separate per-user accounts: clients with its token operate the same workspaces.

[Start options](CLI-start) · [Certificate commands](CLI-certificate)
