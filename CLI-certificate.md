# certificate

Inspect or replace the certificate used for remote HTTPS access.

## Example

```sh
logicly certificate show
logicly certificate install fullchain.pem key.pem
logicly certificate remove
```

## What to know

These commands need a running daemon. `install` accepts a PEM certificate chain and an unencrypted PEM private key. It changes the certificate without restarting. `remove` returns to the daemon-issued certificate.

`show` also prints the daemon CA fingerprint used by engine enrollment. See [Network access](Network-access).

## certificate

```text
logicly certificate [OPTIONS] <COMMAND>
```

### Commands

| Name                              | Description                                                                |
| --------------------------------- | -------------------------------------------------------------------------- |
| [`show`](#certificate-show)       | What the daemon serves, and its CA's SHA-256 for agent install --ca        |
| [`install`](#certificate-install) | Serve a site's certificate in place of the daemon's own, without a restart |
| [`remove`](#certificate-remove)   | Go back to serving the daemon's own certificate                            |

## certificate show

```text
logicly certificate show [OPTIONS]
```

What the daemon serves, and its CA's SHA-256 for agent install --ca

## certificate install

```text
logicly certificate install [OPTIONS] <CERTIFICATE> <KEY>
```

Serve a site's certificate in place of the daemon's own, without a restart

### Arguments

| Name            | Description                              |
| --------------- | ---------------------------------------- |
| `<CERTIFICATE>` | The PEM certificate, its chain behind it |
| `<KEY>`         | Its unencrypted PEM private key          |

## certificate remove

```text
logicly certificate remove [OPTIONS]
```

Go back to serving the daemon's own certificate

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
