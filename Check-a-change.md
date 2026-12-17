# Check a change

Check a branch before merging or downloading: validation, diff against your baseline, standard rules, and emulator test specs in one report.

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
  checked:
    - The whole project, with no standard: logicly's default rules
    - What the change introduced, against 914c6c64c69b (the merge-base with main): a finding the baseline had is info
    - rules.latch-without-unlatch (info): A bit a latch sets is cleared somewhere, by an unlatch or another write.
    - …
  not checked (no standard is assigned):
    - rules.unused-tag: Every tag the project declares is named by a rung or a line.
    - rules.tag-name: Every tag's name matches the standard's pattern.
    - rules.rung-comment: Rungs carry a comment.
    - rules.differs-between-projects: An add-on instruction or data type is the same in every project of the workspace that holds it.

test (version 1): not_run
  not checked (no target: name one with --target or check.target):
    - test

warn under the default profile: report c9ef287b12d7, clean at dc294c1
```

Each layer reports its own `checked` and `not checked` coverage (full validation coverage is in `logicly validate --help` and `--json`/`--report`). A skipped or unrun layer never counts as `pass`.

| Layer      | What it checks                                                                                 |
| ---------- | ---------------------------------------------------------------------------------------------- |
| `validate` | Static tree checks ([Validate and export](Validate-and-export)); always runs                   |
| `changes`  | Rungs added, modified, or removed vs. baseline, and every read/write of tags those rungs touch |
| `rules`    | Project checked against its assigned [standard](Standards) (or Logicly's default rules)        |
| `test`     | Specs under spec roots on `--target` or `check.target`                                         |

Validation errors stop `rules` and `test` (not `changes`); findings [Studio accepted](Validate-and-export#findings-studio-accepted) warn as `accepted` and do not stop them.

To include `test`, start the daemon and load this exact tree onto the target first:

```sh
logicly start
logicly target mode --target echo --set program
logicly download --project Conveyor --target echo
logicly target mode --target echo --set run
logicly check --target echo
```

`test` checks the workspace's load journal and runs only when Logicly's last recorded download to that target matches this exact tree. If the journal holds a different tree or no load record at all, `test` fails with `test.load` under every profile and prints the `logicly download` command to fix it. Because external downloads from Studio do not update Logicly's load journal, run **Correlate** if the controller may have been changed outside Logicly.

Exit codes: `0` pass/warn, `1` fail, `2` check could not run. See [CLI check](CLI-check).

## Profiles

`check.profile` in [logicly.yaml](Files-and-configuration#check) controls which results fail:

| Result                                   | `default`      | `strict`                                                       |
| ---------------------------------------- | -------------- | -------------------------------------------------------------- |
| Validation error                         | fail           | fail                                                           |
| Validation finding Studio accepted       | warn, exit `0` | fail                                                           |
| Validation warning (e.g. duplicate OTE)  | warn, exit `0` | fail                                                           |
| Rule finding at `error`                  | fail           | fail                                                           |
| Rule finding at `warning`                | warn, exit `0` | fail                                                           |
| Failed spec case or target tree mismatch | fail           | fail                                                           |
| Layer not run                            | warn, exit `0` | fail when configured in `logicly.yaml` and not skipped by flag |

`info` findings never fail. The viewer and other commands never block on validation warnings regardless of profile.

## Rules

`rules` runs on every check using the project's assigned [standard](Standards). Logicly's default rules run unless the standard names them, including when no standard is assigned. They find defects in any program, whatever the house style. The other rules depend on site policy, or on writes Logicly cannot see from an HMI, SCADA or a message, so they run only when a standard names them. A standard that names a rule sets its severity.

| Rule                       | Finds                                                                                             | Default             |
| -------------------------- | ------------------------------------------------------------------------------------------------- | ------------------- |
| `latch-without-unlatch`    | `OTL` bit with no unlatch or other write; `info` because an operator may reset it from an HMI     | info                |
| `storage-reused`           | Storage bit or timer reused by two one-shots or timers                                            | warning             |
| `written-by-several-tasks` | Tag written by multiple tasks (Logix only; omitted on Micro800)                                   | warning             |
| `unused-tag`               | Tag unused in logic (direct or alias); a tag only an HMI or message reads looks unused            | info, when named    |
| `tag-name`                 | Tag name not matching the standard's `pattern`                                                    | warning, when named |
| `rung-comment`             | Missing rung comment (all rungs, or `rungs: writing-shared` for rungs writing cross-program tags) | warning, when named |
| `differs-between-projects` | AOI, UDT, UDFB, or UDF differing from another project in the workspace                            | warning, when named |

A rule that does not run is listed under `not checked` with why: `no standard is assigned`, `the assigned standard does not name it`, or `the standard turns it off`.

**Baseline lowering:** Findings already present in the baseline lower to `info` (`(warning lowered to info by the baseline)`), matched by rule and subject rather than rung number so new rules only fail on new issues.

| Baseline state                             | `changes` layer        | Rule findings                           | Typical verdict |
| ------------------------------------------ | ---------------------- | --------------------------------------- | --------------- |
| Feature branch with valid base             | Runs                   | Pre-existing findings lowered to `info` | `pass` if clean |
| On `main` / outside Git / missing baseline | Not run                | Every finding counts at full severity   | `warn` at best  |
| `--base HEAD` / `check.baseline: head`     | Uncommitted edits only | Committed findings lowered to `info`    | `pass` if clean |

**Coverage honesty:** Rules never guess across unread logic (FBD, SFC, unknown instructions, or indirect-indexed writes). If unread logic could clear a latch or read a tag, `latch-without-unlatch` and `unused-tag` list it under `not checked` instead of flagging it:

```text
  not checked (logic not read may clear it: Diagnostics/Chart):
    - rules.latch-without-unlatch: Held, latched at MainProgram/Main:3.e1
```

An unknown rule, option, or query in a standard exits `2` naming the line.

### Definitions that differ between projects

When the project's standard names `differs-between-projects` and the workspace holds multiple projects of the same vendor (excluding simulations), `differs-between-projects` compares AOIs, UDTs, UDFBs, and UDFs by content (revision, parameters, local tags/defaults, member order, and routine logic; ignoring whitespace, casing, descriptions, and comments):

```text
  warning AOI:Debounce rules.differs-between-projects: Add-on instruction Debounce differs between LineB and Library: revision 0.9 against 1.0; routine Logic
```

Configure `check.shared` in [logicly.yaml](Files-and-configuration#check) to designate one authoritative source project; every other project compares against it alone:

```yaml
check:
  shared:
    add-on-instructions: Library
    data-types: Library
```

## Suppress a result

Suppress a warning in a rung comment (so it travels with the rung):

```text
logicly: allow validate.duplicate-writer "the jog and run routines never run together"
```

Or suppress for a tag, routine, or whole project via **Allow** in [Review](Review-changes#allow-a-finding) or [`logicly suppression add`](CLI-suppression):

```sh
logicly suppression add validate.duplicate-writer --tag Motor --reason "the jog and run routines never run together"
```

Commit [`.logicly/suppressions.json`](Files-and-configuration#suppressions). Validation **errors** cannot be suppressed: attempting to suppress one, omitting a quoted reason, or leaving an expired/orphaned suppression produces a `validate.suppression` warning.

## Check in CI

```sh
logicly check --skip test --base origin/main --report report.json
```

Pass `--skip test` on daemon-less hosted runners (see [Check in GitHub Actions](Check-in-GitHub-Actions)); for emulator specs in CI or splitting/merging jobs, see [Run specs in CI](Run-specs-in-CI). Reports follow [report.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/report.schema.json).

## Result kinds

Use these dotted names when reading reports, configuring `check.severities` (`validate.duplicate-writer` only; validation errors, `validate.suppression`, `rules.*`, `changes.*`, and `test.*` are refused there, see [Check configuration](Files-and-configuration#check)), or adding [suppressions](#suppress-a-result) (`rules.*` findings and `validate.duplicate-writer`, never validation errors or `validate.suppression`):

| Kind                        | Layer      | Severity      | Meaning                                                                                                                   |
| --------------------------- | ---------- | ------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `validate.<rule>`           | `validate` | error         | Any static validation error (18 rules; full list in [What validation checks](Validate-and-export#what-validation-checks)) |
| `validate.duplicate-writer` | `validate` | warning       | A bit written by two or more OTEs                                                                                         |
| `validate.suppression`      | `validate` | warning       | Invalid, expired, or unmatched rung-comment or file suppression                                                           |
| `changes.rung`              | `changes`  | info          | Ladder rung added, removed, or modified                                                                                   |
| `changes.routine`           | `changes`  | info          | Structured text, FBD, or SFC routine modified                                                                             |
| `changes.tag`               | `changes`  | info          | Tag read/written by changed rungs                                                                                         |
| `rules.<rule>`              | `rules`    | per standard  | Built-in rule finding ([Rules](#rules))                                                                                   |
| `rules.own.<rule>`          | `rules`    | per standard  | Custom rule finding defined in the project's standard                                                                     |
| `test.case`                 | `test`     | info/warn/err | Case verdict (`pass` = info, `not-run` = warning, others = error)                                                         |
| `test.spec`                 | `test`     | error         | Spec failed validation; no cases ran                                                                                      |
| `test.load`                 | `test`     | error         | Target's last recorded load does not match this tree; no cases ran                                                        |
