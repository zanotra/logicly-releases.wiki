# Review changes

Review an agent's change before you merge it or load it: what it changed, whether it still validates, and how the specs ran, on one page.
The viewer reads Git. Use your terminal or agent to commit, branch, merge or resolve conflicts.

## Open the Review page

Click **Review** on the activity rail or the finding count in the status bar. The page opens as a tab.

In the status bar, **No load recorded** means Logicly has no recorded download for the selected target. **Load recorded** means the last recorded download matches the tree shown. **Engine up** or **Engine connected** describes the engine connection. **Checking engine** appears while the workbench waits for its first response. If the workbench disconnects or its version differs from the daemon, the engine status reads **unknown**. Neither status confirms what is running on the controller. Open the load or server icon for details. **More status** reveals controls that do not fit.

Start with the verdict. The link under it names the routine and rung, such as `MainProgram/IOMap · Rung 2`. It takes you straight to the reported rung and selects the instruction when the finding names one. For an added or modified rung, click the drawing to go to the same place. The preview uses the source in the report. The full ladder shows the project as it stands now.

For an instruction, **Selection** leads with the instruction text when available. Expand the rung address for the element reference and full source. When space is tight, opening **Selection** temporarily folds the project tree. Press **Alt+[** or choose **Project** to bring it back.

The **Selection** panel shows the validation errors for the selected instruction. Select a whole rung to see all its errors. For a reference error, follow the link to the project’s tags or variables, or to the instruction definition, and check the name and scope. The baseline label describes the edit. Red counts in the project tree, activity rail and status bar mark validation errors.

**Review incomplete** means skipped checks are the only reason for a warning. Check each **Not run** reason under **Checks**. With details hidden, the warning names the skipped checks.

For a duplicate writer warning, expand **Writer locations** for the full list reported by the daemon. Cases from the same run share one **Open run** link. If a failed check names only the spec, Review looks for a single matching case in the finished run. When the failed step recorded a comparison, Review shows the expected and actual values beside the spec.

**Blocked by validation** means Rules or Specs could not run. Resolve the validation errors and run the check again. **View standard** opens the project’s rules.

A failed spec takes priority over a warning. Use **Open run** to see the recorded result when a run is available.

Return to the **Review** tab to pick up where you left off. **Hide details** folds the checks and object lists. Use **Show details** to read them again. Running a check opens the details.

![The Review page for a change that validates, with its specs passed](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-pass.png)

| Part                   | What it shows                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------------- |
| Branch                 | The branch, and what it shows: **Changes since main** on a branch. Click it to show something else |
| Tree                   | The tree checked: its short commit, or **Dirty** for local edits                                   |
| **Run check**          | Runs the check, specs included, on the tab's target                                                |
| Verdict                | The result under the current profile, matching `logicly check --target`                            |
| Checks                 | One step per layer: its mark and what it found, or **Not run** and why                             |
| Changed                | One row per routine and tag the change touched, with its rung changes or its writes and reads      |
| Not in this change     | What the layers said of objects the change did not touch                                           |
| Suppressed elsewhere   | Each suppression that kept a finding from counting where no changed row shows it, with **Remove**  |
| Unchecked instructions | Each instruction validation does not know, with its uses. Click one for them                       |
| Specs                  | Each spec case, its verdict and the run that ran it                                                |

Validate, Changes, and Rules refresh automatically when the tree or baseline changes. Specs run only when you click **Run check** (or run `logicly check` in a terminal, which updates the open page live). Editing a spec or fragment leaves Specs showing **Not run for these specs** until the next check; if the target's last recorded load does not match this tree, Specs fails with **Not this tree** and shows the `logicly download` command to fix it (see [Check a change](Check-a-change#run-a-check)).

![A check under way: Validate clean, Changes running and Specs waiting](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-steps.png)

Full `not checked` coverage lives in `logicly check`'s output and JSON report. The Review page always compares against the baseline you select in the viewer, overriding `check.baseline` in `logicly.yaml`.

## Read a change

When **Not in this change** contains only notes, expand its note count first. One object can have several notes.

Under **Not in this change**, objects with warnings or errors keep their own rows.
When several unchanged objects have only notes, expand a finding such as **Unused tag**
to see the objects it covers. An object can appear under several findings.

With five or more objects in an open group, press **Tab** from its heading to reveal a skip button.
Press **Enter** to move to the next heading or object, or **Tab** again to read the group.
**Skip to end of table** moves past the last group. Skipping leaves the group open.

Write and read counts on referenced tags are current project totals, even when only one rung changed. Hover over a count for a reminder. A reference alone does not establish that the tag definition changed.

Click any row to inspect its rung changes and findings (routines show `+` added, `~` modified, and `−` removed rungs; tags show read/write counts, with program tags labeled `Program:Tag` and instruction operands labeled `Definition.Tag`). Click a tag to open its references. For a tag marked **Undeclared**, click its name to open the first reported use in the ladder. The routine owns the finding, so it counts once. Click any finding to jump to its rung, structured-text line, or file.

![A rung that writes an undeclared tag: Validate fails, and Specs are not run](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-finding.png)

- **Validate:** Errors fail the change and leave Rules and Specs **Not run**; [Studio-accepted](Validate-and-export#findings-studio-accepted) findings show as **Accepted** and block nothing.
- **Rules:** Pre-existing baseline findings show as notes; newly introduced findings count at your [standard's](Standards) severity ([Rules](Check-a-change#rules)).

![A latch the change added that nothing unlatches: Rules warns on the tag's row](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-rule.png)

Specs run against the tab's target; if none is registered, click **Targets** to add or select one.

![Specs not run because no target is registered](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-no-target.png)

The **Tree** button shows the short commit or **Dirty** for local edits. Open it for the exact revisions and check profile. **Strict profile** also appears beside the verdict when active. **Checks** groups Rules and Specs when both share a blocker. Expand an object for its findings and source links. When a changed object has the finding shown in the headline, its expanded row gives the exact source link. Choose **Code** beside that link for the diagnostic identifier. A missing tag, for example, can be reported on the instruction that uses it. **Clean** in Checks means the check passed without findings. **Checks** lists any checks that did not run.

When neither a repository nor a spec folder is available, **Checks** groups **Changes and Specs** on one line. The row names the missing inputs. Expand **Not run** to see what each check needs and where Workbench looked for specs.

## Allow a finding

A rule's finding, or a validation warning, that you have decided does not count here can be allowed, with your reason:

1. Open its row and click **Allow** at the end of the finding.
2. Pick **Where** it holds: on the tag, in the routine, or anywhere in the project.
3. Give the **Reason** a reviewer reads beside it, and, optionally, the last day it holds in **Until**.
4. Click **Allow**.

![Allowing a latch on the Motor tag, with its reason](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-allow.png)

The finding stops counting, and its row says **1 suppressed**, the reason listed under it. The suppression is written to [`.logicly/suppressions.json`](Files-and-configuration#suppressions), which you commit with the change. For one rung alone, the dialog gives the line to put in the rung's comment instead. A validation error is never allowed: fix it.

To take a suppression out, click **Remove** beside it: on its row, under **Suppressed elsewhere** for one held anywhere in the project or on an object the change did not touch, or under its rule on the [Standard](Standards) page. One a rung's comment writes is taken out by editing the comment. In a Git checkout, **Allow** and **Remove** use that checkout's project and suppression file. A derived project inherits its source project's suppressions. Open the source project to change them.

## Open a routine

Click a routine's name. Its ladder opens in another tab with **Changes** on, and each finding sits on its rung.
**Review** on the activity rail returns to the page.

![A routine opened from the Review page, its finding on the added rung](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/review-routine.png)

## Show ladder changes

1. Open a ladder routine.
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

On a feature branch, Review defaults to **Changes since main** (commits plus uncommitted edits). On the base branch itself there is no branch diff, so every finding counts at full severity; click **Show uncommitted changes** to inspect only uncommitted edits.

The baseline picker counts changed files. A detected rename counts once. Review counts objects.
For example, a change to one routine file can appear as four objects in Review if the edited rung refers to three tags.

Click the baseline picker beside the branch (or in the status bar) to switch:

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

For a file or a Structured Text routine, choose **Changes** beside the file path. Choose it again to return to the source. The filename is in bold. For Structured Text, the program and routine appear above the path.

Append `#changes` to a file or routine link to open its comparison. For a file, the address keeps `#changes`. If you opened the comparison from a highlighted line, turning it off returns to that line. For a routine, the browser tab remembers **Changes** as you move between routines.

Without a Git repository, **Changes** is disabled. If you followed a comparison link, you can still turn off **Changes** to read the file.

In a file's source, click a line number or choose **Line** and enter a number. Choose **Go** to jump there or **Copy link** to share that line. For Markdown, choose **Source** first. If a file is missing, open its nearest available folder. **Browse workspace files** opens the workspace root. If Git shows it was removed, **Changes** shows what it held.

Added lines have `+`. Removed lines have `−`. The signs and line numbers stay visible as you scroll sideways.
When there are several edits, choose **Next change** or **Previous change**. With focus inside the comparison, type `]c` or `[c` to move between edits. The controls show the edit number and line. **Baseline line** identifies a line in the earlier version. For simple one-line replacements, the comparison highlights the changed text within each line.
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
