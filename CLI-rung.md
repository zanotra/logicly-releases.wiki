# rung

Read project references, export a rung drawing, or inspect one live rung.

## Example

```sh
logicly rung MainProgram
logicly rung MainProgram/Main
logicly rung MainProgram/Main:0 --render rung.svg
logicly rung state MainProgram/Main:0 --target echo --project Conveyor --json
```

## What to know

A rung is numbered as the project's tool numbers it: from 0 in Logix Designer and Design Workbench, from 1 in CCW. Program and routine references list their contents. `AOI:Debounce/Logic:0` addresses add-on instruction logic, and in a [Micro800 project](Micro800-projects) `UDFB:Debounce/Debounce:1` a user-defined function block's first rung in CCW. `--render` needs one rung and writes SVG.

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

| Name                 | Description                                                 |
| -------------------- | ----------------------------------------------------------- |
| `--project <name>`   | Which registered project to read (default: the one implied) |
| `--target <name>`    | Explicit target for rung state                              |
| `--render <out.svg>` | Also draw the rung, as SVG, to this file                    |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
