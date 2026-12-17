# References and rung text

A **reference** identifies an object in a project.
Use references in commands, pins, findings and shared links.

## Reference forms

| Reference                     | Selects                            |
| ----------------------------- | ---------------------------------- |
| `MainProgram`                 | A program                          |
| `MainProgram/Main`            | A routine                          |
| `MainProgram/Main:0`          | Rung 0                             |
| `MainProgram/Main:0.e1`       | An element within rung 0           |
| `AOI:Debounce`                | An add-on instruction              |
| `AOI:Debounce/Logic:0`        | A rung in that instruction's logic |
| `MainProgram/Main:0@<commit>` | A rung at a historical Git commit  |
| `MainProgram:StartPressed`    | A program-scope tag                |
| `Motor.Stop`                  | A tag member                       |

A rung is numbered as the tool that keeps it numbers it: Logix Designer and Design Workbench from 0, CCW from 1. In a CCW project, `WatchdogBit/WatchdogBit:1` is the first rung, and `:0` is refused.
For live tag operations, program scope uses `Program:MainProgram.StartPressed` instead of the project reference `MainProgram:StartPressed`.
Inserting or deleting a rung changes the numbers of the rungs after it.
Element addresses describe positions within a drawing, not permanent identities across edits.

```sh
logicly index
logicly rung MainProgram
logicly rung MainProgram/Main
logicly rung MainProgram/Main:0
```

Shorter references list their contents so you can find the complete reference.

## Ladder text

Logicly reads the RLL mnemonic text stored in an L5X rung.

```text
[XIC(StartPressed) ,XIC(LineRunning) ]XIO(Motor.Stop)OTE(LineRunning);
```

This rung has two parallel start paths, followed by a stop contact and the running coil.

| Syntax                     | Meaning                                                 |
| -------------------------- | ------------------------------------------------------- |
| `XIC(Tag)`                 | Instruction with one operand                            |
| `MOVE(Source,Destination)` | Instruction with several operands                       |
| `NOP()`                    | Instruction with no operands                            |
| `[path,path]`              | Parallel paths. Branches can nest                       |
| `;`                        | End of rung                                             |
| `?`                        | An unset operand where the instruction format allows it |

Keep rung text on one line. Store comments in the rung's separate comment field.
Replace a complete rung rather than applying text patches to parts of an instruction.
Use the [Python transform API](Python-project-reference) for repeatable edits and canonical formatting.
The project's `TREE.md` explains its file conventions.

## Export a drawing

```sh
logicly rung MainProgram/Main:0 --render rung.png
logicly rung MainProgram/Main --rungs 0-3 --render rungs.png
logicly changes MainProgram/Main --render changes.png
```

These draw rungs as the ladder draws them, to a PNG or an SVG file, without the viewer.
To mark up what is on screen, use **Annotate** in the viewer and save the image.

[Rung commands](CLI-rung) · [Browse a project](Browse-a-project)
