# Python errors

All SDK exceptions below derive from `logicly.LogiclyError`.
Ordinary invalid Python arguments can also raise `ValueError` or `TypeError`.
Do not turn an exception into a successful test or assume that every failed operation changed nothing.

| Exception           | Extra fields                | What to do                                                                 |
| ------------------- | --------------------------- | -------------------------------------------------------------------------- |
| `Refused`           | `code`, `message`           | Read the stable code and named object; correct the request or target state |
| `Findings`          | `report`                    | Validation blocked a transform; no files were saved                        |
| `SaveFailed`        | `report`, `error`           | Inspect written, removed and not-written files; save may be partial        |
| `DaemonUnavailable` | Message                     | Check daemon URL, release and connectivity                                 |
| `HoldLost`          | `reason`                    | Stop using that hold; the engine session ended it                          |
| `OutcomeUnknown`    | `tags`, `reason`            | Read actual values; the sent write may have landed                         |
| `Unmet`             | `tag`, `condition`, `last`  | Read the settling sample and expected window                               |
| `ModelFault`        | `model`, `message`, `stack` | Fix the model or its inputs; the case could not execute correctly          |

## Handle a transform refusal

```python
import logicly

try:
    with logicly.transform("Conveyor", dry_run=True) as tree:
        tree.tags.rename("LineRunning", "ConveyorRunning", scope="controller")
except logicly.Findings as error:
    for finding in error.report.findings:
        print(f"{finding.where}: {finding.rule}: {finding.message}")
    raise
```

The exception is re-raised so the script retains a failing exit status.
`SaveFailed.report` is the recovery record for file failures; inspect it before rerunning a transform.

## Common refusal codes

| Area                  | Codes you may encounter                                                                                                                |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| References            | `no_such_routine`, `not_ladder`, `aoi_edit`, `removed_rung`, `not_a_rung`                                                              |
| Declarations          | `no_such_scope`, `no_such_tag`, `ambiguous_name`, `duplicate_tag`, `invalid_name`, `shadowed_name`, `alias`, `in_use`, `invalid_value` |
| Files and lifecycle   | `file_in_the_way`, `finished`, `broken`, `tree`                                                                                        |
| Workspace and target  | `bad_ref`, `no_such_workspace`, `no_workspace`                                                                                         |
| Engine and connection | `engine_unavailable`, `engine_lost`, `target_unreachable`, `controller_busy`                                                           |
| Write permission      | `write_refused`, `write_hold`, `identity_mismatch`                                                                                     |
| Live values           | `tag_unreadable`, `tag_unwritable`, `bad_value`                                                                                        |

The exact message names the failed object and reason. Additional daemon and engine codes can pass through unchanged.
A transform operation refused before mutation leaves its current in-memory state intact, except `broken`, which abandons saving after a partial in-memory failure.

A controller-wide gate refusal changes nothing. A per-tag `Refused` in a batch can follow successful writes to other tags.
`OutcomeUnknown` is different: the write was sent, but no confirmation arrived.
Neither condition should trigger an automatic blind retry.

[Project API](Python-project-reference) · [Target API](Python-target-reference) · [Model API](Python-model-reference)
