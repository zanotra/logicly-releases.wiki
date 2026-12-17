# Studio operations

These operations need a Windows engine with the required Studio version, SDK and activation.
The viewer and `logicly status` report availability and the reason when an operation is unavailable.

## When Studio is busy

Each engine runs one Studio job at a time, in the order they were asked for, from any workspace or client.
A job asked for while another runs waits its turn.

The command says where it waits and each stage it reaches on stderr. Its result goes to stdout:

```text
logicly: waiting its turn behind 1 job:
  busy: verify Conveyor since 2026-11-24T06:04:12.696Z
logicly: its turn has come
logicly: fetching
logicly: opening
```

`logicly status` lists each waiting job under its engine as `queued:`, after the one it is `busy:` with.
In the viewer, the status bar shows **Waiting behind 2 jobs** in place of a stage, and **Settings > Engines** lists the waiting jobs under **Waiting its turn**.
Ctrl-C, or **Cancel**, removes a waiting job from the queue.

## Import or export ACD

```sh
logicly explode /path/to/Conveyor.ACD
logicly implode --project Conveyor --acd -o Conveyor-reviewed.ACD
```

ACD import creates the same editable project tree as L5X import.
To keep ACD files in Git and review them as ladder text, see [Commit an ACD repository](Commit-an-ACD-repository).
Export validates the project first. Errors stop it.
Studio's import warnings for the ACD are listed after the export, under **Implode** in the viewer.

## Verify a project

Choose **Verify** in the project header, or:

```sh
logicly verify --project Conveyor --agent studio
logicly verify --project Conveyor --last
```

The first command validates, imports and compiles the project in Studio.
The second reads the last saved result.
**Build result stale** on Verify means the last result belongs to an earlier version of the project, even if verification failed. **Checking tree**, **Tree unread** and **Not watched** mean the viewer cannot confirm a match. Open Verify for the recorded verdict, any error and the build duration. If the Studio engine disconnects, the last result stays available while the viewer can still read the journal. Starting another build requires a connected engine.

Read Studio's warnings as well as the verdict. Studio may expose only one build error at a time, so fix it and verify again.

The result records the project hash and engine. After an edit, the viewer marks the result as belonging to an earlier tree.
Cancelling a verification records no verdict.

## Convert to another revision

Choose **Convert revision**, or:

```sh
logicly convert --project Conveyor --to 38 -o Conveyor-v38.L5X
```

Conversion exports a copy and leaves the source tree unchanged.
The requested major must be installed on the engine and at least 31.
Read the reported source and output revisions. Conversion alone does not verify the result.

A newer revision is Studio's own conversion.
Studio converts forward only, so a copy for an older revision is logicly's own:

1. logicly writes the copy down to the older revision.
   Below 36 it also writes renamed instructions the older way, MOV for MOVE.
2. That revision's Studio opens the copy and saves it.
   It drops what the older revision does not have, such as an attribute added later, and lists each in its import warnings.
3. Nothing checks that the copy builds at the older revision.
   The viewer marks it **Unchecked** and the CLI reports `Older: unchecked`.

![Convert revision after a copy to v36: Unchecked, and four Studio warnings](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/convert-older.png)

Before you use an older copy, open it in that revision of Studio, verify it, and read Studio's warnings for anything it dropped.

## Download to a target

A download replaces the controller program.
Check the target, engine and project in the download dialog. The controller must already be in Program mode.
Hardware needs an arm. All targets need a matching processor and revision.

Download stays disabled while the dialog refreshes the probe. When the last probe confirms Program mode, the dialog explains that the controller stays in that mode after a successful download.

**Download blocked** names the target and puts the reason and available recovery actions first. The address, last probe and selected project follow. When a validation finding blocks an unarmed emulator with no pairing mismatch, expand **Download details** for the workspace, engine, loaded and proposed programs and replacement warning. Hardware and ready downloads always show those details.

When validation blocks Download, the dialog groups the finding count, first diagnosis and recovery link under **Validation**. **Open finding** goes to the first problem, or **Review findings** opens Review when the location is unavailable. **Set to Program** opens a separate confirmation when offered. Reopen Download after resolving the problem. Neither action resumes the download.

Under **Loads**, **No validation findings** covers project validation only.
Open [Review](Review-changes) to check Rules and Specs. If you see **Validation unread**,
the viewer could not read the result. The server still validates the project before loading it.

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

The first engine the target lists that has Studio uploads the controller project for comparison.
`holds` means the program definitions match. Studio can change the export owner and software
version or fill in missing alias defaults and exchange IDs. A different controller firmware
revision, alias target or access setting still reports `differs`.
This operation neither replaces your project tree nor saves an ACD backup.
It is a point-in-time comparison and does not create a load record.

[Verify](CLI-verify) · [Convert](CLI-convert) · [Download](CLI-download) · [Upload and correlate](CLI-upload)
