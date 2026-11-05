# Validate and export

Validate after each complete edit. Export only when the project has no blocking findings.

## Read findings

Click the finding count in the status bar, or **Review** on the activity rail, whose icon carries the same count.
The [Review page](Review-changes) lists every finding under the routine, tag or program it is on.
Click one to open its rung or instruction, its structured-text routine, or the file of a finding on no rung.

On a routine's ladder, **Next finding** and **Previous finding** step through the project's findings on rungs, from routine to routine, without going back to the page.
With the ladder focused, press `]` then `f`, or `[` then `f`.

![A misspelled tag marked on its rung in the Conveyor ladder, with the finding steps in the tab bar](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/findings.png)

```sh
logicly validate --project Conveyor
```

Each finding names its location, rule and message.
Fix the issue in the project files, then validate again.
The screenshot shows a deliberate misspelling of `LineRunning` in the demo.

## What validation checks

| Rule                | Checks                                                                                       |
| ------------------- | -------------------------------------------------------------------------------------------- |
| `rung-syntax`       | Ladder text structure                                                                        |
| `reference`         | Supported tag, member, array, bit, alias and module references                               |
| `arity`             | Instruction operand counts                                                                   |
| `operand-type`      | Known operand types, constant operands and writes to constant tags, SFR steps and SFP states |
| `language`          | Instructions used in an unsupported routine language                                         |
| `renamed-mnemonic`  | Mnemonics Logix renamed, in a project at 36 or later                                         |
| `jsr-target`        | Called routine names                                                                         |
| `label`             | JMP labels, labels declared once, and each LBL first on its rung                             |
| `sfc-target`        | The SFC routine each SFR and SFP names                                                       |
| `duplicate-tag`     | Duplicate declarations within a scope                                                        |
| `consumed-producer` | The producer module each consumed tag names is in the project                                |
| `module-type`       | A module of the project defines each module-defined type in use                              |
| `data-type-layout`  | Hidden BOOL storage layout in data types                                                     |
| `stored-data`       | Stored data in the layout Studio imports: every member in order, a string as its text        |
| `duplicate-writer`  | Multiple OTE writers to a bit. This is a warning                                             |

Errors block export, Studio verification, download and test execution.
Duplicate-writer warnings remain visible but do not block those operations.

## Read the coverage statement

Every report ends with its coverage: a **Checked** list, then each **Not checked** list under the reason its points were left.
The last of them name this project's instructions validation does not know and the data types whose member paths it could not check.
In the viewer, click the **Validate** cell on the Review page.
Below its tables, the page lists each instruction validation does not know under **Unchecked instructions**; click one for its uses, each opening its rung.

```text
Checked:
- Rung syntax
- …
Not checked (an Echo run or Studio verification checks these):
- Runtime behaviour and timing
- …
```

Validation does not establish runtime behavior or timing. It does not fully check expression evaluation, module configuration, FBD, SFC or structured-text statement syntax.
It also leaves other items listed by the installed version unchecked.

Keep the coverage statement with an exported project.
Use Studio verification and behavior tests for checks beyond static validation.

## Export the project

Choose **Implode or explode** in the viewer, then select L5X or ACD where available.

![The Implode or explode menu: L5X and ACD under Implode, Replace Conveyor and Add a project under Explode](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/implode-or-explode.png)

Or run:

```sh
logicly implode --project Conveyor -o Conveyor-reviewed.L5X
```

For ACD output:

```sh
logicly implode --project Conveyor --acd -o Conveyor-reviewed.ACD
```

ACD export requires a Windows engine with Studio and its SDK.
Studio imports the tree to save the ACD, and lists anything it ignored or flagged as import warnings: the viewer counts them under **Implode or explode**, with the details beside the count, and the command lists them after its report. They do not stop the export.
Both formats run validation before export. There is no option to skip it.

## Understand the three checks

| Check    | What it tells you                                        |
| -------- | -------------------------------------------------------- |
| Validate | The project passes Logicly's documented static checks    |
| Verify   | Studio accepts and compiles the project                  |
| Test     | The running program met the sampled conditions in a test |

Logicly is not a safety system. These checks support, rather than replace, your commissioning process.

[Validation command](CLI-validate) · [Export command](CLI-implode) · [Studio operations](Studio-operations)
