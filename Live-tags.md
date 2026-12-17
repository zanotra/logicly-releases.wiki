# Read and write live tags

Live values come from the selected target. Project tag definitions come from your files.
They can differ if the target has another revision loaded.

## Values in the ladder

A ladder routine shows the value of each operand in an instruction box.
A timer's or counter's **Preset** stays as written, and its **Accum** shows the tag's value in its place; a file instruction's **Length** and **Position** do the same.
A `≠` before the Preset marks one the controller holds differently from the tree.
Contacts and coils show no value: the highlight is their state.

Offline, the values are the ones the project stores, drawn in italics, and each instruction they would energise is highlighted, as it would be online.
Hover a value for its tag, or for why it has none.
Online, the controller's values replace them.

An instruction's highlight comes from its own operands. It does not show power flow through the complete rung.
An unreadable operand makes its state **unknown**, not false.

Historical rungs and add-on instructions without a selected instance show no live values. Italic values come from the project. Pick an **Instance** above the logic, or open the logic from a call, to see that instance's values.

## Go online in the viewer

1. Open a ladder routine.
2. Select a registered **Target** in the header.
3. Click **Online**.

Online state and target selection belong to each viewer tab.
When the connection drops, old values are marked stale and the ladder dims.

If the viewer says the tree differs from the last load, use **Correlate** to compare the controller with the current project.
The last load record is evidence of an earlier download, not a continuous check of the controller.

## Watch selected tags

Right-click an operand and choose its watch action, or add a tag in the Inspector's **Watch** section.
Expand structures and arrays through the tag browser, then watch individual values.

```sh
logicly watch add LineRunning Motor.Stop
logicly watch list
```

These commands change the saved viewer list. To stream values in a terminal:

```sh
logicly tag watch LineRunning Motor.Stop --target echo --snapshot --interval 200
```

`--snapshot` prints initial values. Later output reports changes. Ctrl+C ends the watch.
If a tag leaves the shared watch and rejoins, its next reading appears in the new snapshot even if the value is unchanged.
The interval is milliseconds, with a 100 ms minimum.

## Read values

```sh
logicly tag list --target echo
logicly tag read Motor.Cmd.Start Motor.Sts.Running --target echo
```

Use the second command with the MotorBench example loaded on the target.
Each tag has its own result. One failed read does not make other values disappear.

| Address                | Example                            |
| ---------------------- | ---------------------------------- |
| Atomic controller tag  | `LineRunning`                      |
| Program tag            | `Program:MainProgram.StartPressed` |
| Structure member       | `Motor.Cmd.Start`                  |
| Constant array element | `Data[3]`, `Grid[1,2]`             |
| Integer bit            | `Status.3`                         |
| BOOL array element     | `Bits[37]`                         |
| STRING value           | `Recipe.Name`                      |
| Whole structure        | `Motor`, `Motor.Cmd`               |
| Whole array            | `Data`, `Valves`                   |

- **Whole structures and arrays:** Reading `Motor` or `Grid` returns every member/element by path (`Motor.Cmd.Start`, `Grid[0,0]`), up to **10,000 values** per read (larger tags are refused with their count; read a member or element instead). `STRING` reads as text; custom string UDTs read as `LEN` and `DATA[n]`; `BOOL[64]` reads as individual `BOOL` elements (`Bits[0]` to `Bits[63]`). AOI `InOut` parameters are omitted, and members with External Access `None` report refused individually while the rest succeed.
- **Single-value limits:** Writes, watches, and test specs accept single values only (whole structures/arrays, variable subscripts, and raw module I/O addresses are refused).
- **Program tags:** List with `logicly tag list --program MainProgram`, and address live program tags with the literal `Program:` prefix (whereas project inspection/pins use `MainProgram:StartPressed`, and YAML specs use controller scope only):

```sh
logicly tag read Program:MainProgram.StartPressed --target echo
```

## Write values

In the Watch panel, use the value's write control when online and writable.
Or write explicitly in a terminal:

```sh
logicly tag write Motor.Cmd.Stop=1 --target echo
logicly tag write 'Recipe.Name=Small batch' --target echo
```

The second example requires a STRING at `Recipe.Name` in your own project.
BOOL accepts `0`, `1`, `true` and `false`. Quote a whole argument containing spaces.

A write sets a value once. It is not an I/O force, and running logic can overwrite it on the next scan.
A multi-tag write is sequential and can partially succeed. Read every reported failure before retrying.
Hardware writes need a [human arm](Hardware-writes).
During a session in lockstep, the session sends your write at its next tick and records it as a step; see [Plant models](Plant-models#play-the-plant-in-a-session).

## Inspect a live rung

```sh
logicly rung state MainProgram/Main:0 --project MotorBench --target echo --json
logicly routine watch MainProgram/Main --project MotorBench --target echo
```

These report operand values, quality and instruction state.
A frame is a set of sampled readings, not a guaranteed single controller scan.

[Tag commands](CLI-tag) · [Viewer watch list](CLI-watch) · [Python target API](Python-target-reference)
