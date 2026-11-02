# Validate and export

Validate after each complete edit. Export only when the project has no blocking findings.

## Read findings

Click the finding count in the status bar or open the **Findings** panel.
Select a finding to jump to the affected rung or object.

![A misspelled tag highlighted in the Conveyor ladder and Findings panel](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/findings.png)

```sh
logicly validate --project Conveyor
```

Each finding names its location, rule and message.
Fix the issue in the project files, then validate again.
The screenshot shows a deliberate misspelling of `LineRunning` in the demo.

## What validation checks

| Rule                | Checks                                                             |
| ------------------- | ------------------------------------------------------------------ |
| `rung-syntax`       | Ladder text structure                                              |
| `reference`         | Supported tag, member, array, bit, alias and module references     |
| `arity`             | Instruction operand counts                                         |
| `operand-type`      | Known operand types, constant operands and writes to constant tags |
| `language`          | Instructions used in an unsupported routine language               |
| `renamed-mnemonic`  | Mnemonics Logix renamed, in a project at 36 or later               |
| `jsr-target`        | Called routine names                                               |
| `duplicate-tag`     | Duplicate declarations within a scope                              |
| `consumed-producer` | The producer module each consumed tag names is in the project      |
| `data-type-layout`  | Hidden BOOL storage layout in data types                           |
| `duplicate-writer`  | Multiple OTE writers to a bit. This is a warning                   |

Errors block export, Studio verification, download and test execution.
Duplicate-writer warnings remain visible but do not block those operations.

## Read the coverage statement

Every report includes **Checked** and **Not checked**.
Unknown instructions and unsupported member layouts are named separately.

Validation does not establish runtime behavior or timing. It does not fully check expression evaluation, module configuration, FBD, SFC or structured-text statement syntax.
It also leaves other items listed by the installed version unchecked.

Keep the coverage statement with an exported project.
Use Studio verification and behavior tests for checks beyond static validation.

## Export the project

Choose **Implode** in the viewer, then select L5X or ACD where available.
Or run:

```sh
logicly implode --project Conveyor -o Conveyor-reviewed.L5X
```

For ACD output:

```sh
logicly implode --project Conveyor --acd -o Conveyor-reviewed.ACD
```

ACD export requires a Windows engine with Studio and its SDK.
Both formats run validation before export. There is no option to skip it.

## Understand the three checks

| Check    | What it tells you                                        |
| -------- | -------------------------------------------------------- |
| Validate | The project passes Logicly's documented static checks    |
| Verify   | Studio accepts and compiles the project                  |
| Test     | The running program met the sampled conditions in a test |

Logicly is not a safety system. These checks support, rather than replace, your commissioning process.

[Validation command](CLI-validate) · [Export command](CLI-implode) · [Studio operations](Studio-operations)
