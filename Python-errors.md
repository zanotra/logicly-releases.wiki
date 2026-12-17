# Python errors

All SDK exceptions below are in `logicly.errors` and derive from `logicly.errors.LogiclyError`.
Ordinary invalid Python arguments can also raise `ValueError` or `TypeError`.
Do not turn an exception into a successful test or assume that every failed operation changed nothing.

| Exception            | Extra fields                      | What to do                                                                                       |
| -------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------ |
| `Refused`            | `code`, `message`                 | Read the stable code and named object; correct the request or target state                       |
| `ValidationFailed`   | `report`                          | Validation blocked a transform; no files were saved                                              |
| `SaveFailed`         | `report`, `message`               | Inspect `writtenFiles`, `removedFiles` and `unwrittenFiles`; save may be partial                 |
| `DaemonUnavailable`  | Message                           | Check daemon URL, release and connectivity                                                       |
| `HoldLost`           | `reason`                          | Stop using that hold; the engine session ended it                                                |
| `OutcomeUnknown`     | `tags`, `reason`, `report`        | Inspect the report if available and read the unconfirmed tags before deciding whether to retry   |
| `ExpectationFailed`  | `tag`, `condition`, `lastReading` | Read the settling sample and expected window                                                     |
| `ReadingUnavailable` | `tag`, `quality`, `reason`        | Strict value access found no current good reading; fix the input instead of treating it as false |
| `WriteFailed`        | `report`, `code`, `message`       | A confirmed batch has failed tags; inspect every ordered outcome, including successful writes    |
| `ModelFault`         | `model`, `message`, `traceback`   | Fix the model or its inputs; the case could not execute correctly                                |

## Handle a transform refusal

```python
import logicly

try:
    with logicly.project.transform("plc/Conveyor", dryRun=True) as tree:
        logicly.project.renameTag(tree, "LineRunning", "ConveyorRunning", scope="controller")
except logicly.errors.ValidationFailed as error:
    for finding in error.report.findings:
        print(f"{finding.where}: {finding.rule}: {finding.message}")
    raise
```

The exception is re-raised so the script retains a failing exit status.
`SaveFailed.report` is the recovery record for file failures; inspect it before rerunning a transform.

## Common refusal codes

| Area                  | Codes you may encounter                                                                                                                |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| References            | `no_such_routine`, `not_ladder`, `aoi_edit`, `removed_rung`, `not_a_rung`, `protected`, `no_such_instruction`                          |
| Declarations          | `no_such_scope`, `no_such_tag`, `ambiguous_name`, `duplicate_tag`, `invalid_name`, `shadowed_name`, `alias`, `in_use`, `invalid_value` |
| Safety content        | `sealed`                                                                                                                               |
| Files and lifecycle   | `file_in_the_way`, `finished`, `broken`, `tree`                                                                                        |
| Workspace and target  | `bad_ref`, `no_such_workspace`, `no_workspace`                                                                                         |
| Engine and connection | `engine_unavailable`, `engine_lost`, `target_unreachable`, `controller_busy`                                                           |
| Write permission      | `write_refused`, `write_hold`, `identity_mismatch`                                                                                     |
| Live values           | `tag_unreadable`, `tag_unwritable`, `bad_value`                                                                                        |

The exact message names the failed object and reason. Additional daemon and engine codes can pass through unchanged.
`sealed` means the operation would change [safety content of a safety-locked or signed controller](Python-project-reference#safety-content-on-a-sealed-controller): the message names that content and how the controller is sealed.
A transform operation refused before mutation leaves its current in-memory state intact, except `broken`, which abandons saving after a partial in-memory failure.

A controller-wide gate refusal changes nothing. A confirmed batch with failed tags raises `WriteFailed`,
not `Refused`. Its report retains successful `TagWrite` and failed `TagWriteFailure` records in order;
`code` is the first failure code. The batch is not atomic and successful writes are not rolled back.
For `OutcomeUnknown`, `tags` lists only the unconfirmed writes. A controller timeout includes
the whole `WriteReport`, including confirmed values and any hardware audit path. If the engine
answer was lost, `report` is `None` and every requested write is uncertain.
The controller may apply the write later. Never retry a batch automatically.

Workspace cleanup attempts every owned hold and watch. Cleanup failures and any body failure are
retained together in an exception group. A write interrupted with Ctrl+C keeps its confirmed failure
as the `KeyboardInterrupt` cause; only a fully successful batch receives a landed note.

[Project API](Python-project-reference) · [Target API](Python-target-reference) · [Model API](Python-model-reference)
