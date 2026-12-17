# Validate and export

Validate after each complete edit. Export only when the project has no blocking findings: any finding except one Studio accepted.

## Read findings

Click the finding count in the status bar, or **Review** on the activity rail, whose icon carries the same count.
The [Review page](Review-changes) lists every finding under the routine, tag or program it is on.
Click one to open its rung or instruction, its structured-text routine, or the file of a finding on no rung.

On a routine's ladder, step through the project's findings on rungs, from routine to routine, without going back to the page.
With the ladder focused, press `]` then `f` for the next finding, or `[` then `f` for the previous one.
After clicking a rung, the next finding step starts from that rung.

![A misspelled tag marked on its rung in the Conveyor ladder](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/findings.png)

```sh
logicly validate --project Conveyor
```

Each finding names its location, rule and message.
Fix the issue in the project files, then validate again.
The screenshot shows a deliberate misspelling of `LineRunning` in the demo.

## Findings Studio accepted

Validation checks ahead of Studio what Studio refuses, and now and then it refuses something Studio builds. Where Studio wrote or built the project with a finding, that finding stops nothing:

- Exploding a file records each finding in it, since Studio wrote the file.
- A verification Studio passes records each finding of the project it built.
- Every other finding blocks export, download, test runs, a simulation build and a script's save, as before.

The record is `accepted-findings.json`, beside the project's `RSLogix5000Content` folder. Commit it with the project. Reports list its findings as accepted: `logicly validate` prints them on an `Accepted:` line and marks each `accepted`, the status bar counts them, and the Review page marks each one **Accepted**. A check warns on them, and fails on them under the `strict` profile.

A finding is accepted only on the rung or structured-text line Studio saw. Edit that rung, or bring a new finding, and it blocks again until Studio verifies the project.

Don't edit the record by hand. Logicly honours it, but the edit is a diff anyone reviewing the commit sees, every report still lists the finding as accepted, and the next explode or passed verification writes the record again from what Studio did. A record that does not read refuses the project, naming the file: fix or delete it, then explode or verify again.

## What validation checks

| Rule                     | Checks                                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| `rung-syntax`            | Ladder text structure                                                                                                    |
| `reference`              | Supported tag, member, array, bit, alias and module references                                                           |
| `arity`                  | Instruction operand counts, and the arguments of a structured-text call                                                  |
| `operand-type`           | Known operand types, each part of an expression, constant operands and writes to constant tags, SFR steps and SFP states |
| `expression`             | CPT, CMP, FAL and FSC expressions: syntax, length and the operators each instruction takes                               |
| `language`               | Instructions used in an unsupported routine language                                                                     |
| `renamed-mnemonic`       | Mnemonics Logix renamed, in a project at 36 or later                                                                     |
| `jsr-target`             | The routine a JSR or FOR runs, in ladder or structured text, and no JSR of a main routine                                |
| `label`                  | JMP labels, labels declared once, and each LBL first on its rung                                                         |
| `sfc-target`             | The SFC routine each SFR and SFP names                                                                                   |
| `duplicate-tag`          | Duplicate declarations within a scope                                                                                    |
| `consumed-producer`      | The producer module each consumed tag names is in the project                                                            |
| `module-type`            | A module of the project defines each module-defined type in use                                                          |
| `safety-tag-map`         | Each safety tag map entry names two controller tags of one data type                                                     |
| `data-type-layout`       | Hidden BOOL storage layout in data types                                                                                 |
| `stored-data`            | Stored data in the layout Studio imports: every member in order, a string as its text                                    |
| `structured-text-syntax` | Structured-text statements Studio refuses, at their line and column, and an expression passed to JSR or an AOI           |
| `structured-text-type`   | Structured-text types Studio refuses: a condition that is none, a CASE value or an assignment of the wrong kind          |
| `duplicate-writer`       | Multiple OTE writers to a bit in one scan. This is a warning                                                             |

The structured-text rules also read an SFC routine's transitions, actions, presets and limits. A preset or limit must give a number: integer and real values are accepted; BOOLs, strings, whole arrays and structures are findings.
A finding there names the step, transition or action, and the line and column in its text: `Transition Full, line 2, column 3: A transition takes a BOOL or a condition, and A is a number`.

A `module-type` finding names a tag, add-on instruction parameter or data type member of a module-defined type, such as a drive's `AB:PowerFlex525V_EENET_Drive:I:0`, when no module of the project defines it.
Studio opens and exports such a project, an add-on instruction library among them, but does not verify it, and does not say why.
Add a module that defines the type to the I/O configuration: one of that drive or card.

A `safety-tag-map` finding names an entry of a safety controller's tag map, such as `ResetRequest=ResetRequestSafe`, and what is wrong with it:

- The standard or the safety tag is not declared at controller scope. A program's tag of the same name does not count.
- The standard or the safety tag is an alias.
- The two tags differ in data type or dimensions.
- The entry is not one standard tag and one safety tag joined by `=`, each named whole. A member such as `Timer.PRE` is not a whole tag.

The controller copies each standard tag into its safety tag at the start of the safety task, so an entry naming a tag that is gone leaves the safety logic reading a value nothing feeds.
A project with no map, or an empty one, has no finding.

Errors block export, Studio verification, download and test execution.
Duplicate-writer warnings remain visible but do not block those operations.
An add-on instruction's EnableInFalse routine runs in place of its Logic, so its coils are compared only with each other.

## Read what a report left unchecked

Validation checks the same points in every project. `logicly validate --help` lists them, and the points it leaves to Studio verification and an Echo run.
A report's text adds only what this project left unchecked: the instructions validation does not know and the data types whose member paths it could not check.
A project with none ends at its counts.
`--json` carries the whole statement as `coverage`.
In the viewer, click the **Validate** cell on the Review page.
Below its tables, the page lists each instruction validation does not know under **Unchecked instructions**; click one for its uses, each opening its rung.

```text
Not checked (their members are not described):
- Member paths of SCALE
```

Validation does not establish runtime behavior or timing. It does not check expression evaluation, module configuration, FBD routines, an SFC routine beyond its structured text, or the types of a structured-text FOR's counter and bounds.
It also leaves other items listed by the installed version unchecked.

Validation does not hold a tree to its safety signature: Logicly cannot compute one, so safety content edited by hand after signing validates clean, and Studio or the controller is what says the signature no longer matches.
A Python transform refuses to make such a change: see [Safety content on a sealed controller](Python-project-reference#safety-content-on-a-sealed-controller).

Keep the coverage statement (`--json`'s `coverage`) with an exported project.
Use Studio verification and behavior tests for checks beyond static validation.

## Export the project

Choose **Implode** in the viewer, then **L5X** or **ACD** where available. The file is saved under
the **File name** shown, the project's name unless you change it, with the format's extension.

![Implode with its file name and the L5X and ACD buttons](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/implode.png)

Or run:

```sh
logicly implode --project Conveyor -o Conveyor-reviewed.L5X
```

For ACD output:

```sh
logicly implode --project Conveyor --acd -o Conveyor-reviewed.ACD
```

ACD export requires a Windows engine with Studio and its SDK.
Studio imports the tree to save the ACD, and lists anything it ignored or flagged as import warnings: the viewer counts them under **Implode**, with the details beside the count, and the command lists them after its report. They do not stop the export.
Both formats run validation before export, and a finding Studio has not accepted stops it. There is no option to skip it.

## Export one add-on instruction

To reuse an add-on instruction in another project, export it alone:

```sh
logicly implode --project Conveyor --instruction Debounce -o Debounce.L5X
```

The file is Studio's own export of one instruction: the instruction, the add-on instructions and data types it uses at any depth, and no tags, programs or modules. Import it in Studio with **Import Add-On Instruction**.

- A finding in the instruction, or in an instruction or data type it uses, stops the export.
- A finding anywhere else in the project does not. The report lists the rest of the project as not checked.
- An instruction that takes a module's types, such as a drive's, builds only in a project that has that module. Studio's own export behaves the same way.
- A source-protected instruction exports as it came, with what Studio says it depends on. From a project exported without Dependencies, nothing says what it uses, so the export is refused: export the project again with Dependencies (Logix Designer SDK 2.2 or later).

The Python SDK does the same offline with [`project.exportInstruction`](Python-project-reference).

Explode such a file and it becomes a project of its own, named after the instruction. You can edit, validate and implode it, which writes an instruction export again. It has no controller, so Studio jobs, downloads, live tags, tests and simulation are not available for it. In the viewer it opens on the instruction's Logic routine, its organiser lists the instruction and the data types it uses under Assets, and it offers Implode and Replace but no Verify, Convert revision, live target, Watch, Tests view or Targets view.

## Understand the three checks

| Check    | What it tells you                                                  |
| -------- | ------------------------------------------------------------------ |
| Validate | The project passes Logicly's documented static checks              |
| Verify   | Studio accepts and compiles the project, whatever validation found |
| Test     | The running program met the sampled conditions in a test           |

Logicly is not a safety system. These checks support, rather than replace, your commissioning process.

[Validation command](CLI-validate) · [Export command](CLI-implode) · [Studio operations](Studio-operations)
