# verify

Compile the project in Studio and keep the result.

## Example

```sh
logicly verify --project Conveyor --agent studio
logicly verify --project Conveyor --last
```

## What to know

Progress goes to stderr: where the job waits its turn and each stage Studio reaches. See [When Studio is busy](Studio-operations#when-studio-is-busy).

Studio is asked whatever validation finds: only a project that will not load is refused. When Studio passes it, the findings validation reported are recorded as ones Studio accepted, and stop no export or download. If that record cannot be written, a line on stderr says why. See [Findings Studio accepted](Validate-and-export#findings-studio-accepted). `--last` reads the saved result without starting a verification.

Studio may report only one error per build. Fix it and verify again. A result belongs to the recorded tree hash. The viewer marks it stale after edits.

Exit codes: `0` verified, `1` Studio failure, `2` operation unavailable, `130` cancelled. Cancelling records no verdict. See [Studio operations](Studio-operations).

## verify

```text
logicly verify [OPTIONS]
```

### Options

| Name                  | Description                                                               |
| --------------------- | ------------------------------------------------------------------------- |
| `--project <PROJECT>` | Which registered project to compile (default: the one implied)            |
| `--last`              | Print the last recorded verdict for the project instead of asking for one |
| `--agent <AGENT>`     | Which enrolled engine agent to compile on (default: the first that can)   |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
