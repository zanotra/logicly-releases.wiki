# Studio operations

These operations need a Windows engine with the required Studio version, SDK and activation.
The viewer and `logicly status` report availability and the reason when an operation is unavailable.

## Import or export ACD

```sh
logicly explode /path/to/Conveyor.ACD
logicly implode --project Conveyor --acd -o Conveyor-reviewed.ACD
```

ACD import creates the same editable project tree as L5X import.
To keep ACD files in Git and review them as ladder text, see [Commit an ACD repository](Commit-an-ACD-repository).
Export validates the project first. Errors stop it.

## Verify a project

Choose **Verify** in the project header, or:

```sh
logicly verify --project Conveyor --agent studio
logicly verify --project Conveyor --last
```

The first command validates, imports and compiles the project in Studio.
The second reads the last saved result.
Read Studio's warnings as well as the verdict. Studio may expose only one build error at a time, so fix it and verify again.

The result records the project hash and engine. After an edit, the viewer marks the result as belonging to an earlier tree.
Cancelling a verification records no verdict.

## Convert to a newer revision

Choose **Convert revision**, or:

```sh
logicly convert --project Conveyor --to 38 -o Conveyor-v38.L5X
```

Conversion exports a copy and leaves the source tree unchanged.
The requested major must be installed, at least 31, and not lower than the project's revision.
Read the reported source and output revisions. Conversion alone does not verify the result.

## Download to a target

A download replaces the controller program.
Choose the intended project and target, then confirm their identities in the viewer's download dialog.
Hardware needs an arm. All targets need Program mode and a matching processor/revision.

For an already prepared Echo target and [simulation project](Simulation-projects):

```sh
logicly target mode --target echo --set program
logicly download --project ConveyorSim --target echo
logicly target mode --target echo --set run
```

Validation runs first. The successful load is recorded with the project hash and Git provenance.
A download leaves the controller in Program mode. Starting it is a separate action.
Failed or cancelled downloads do not create a successful load record.

```sh
logicly download --project ConveyorSim --target echo --last
```

## Compare the controller with the project

Choose **Correlate** beside the target's load status, or:

```sh
logicly upload --project ConveyorSim --target echo
```

The engine uploads the controller project for comparison.
`holds` means it matches; `differs` means it does not.
This operation neither replaces your project tree nor saves an ACD backup.
It is a point-in-time comparison and does not create a load record.

[Verify](CLI-verify) · [Convert](CLI-convert) · [Download](CLI-download) · [Upload and correlate](CLI-upload)
