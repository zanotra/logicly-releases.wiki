# rung

Read project references, draw rungs to an image, or inspect one live rung.

## Example

```sh
logicly rung MainProgram
logicly rung MainProgram/Main
logicly rung MainProgram/Main:0 --render rung.png
logicly rung MainProgram/Main --rungs 2-5,9 --render rungs.png
logicly rung state MainProgram/Main:0 --target echo --project Conveyor --json
```

## What to know

A rung is numbered as the project's tool numbers it: from 0 in Logix Designer and Design Workbench, from 1 in CCW. Program and routine references list their contents. `AOI:Debounce/Logic:0` addresses add-on instruction logic, and in a [Micro800 project](Micro800-projects) `UDFB:Debounce/Debounce:1` a user-defined function block's first rung in CCW.

`--render` draws a rung, or a routine's rungs, as the ladder draws them: one width, with comments, descriptions and the values the project stores. A `.png` file is for looking at, and an agent can read it; a `.svg` file keeps the drawing's text and element IDs. `--rungs` picks rungs of a routine by number. A rung that will not parse is drawn as the reason, its comment and its text. A routine too large for one PNG is refused; draw fewer rungs or write SVG. To draw what changed, use [`logicly changes <routine> --render`](CLI-changes).

For **rung state**, supply a complete rung reference and an explicit target. Partial and element references are refused. The report includes values, quality, timestamps, instruction states and load provenance. `true`, `false` and `unknown` are all valid results. A fresh report does not imply a single atomic controller scan.

Rung numbers and element references can change after edits. See [References and rung text](References-and-rung-text).

## rung

```text
logicly rung [OPTIONS] <ref> [stateRef]
```

### Arguments

| Name         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `<ref>`      | A ref: &lt;Program&gt; for its routines, &lt;Program&gt;/&lt;Routine&gt; for its rungs, or &lt;Program&gt;/&lt;Routine&gt;:&lt;rung&gt; for one rung, by the number the project's tool shows (from 0, and from 1 in a CCW project), with an element ID appended to address one element of it: MainProgram/Main:5.e1.p0.e2. AOI:&lt;AOI&gt; in place of &lt;Program&gt; addresses a Logix add-on instruction, AOI:Debounce/Logic:3, and UDFB:&lt;Name&gt; or UDF:&lt;Name&gt; a Micro800 user-defined function block or function, UDFB:Debounce/Debounce:1 |
| `[stateRef]` | One complete rung for rung state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

### Options

| Name                 | Description                                                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------------------------------ |
| `--project <name>`   | Which registered project to read (default: the one implied)                                                        |
| `--target <name>`    | Explicit target for rung state                                                                                     |
| `--render <out.png>` | Also draw the rung, or a routine's rungs, to this file: .png to look at, or .svg                                   |
| `--rungs <list>`     | The routine's rungs --render draws, by the numbers the project's tool shows: 4, 2-6 or 1,4-7 (default: every rung) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
