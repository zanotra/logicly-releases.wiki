# Check a change

Check a branch before you merge it or load it: validation, what changed against the baseline, and the specs on a target, in one report.

## Run a check

```sh
logicly check
```

```text
validate (version 1): pass

changes (version 1): pass
  info MainProgram/Main:1 changes.rung: XIC(LineRunning)OTE(Motor.Start); → XIC(LineRunning)XIO(Motor.Stop)OTE(Motor.Start);
  info tag LineRunning changes.tag: 1 writing and 3 reading uses
  info tag Motor changes.tag: 2 writing and 3 reading uses
  checked:
    - Rungs of every ladder routine, against 914c6c64c69b (the merge-base with main)
  not checked (a report compares rungs alone, and names each one that changed):
    - Structured text, function block and SFC routines
  not checked (changes compares routines):
    - Tag, data type and module declarations

rules (version 1): pass
  info tag MotorStart rules.unused-tag: No rung or line names MotorStart
  checked:
    - The whole project, with no standard: each defect rule at its default
    - What the change introduced, against 914c6c64c69b (the merge-base with main): a finding the baseline had is info
    - rules.latch-without-unlatch (warning): A bit a latch sets is cleared somewhere, by an unlatch or another write.
    - …
  not checked (the standard does not name it):
    - rules.tag-name: Every tag's name matches the standard's pattern.
    - rules.rung-comment: Rungs carry a comment.

test (version 1): not_run
  not checked (no target: name one with --target or check.target):
    - test

warn under the default profile: report c9ef287b12d7, clean at dc294c1
```

Each layer writes its own section. Read a section's `checked` and `not checked` lists to see what it covered: each point on its own line, and each reason said once above the points it covers. The validate section lists only what this project left unchecked; `logicly validate --help` lists what every validation covers, and `--json` and `--report` carry it. A layer not run says why, and is never a pass.

| Layer      | What it checks                                                                                                |
| ---------- | ------------------------------------------------------------------------------------------------------------- |
| `validate` | The tree, as [Validate and export](Validate-and-export) does. Always runs                                     |
| `changes`  | Every rung added, removed or modified against the baseline, and who reads and writes each tag those rungs use |
| `rules`    | The whole project against the [standard](Standards)'s rule settings, counting what the change introduced      |
| `test`     | Every spec under the spec roots, on the target `--target` or `check.target` names                             |

A validation finding leaves `rules` and `test` not run, so fix it first. One [Studio accepted](Validate-and-export#findings-studio-accepted) is a warning marked `accepted` instead, which no suppression silences, and leaves them to run. `changes` still runs, so you see what moved beside what is wrong.

To run the specs, start the daemon, load this tree onto the target, and name it:

```sh
logicly start
logicly target mode --target echo --set program
logicly download --project Conveyor --target echo
logicly target mode --target echo --set run
logicly check --target echo
```

The specs check a tree only on a target whose last load logicly recorded is of that tree, since their cases run on the program the target holds. Where the target was last loaded with another tree, or nothing records a load onto it, no case runs, and `test` fails under every profile with one `test.load` result naming the load and the `logicly download` that fixes it. A target loaded outside logicly, from Studio or by another checkout, has no recorded load, so its check fails this way until logicly downloads to it.

`check` exits `0` when the report passes or only warns, `1` when it fails, and `2` when no check could be made. See [check](CLI-check).

## Profiles

`check.profile` in [logicly.yaml](Files-and-configuration#check) decides what fails:

| Result                                             | `default`      | `strict`                                                              |
| -------------------------------------------------- | -------------- | --------------------------------------------------------------------- |
| A validation finding                               | fail           | fail                                                                  |
| A validation finding Studio accepted               | warn, exit `0` | fail                                                                  |
| A validation warning, such as a bit two OTEs write | warn, exit `0` | fail                                                                  |
| A rule's finding at `error`                        | fail           | fail                                                                  |
| A rule's finding at `warning`                      | warn, exit `0` | fail                                                                  |
| A spec case that failed                            | fail           | fail                                                                  |
| A target not loaded with this tree                 | fail           | fail                                                                  |
| A layer not run                                    | warn, exit `0` | fail, where `logicly.yaml` asks for that layer and no flag skipped it |

`check.target` asks for `test`. A rule's finding at `info` only informs. A section shows a severity the profile, `logicly.yaml` or the baseline changed, such as `(warning raised to error by profile strict)`.

The viewer and every other command still stop nothing on a validation warning, whatever the profile.

## Rules

`rules` runs in every check. With no standard, it runs logicly's defect rules at their defaults. A [standard](Standards) sets each rule's severity, turns one `off`, gives a pattern rule its options, and adds rules of its own.

| Rule                       | Finds                                                                                                            | Default              |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------- | -------------------- |
| `latch-without-unlatch`    | A bit an OTL latches that no rung or line unlatches or writes                                                    | warning              |
| `storage-reused`           | One storage bit or timer used by two one-shots or timers                                                         | warning              |
| `written-by-several-tasks` | A tag two tasks write                                                                                            | warning              |
| `unused-tag`               | A tag no rung or line names, itself or through an alias                                                          | info                 |
| `tag-name`                 | A tag whose name the standard's `pattern` does not match                                                         | warning, where named |
| `rung-comment`             | A rung with no comment: every rung, or with `rungs: writing-shared` each that writes a tag another program reads | warning, where named |
| `differs-between-projects` | An add-on instruction or data type that another project of the workspace holds differently                       | warning              |

The rules judge the whole tree. A finding the baseline already had counts as info, shown as `(warning lowered to info by the baseline)`, so a project newly written to a standard fails only on what a change adds. A finding is matched by its rule and what it is about, never by rung number, so inserting a rung moves nothing.

With nothing to measure against, every finding counts at its own severity, under every profile. That is so outside git, and wherever the baseline cannot be honoured: on the base branch itself, with no base branch or no history shared with it, a picked commit that is gone, or a last load no commit reproduces. HEAD would only stand in there, and a clean tree's every finding is one HEAD already had. `changes` is not run, saying why, so a check on `main` reads warn, never pass. To count only what is not committed yet, ask for HEAD: `--base HEAD`, `check.baseline: head`, or **Uncommitted changes** in the viewer.

`unused-tag` only informs, since an HMI or a message may read a tag no logic names. A write through an index that is a tag, or by an instruction logicly does not know, never counts as a conflict.

A rule reports only what it could check. Where a function block or SFC routine, or other logic Logicly does not read, may write a latched tag (any controller tag, or a tag of the program that holds that logic), `latch-without-unlatch` lists the latch under `not checked`, naming that logic, rather than warn of it:

```text
  not checked (logic not read may clear it: Diagnostics/Chart):
    - rules.latch-without-unlatch: Held, latched at MainProgram/Main:3.e1
```

`unused-tag` likewise calls no tag unused that such logic may name.

A standard that names a rule logicly does not have, an option a rule does not take, or a query it does not know stops the check with exit `2`, naming the line.

### Definitions that differ between projects

When a workspace holds several projects, such as an add-on instruction library and the projects that test it, `differs-between-projects` compares each add-on instruction and data type the checked project holds with the one of the same name in every other project of the workspace. Each pair that differs is one warning, naming both projects and what differs:

```text
  warning AOI:Debounce rules.differs-between-projects: Add-on instruction Debounce differs between LineB and Library: revision 0.9 against 1.0; routine Logic
```

It compares content, not files:

- Compared: revision, parameters, local tags and their defaults, members and their order, and the logic of each routine.
- Not compared: spacing, the case of a name, descriptions and comments.
- Not checked, and named in the coverage: logic Logicly does not read, such as a function block or SFC routine of an add-on instruction, and two function block diagrams that use the same variables in the same boxes, whose wiring Logicly does not compare.

To say which project the definitions come from, name it under `check.shared` in [logicly.yaml](Files-and-configuration#check). Each other project is then compared with that project alone, and its finding says which project is the source:

```text
  warning AOI:Debounce rules.differs-between-projects: Add-on instruction Debounce differs between LineB and Library, its source: revision 0.9 against 1.0; routine Logic
```

The source's own check lists every project whose copy differs from it. Projects that already differed at the baseline only inform, so updating the library warns in each project it leaves behind. The section's coverage names the projects compared with, and any that would not load. Simulation projects, and projects of another vendor, are not compared.

## Suppress a result

Write the reason in the rung's comment, so it moves with the rung:

```text
logicly: allow validate.duplicate-writer "the jog and run routines never run together"
```

Or, for a tag, a routine or the whole project, press **Allow** on the finding in [Review](Review-changes#allow-a-finding), or run [`logicly suppression add`](CLI-suppression):

```sh
logicly suppression add validate.duplicate-writer --tag Motor --reason "the jog and run routines never run together"
```

Either writes it to [`.logicly/suppressions.json`](Files-and-configuration#suppressions), which you commit. Each suppression names its project and kind and needs a reason. A suppressed result is listed under its section with that reason.

A validation error is never suppressed or lowered: fix it. A rung comment that tries, or gives no reason in double quotes, is reported as a `validate.suppression` warning on that rung, as is a suppression in the file whose day has passed or whose tag, routine or rule is gone.

## Check in CI

```sh
logicly check --skip test --base origin/main --report report.json
```

Keep `report.json` with the build. On GitHub, the logicly action does this for you: see [Check in GitHub Actions](Check-in-GitHub-Actions).

A hosted runner reaches no daemon, so skip `test` there: a check that names a target with no daemon running exits `2`. To run the specs too, run the whole check, without `--skip`, on a runner beside the daemon, or run only the specs there and merge the two jobs' reports: see [Run specs in CI](Run-specs-in-CI). Reports follow [report.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/report.schema.json).

## Result kinds

Each result has a kind, which `severities` in `logicly.yaml` and each suppression name.

| Kind                              | Layer      | Severity               | Meaning                                                                                                 |
| --------------------------------- | ---------- | ---------------------- | ------------------------------------------------------------------------------------------------------- |
| `validate.rung-syntax`            | `validate` | error                  | Rung text that does not parse                                                                           |
| `validate.reference`              | `validate` | error                  | A tag, member, module or alias target that is not there                                                 |
| `validate.arity`                  | `validate` | error                  | An instruction given too many or too few operands                                                       |
| `validate.operand-type`           | `validate` | error                  | An operand or part of an expression of a type the instruction does not take, or a write into a constant |
| `validate.expression`             | `validate` | error                  | A CPT, CMP, FAL or FSC expression Studio cannot read, or an operator it refuses                         |
| `validate.jsr-target`             | `validate` | error                  | A JSR or FOR to a routine its program lacks, or a JSR to its main routine                               |
| `validate.label`                  | `validate` | error                  | A JMP to a label its routine lacks, a label declared twice, or an LBL not first                         |
| `validate.sfc-target`             | `validate` | error                  | An SFR or SFP naming a routine that is not there or is not SFC                                          |
| `validate.duplicate-tag`          | `validate` | error                  | Two tags of one name in one scope                                                                       |
| `validate.data-type-layout`       | `validate` | error                  | A data type's hidden BOOL host out of place                                                             |
| `validate.language`               | `validate` | error                  | An instruction a rung cannot hold, only structured text or function block                               |
| `validate.renamed-mnemonic`       | `validate` | error                  | A mnemonic Logix renamed, in a project Studio refuses it in                                             |
| `validate.consumed-producer`      | `validate` | error                  | A consumed tag whose producer module is not in the project                                              |
| `validate.module-type`            | `validate` | error                  | A declaration of a module-defined type no module of the project defines                                 |
| `validate.stored-data`            | `validate` | error                  | Stored data Studio would drop on import, such as a member missing or misordered                         |
| `validate.structured-text-syntax` | `validate` | error                  | A structured-text statement Studio refuses, such as a missing `THEN` or an `EXIT` outside a loop        |
| `validate.structured-text-type`   | `validate` | error                  | A structured-text type Studio refuses, such as `IF Count THEN` or a number assigned to a string         |
| `validate.duplicate-writer`       | `validate` | warning                | A bit two or more OTEs write                                                                            |
| `validate.suppression`            | `validate` | warning                | A rung comment's `logicly: allow`, or a suppression in the file, that suppresses nothing                |
| `changes.rung`                    | `changes`  | info                   | A rung added, removed or modified, with its text before and after                                       |
| `changes.routine`                 | `changes`  | info                   | A structured text, function block or SFC routine that changed                                           |
| `changes.tag`                     | `changes`  | info                   | A tag a changed rung reads or writes, with every use of it                                              |
| `rules.<rule>`                    | `rules`    | the standard's         | A finding of one of logicly's rules: see [Rules](#rules)                                                |
| `rules.own.<rule>`                | `rules`    | the standard's         | A finding of a rule the standard defines, saying what its `says` says                                   |
| `test.case`                       | `test`     | info, warning or error | A case's verdict: a pass informs, a case not run warns, any other fails                                 |
| `test.spec`                       | `test`     | error                  | A spec that does not validate, so no case ran                                                           |
| `test.load`                       | `test`     | error                  | The target's last load is of another tree, or none is recorded, so no case ran                          |
