# Review changes

Review an agent's change before you merge it or load it: what it changed, whether it still validates, and how the specs ran, on one page.
The viewer reads Git. Use your terminal or agent to commit, branch, merge or resolve conflicts.

## Open the Review page

Click **Review** on the activity rail. The page opens as a tab.

![The Review page for a change that validates, with its specs passed](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-pass.png)

| Part                   | What it shows                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------------- |
| Branch                 | The branch, and what it shows: **Changes since main** on a branch. Click it to show something else |
| Tree                   | The tree checked, and **Clean at** a commit or **Dirty**                                           |
| **Run check**          | Runs the check, specs included, on the tab's target                                                |
| Verdict                | **PASS**, **WARN** or **FAIL**: what `logicly check --target` would exit with, under the profile   |
| Checks                 | One step per layer: its mark and what it found, or **Not run** and why                             |
| Changed                | One row per routine and tag the change touched, with a column per layer                            |
| Not in this change     | What the layers said of objects the change did not touch                                           |
| Suppressed elsewhere   | Each suppression that kept a finding from counting where no changed row shows it, with **Remove**  |
| Unchecked instructions | Each instruction validation does not know, with its uses. Click one for them                       |
| Specs                  | Each spec case, its verdict and the run that ran it                                                |

Validate, Changes and Rules are read again whenever the tree or the baseline changes.
Specs run only when you click **Run check**, or when `logicly check` runs in a terminal; the open page shows that check's specs without a reload.
A spec, or a fragment one uses, edited since that check leaves the Specs step **Not run for these specs** until the next.
While a check runs, each step waits, spins while its layer works, then shows its mark: pass, warn, fail or not run. The Specs step counts its cases as they settle; click it to watch the run.
Specs check this tree only on a target whose last load logicly recorded is of it. Where the target was last loaded with another tree, or none is recorded, as for a target loaded from Studio, no case runs: the Specs step fails, says **Not this tree**, and the line under it names the load and the `logicly download` that fixes it.

![A check under way: Validate clean, Changes running and Specs waiting](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-steps.png)
What each layer did not check is in the report `logicly check` prints and writes, not on the page.
The page always compares against the baseline you pick, even where `check.baseline` in [logicly.yaml](Files-and-configuration#check) names another for `logicly check`.

## Read a change

Click a row to see its rung changes and every result on them. Its icon says what it is: a routine, a routine of an Add-On Instruction, a tag or a program. A routine's program is named beside it.
Click a tag's name to open its references. A program tag is named `Program:Tag` and opens in that program's scope; a controller tag has its bare name.
Its validation warnings stay on the scoped row. A bare tag suppression appears on every changed scope whose tag it matches.
Click a result to open where it is: its rung or instruction, the line's structured-text routine, or the file of one on no rung, such as a duplicate tag.
Every finding in the project is on the page, so **Review** on the activity rail carries their count. See [Validate and export](Validate-and-export#read-findings).
A routine's **Change** is `+` added, `~` modified and `−` removed rungs; a tag's is how many uses write and read it. A use that reads and writes counts in both.

![A rung that writes an undeclared tag: Validate fails, and Specs are not run](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-finding.png)

A validation finding fails the change and leaves Rules and Specs **Not run**: fix it first. One [Studio accepted](Validate-and-export#findings-studio-accepted) is marked **Accepted**, counted apart in the Validate column, and blocks nothing.

A rule's finding sits on the row of the tag or routine it is about, in the Rules column, and says what the rule found. One the baseline already had is a note, so an older project shows its findings without failing the change; one the change brought in counts at the severity the [standard](Standards) gives it. See [Rules](Check-a-change#rules).

![A latch the change added that nothing unlatches: Rules warns on the tag's row](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-rule.png)

Specs run on the tab's target. With none, the page says so; click **Targets** to register or pick one.

![Specs not run because no target is registered](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-no-target.png)

## Allow a finding

A rule's finding, or a validation warning, that you have decided does not count here can be allowed, with your reason:

1. Open its row and click **Allow** at the end of the finding.
2. Pick **Where** it holds: on the tag, in the routine, or anywhere in the project.
3. Give the **Reason** a reviewer reads beside it, and, optionally, the last day it holds in **Until**.
4. Click **Allow**.

![Allowing a latch on the Motor tag, with its reason](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-allow.png)

The finding stops counting, and its row says **1 suppressed**, the reason listed under it. The suppression is written to [`.logicly/suppressions.json`](Files-and-configuration#suppressions), which you commit with the change. For one rung alone, the dialog gives the line to put in the rung's comment instead. A validation error is never allowed: fix it.

To take a suppression out, click **Remove** beside it: on its row, under **Suppressed elsewhere** for one held anywhere in the project or on an object the change did not touch, or under its rule on the [Standard](Standards) page. One a rung's comment writes is taken out by editing the comment. A project made from another follows that one's suppressions, so offers neither **Allow** nor **Remove**.

## Open a routine

Click a routine's name. Its ladder opens in another tab with **Changes** on, and each finding sits on its rung.
**Review** on the activity rail returns to the page.

![A routine opened from the Review page, its finding on the added rung](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-routine.png)

## Show ladder changes

1. Open a routine.
2. Turn on **Changes** at the end of the routine's tab bar.
3. Hover **Changes** to see how many rungs were added, modified and removed, and against which baseline.
4. With the ladder focused, press `]` then `c` for the next change, or `[` then `c` for the previous one.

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

## Choose what to compare

On a branch, the page shows everything the branch changed since it left the base branch, as a pull request would: commits and uncommitted edits alike.

On the base branch itself there is no change to measure, so **Changed** says why, and every finding counts, as `logicly check` counts it there. Click **Show uncommitted changes** beside it to compare what is not committed yet. The project tree and a routine's ladder still mark your uncommitted edits: they show what differs from the last commit, while the page's report counts what a change introduced, and on the base branch there is none until you ask for uncommitted changes.

To show something else, click **Changes since main** beside the branch on the Review page, or the arrow beside the branch in the status bar.

| Choice                     | Shows                                                          |
| -------------------------- | -------------------------------------------------------------- |
| **Changes since main**     | Everything this branch changed. Not offered on the base branch |
| **Uncommitted changes**    | Only what is not committed yet                                 |
| **Since echo's last load** | What moved since the commit last downloaded to that target     |
| **Since a commit…**        | What moved since a commit you pick                             |

![The picker on the Review page](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-baseline.png)

**Since a commit…** lists the branch's commits. Type to search them by subject or hash, or type any hash, tag or branch and choose **Use** it. A tag or branch is kept as the commit it named, so it stays put when the tag or branch moves.

![The branch's commits, searched by subject](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-baseline-commits.png)

The choice is shared by the workspace and survives a daemon restart.
If Git cannot find what you chose, the tree marks uncommitted changes, the picker says why, and the page compares nothing until you choose again.
A last load made from dirty files cannot be reproduced by a commit.

## Open other changes

The project tree and the file tree mark every changed object and file, including data types, modules and specs.
Select a marked object, or double-click a marked file, to open its comparison.

Files stored through a Git filter, such as Git LFS, are compared as a checkout writes them. Logicly runs your Git, so the filter's tool must be installed. If Git cannot find it, the error names the PATH Git ran with.

## Read a text comparison

Added lines have `+`. Removed lines have `−`.
Long unchanged sections are folded. Expand either end to reveal more context.
Ladder routines show the same comparison as rungs or as text: switch with **Text**, beside **Changes** in the tab bar. With **Changes** off, **Text** shows the file as it is.

Conflicted files show Git conflict markers. Resolve them in your editor or agent before continuing.
A conflicted ladder file is available as text until it can be parsed again.

## Terminal comparisons

```sh
logicly check --target echo
logicly changes
logicly changes MainProgram/Main --against HEAD
logicly changes --at <new-commit> --against <old-commit>
logicly changes --against last-load --target echo
```

These command options do not change the viewer's baseline.
Visual review does not replace validation, Studio verification or behavior testing.

[Check a change](Check-a-change) · [Changes command](CLI-changes) · [Validate and export](Validate-and-export)
