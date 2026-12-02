# Commit an ACD repository

Keep ACD files in Git and review each change as ladder text.
When you add an ACD, Logicly exports it through Studio and writes the project tree beside it.
The commit then holds both: the ACD, and the tree that `git diff` and code review can read.

ACD import needs a Windows engine with Studio and its SDK on your machine.
Logicly never sends an ACD to a hosted service.

## Set up a repository

Run this once in each clone, from anywhere inside it:

```sh
logicly workspace add .
logicly git install-hooks
```

The repository must be inside a Logicly [workspace](Workspaces-and-projects), and `logicly` must be on the `PATH` Git uses.
`install-hooks` adds these lines to `.gitattributes`, which you commit so every clone shares them:

```text
*.[Aa][Cc][Dd] filter=logicly-acd binary
**/RSLogix5000Content/**/Routines/*.xml diff=logicly-ladder
```

It also defines the filter and the ladder diff in the repository's own Git config, and writes a `pre-commit` hook.
Run again, it changes nothing.
If the repository already has a `pre-commit` hook, Logicly leaves it alone and prints the line to add to it.

## Commit an ACD

Save the project in Studio, then add and commit it as usual:

```sh
git add "Line 1/Conveyor.ACD"
git commit -m "Run the motor while the line is stopped"
```

`git add` exports the ACD and writes its tree beside it, here `Line 1/Conveyor/`.
The commit stages that tree with the ACD, and with it `accepted-findings.json` where the ACD holds findings Studio accepted: see [Findings Studio accepted](Validate-and-export#findings-studio-accepted).
An export takes as long as Studio takes to open the ACD.

`git commit -a`, `git add .` and `git add` of a folder work too.
A file the new export no longer holds, such as a routine you deleted in Studio, stays in the tree after `git add`, and the commit removes it.

| You did                                 | The commit holds                 |
| --------------------------------------- | -------------------------------- |
| Edited and saved in Studio              | The new ACD and the changed tree |
| Saved again in Studio with no edit      | Nothing: Git sees no change      |
| Edited the tree by hand, then added ACD | Nothing: the commit is refused   |

The repository grows by one ACD for each real change, since Git stores the ACD itself.
A save with no edit adds nothing, except in a project with source-protected content: the tree cannot show that content is unchanged, so every save of that ACD is committed.

## Add hooks to a repository that already holds ACDs

After `logicly git install-hooks`, give each ACD its tree, then commit:

```sh
git add --renormalize "Line 1/Conveyor.ACD"
git add "Line 1/Conveyor"
git commit -m "Add the Conveyor tree"
```

## Rename an ACD

Move the ACD and its tree together, and the commit goes through:

```sh
git mv "Line 1" "Line 2"
```

An ACD moved without its tree is refused at commit. Run `git add --renormalize` on it at its new path to write the tree there, and remove the old tree yourself.

## Review a change

```sh
git diff -- "Line 1/Conveyor"
git show HEAD
git log -p -- "Line 1/Conveyor/RSLogix5000Content/Programs/MainProgram/Routines/Main.xml"
```

Ladder routines diff as rung text: each rung's comment as `//` lines, then its text, with a blank line between rungs.
A rung the text cannot hold, such as one of another rung type, diffs as its XML.

```diff
 // Seal the line in until the stop button is pressed.
 [XIC(StartPressed) ,XIC(LineRunning) ]XIO(Motor.Stop)OTE(LineRunning);

-XIC(LineRunning)OTE(Motor.Start);
+XIO(LineRunning)OTE(Motor.Start);
```

The viewer's [Review changes](Review-changes) works on the tree too.

## What the tree leaves out

Studio encodes source-protected content afresh at every export, so the tree replaces it with a marker and `git add` names each component it stripped.
The ACD keeps the protected content. The tree cannot be imploded back into a project that has any.

Each export records the Studio project and export revisions in `RSLogix5000Content/export-options.yaml`.

## When Git refuses

A failed export fails `git add`: Git stages nothing, the tree stays as it was, and the message names the ACD and the reason. Where another program holds the tree while it is replaced, the old tree can fail to go back; the message then names the folder beside the tree it is kept in.

| Message                                                  | What to do                                                                                                                              |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `... exported it without the Dependencies metadata ...`  | Export through Logix Designer SDK 2.2 or later. To commit anyway, run `logicly git install-hooks --unsafe-skip-dependency-check`        |
| `the tree ... was not written, since it holds edits ...` | Commit your tree edits on their own, or discard them, then `git add --renormalize` the ACD                                              |
| `the tree ... is not what ... exports`                   | The tree changed after `git add`, or the ACD moved without it. Commit tree edits apart from the ACD, or `git add --renormalize` the ACD |
| `nothing records what it exports`                        | `git add --renormalize` the ACD                                                                                                         |
| `... is in no logicly workspace ...`                     | Run `logicly workspace add` on the repository                                                                                           |
| `... so what was not put back is kept in ...`            | Close what holds the tree, move what that folder holds back into the tree's folder, delete the folder, then `git add` the ACD again     |

A tree that `--unsafe-skip-dependency-check` let through records `unsafe_skip_dependency_check: true` in its `export-options.yaml`.

[git command](CLI-git) · [Studio operations](Studio-operations) · [Review changes](Review-changes)
