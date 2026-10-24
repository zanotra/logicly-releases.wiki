# Review changes

Compare the current project with a Git baseline before exporting or loading it.
The viewer reads Git history. Use your terminal or agent to commit, branch, merge or resolve conflicts.

## Show ladder changes

1. Open a routine.
2. Turn on **Changes** in the ladder toolbar.
3. Use **Next change** and **Previous change** to move through the routine.

![A comment edit highlighted against the Conveyor baseline](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/changes.png)

| Mark             | Meaning                                             |
| ---------------- | --------------------------------------------------- |
| **A**, green     | Added rung or instruction                           |
| **M**, amber     | Modified rung, operand or comment                   |
| **Removed**, red | Content from the baseline that is no longer present |

Choose **Show baseline rung** to read the previous version below a modified rung.
Comment-only edits count as changes.
Inserted rungs do not make every later rung appear modified.

Current rungs retain selection, pins and online values.
Baseline rungs are historical pictures and have no live values.

## Choose a baseline

Click **Pick the baseline** beside the branch in the status bar.

| Baseline             | Use it for                                              |
| -------------------- | ------------------------------------------------------- |
| Base branch          | The full branch change, including commits already made  |
| HEAD                 | Uncommitted work                                        |
| A selected commit    | Comparison with a specific checkpoint                   |
| A target's last load | Changes since the commit last downloaded to that target |

The baseline is shared by the workspace and survives a daemon restart.
On the base branch, the default is HEAD.
If Git cannot find the requested baseline, the viewer explains the fallback.
A last load made from dirty files cannot be reproduced by a commit.

## Use the Git panel

Open the project panel's **Git** tab.
It groups objects under **Staged**, **Changes**, **Untracked** and, when needed, **Conflicts**.
Select a routine to open its ladder comparison. Other objects open a text comparison.

Expand **Commits** to browse history, including merge lanes and upstream differences.
Open a commit to compare its objects with its first parent.
Use its menu to copy the hash or message, or choose **Set as baseline**.

Ahead and behind counts reflect the last Git fetch. Logicly does not fetch automatically.

## Read a text comparison

Added lines have `+`. Removed lines have `−`.
Long unchanged sections are folded. Expand either end to reveal more context.
Ladder routines provide **Ladder** and **Text** views for the same comparison.

Conflicted files show Git conflict markers. Resolve them in your editor or agent before continuing.
A conflicted ladder file is available as text until it can be parsed again.

## Terminal comparisons

```sh
logicly changes
logicly changes MainProgram/Main --against HEAD
logicly changes --at <new-commit> --against <old-commit>
logicly changes --against last-load --target echo
```

These command options do not change the viewer's baseline.
Visual review does not replace validation, Studio verification or behavior testing.

[Changes command](CLI-changes) · [Validate and export](Validate-and-export)
