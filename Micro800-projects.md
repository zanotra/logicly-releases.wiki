# Micro800 projects

Logicly reads a Micro800 project as Connected Components Workbench (CCW) or FactoryTalk Design Workbench saves it, with neither tool installed. Commit the project to Git, and `logicly check` checks each change to its logic: validation, what changed against the baseline, and the rules of your [standard](Standards).

## Add the project

Commit the solution's folder, the one holding the `.ccwsln` (CCW) or `.ftdwsln` (Design Workbench), inside a workspace. Adding the workspace registers each Micro800 project it holds, named for its controller as the solution names it:

```sh
logicly workspace add .
```

```text
registered Controller from /plant/Project1
```

Logicly reads these files of a project, and nothing else:

| File                                  | What it holds                                                                                                            |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `.ccwsln` or `.ftdwsln`               | The solution: its controller                                                                                             |
| `.acfproj` or `.ftdwprj`              | The controller's project: where its database is                                                                          |
| `PrjLibrary.accdb` or `PrjLibrary.db` | The programs, their order and language, every variable, and each user-defined function block's and function's parameters |
| `<Name>.stf`, beside the database     | The logic of each program, user-defined function block and user-defined function, and in CCW its rung comments           |
| `<Name>.AcfMlge`, beside the `.stf`   | In Design Workbench, the rung comments of a program, function block or function in ladder                                |

Commit the project as your tool keeps it: Logicly reads only these files and leaves the rest alone, so an editor's cache or a build's output in the folder changes nothing it reports.

### Build before you commit in Design Workbench

CCW writes a program's `.stf` each time you save. Design Workbench writes it when you build, and a save removes the `.stf` of each program, function block or function you changed since. Build the project in Design Workbench, then commit. A project with a `.stf` missing is refused by name, since Logicly would otherwise pass a change it never saw:

```text
logicly: the project at /plant/MicroDemo does not load: Second has no Second.stf: it was saved in Design Workbench since its last build, so build the project there, then commit
```

In CCW, save the project, then commit.

## Check a change

```sh
logicly check --project Controller
```

Run from inside the project's folder, or any folder in it such as the one its `.stf` files are in, `logicly check` checks that project without `--project`.

`check` validates the project, compares each rung and line with the baseline and runs the rules of your standard, as [Check a change](Check-a-change) describes. A rung's text names each element and its variable, such as `XIC(sec_pulse) OTE(N13[8].13)`, a function block with its inputs, then its outputs after a `;`, `TON TON_2(IN, PT := t#10s; Q, ET)`, and a parallel branch as Logix writes one: `BST XIC(Start) NXB XIC(Run) BND XIO(Stop) OTE(Run)`. A program's logic is addressed by the program's name twice, and a rung by the number your tool shows it: CCW numbers rungs from 1, so a CCW program's third rung is `WatchdogBit/WatchdogBit:3`, and Design Workbench from 0, so its third rung is `Main/Main:2`. A user-defined function block is `UDFB:Debounce`, its first rung in CCW `UDFB:Debounce/Debounce:1`, and a user-defined function `UDF:Scale2`. Logix's `AOI:` names nothing in a Micro800 project, and is refused naming the marker to use:

```text
logicly: Micro850 has no add-on instruction Scale2: Scale2 is a user-defined function, addressed as UDF:Scale2
```

The rules read every program, user-defined function block and function in ladder, structured text or function block diagram. A rule reports only what it could check: where logic Logicly could not read might undo a finding, the finding is named in the rule's coverage as not checked, with the logic that might, rather than reported.

| Rule                       | On a Micro800 project                                                                                                                  |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `latch-without-unlatch`    | An `OTS` whose variable no `OTR`, other coil, line or diagram writes. One that logic Logicly could not read might clear is not checked |
| `storage-reused`           | A function block instance, such as a `TON`, called from two places, in rungs or structured text                                        |
| `unused-tag`               | A variable no rung, line or diagram names. I/O variables are never reported, nor one that logic Logicly could not read might name      |
| `tag-name`                 | As your standard sets it                                                                                                               |
| `rung-comment`             | As your standard sets it. In Design Workbench, not checked in a program whose `.AcfMlge` is missing or does not list each of its rungs |
| `differs-between-projects` | A user-defined function block, function or data type another Micro800 project of the workspace holds differently                       |

A Micro800 controller runs every program in one scan and has no tasks, so `written-by-several-tasks` is not run on a Micro800 project, and its report does not list it.

`test` is not run: specs run on a Logix target.

## Read the project

The commands that read a project read a Micro800 project in its tool's words: [`index`](CLI-index), [`inspect tag`](CLI-inspect), [`inspect type`](CLI-inspect), [`inspect aoi`](CLI-inspect) for a user-defined function block or function, [`search`](CLI-search), [`rung`](CLI-rung), [`show`](CLI-show), [`changes`](CLI-changes) and [pins](CLI-pin). Each says variable where a Logix project says tag, names a global variable's scope `global`, and calls a program's logic by the program, user-defined function block or function that holds it. A program's local variable is spelled `Program:Variable`, as in `Alarms:TON_1`:

```sh
logicly inspect tag sec_pulse
logicly rung WatchdogBit/WatchdogBit:2.e1
logicly rung WatchdogBit/WatchdogBit:2 --render rung.svg
logicly pin add WatchdogBit/WatchdogBit:3
```

```text
Variable: sec_pulse
Project:  Controller
Scope:    global
Source:   /plant/Project1/Controller/Controller/PrjLibrary.accdb
Type:     BOOL
Comment:  (none)
References:WatchdogBit/WatchdogBit:1  XIO  read
          WatchdogBit/WatchdogBit:1  OTS  write
          WatchdogBit/WatchdogBit:2  XIC  read
          WatchdogBit/WatchdogBit:2  OTR  write
          WatchdogBit/WatchdogBit:3  XIC  read
Unread logic:none
```

`rung --render` draws a ladder rung as its tool draws it, and a branch is an element as Logix's is, such as `BranchDemo/BranchDemo:1.e1`. `inspect aoi` labels a definition `UDFB:` or `UDF:`, lists its parameters with their **Direction** (`VarInput`, `VarOutput`), then its **Local variables** and its **Logic**. A variable's own text is its **Comment**, as its tool's variable table names it. What only a Logix project declares (a tag's kind, radix, external access and aliases, an add-on instruction's revision and a parameter's default, required and visible) is left out, and `inspect module` is refused, since a Micro800 project has no modules. A Design Workbench rung's comment is the one its editor shows, read from the program's `.AcfMlge`.

## Read it in the viewer

Open the project in the viewer as you would a Logix one. Its tree is in the order and words of the tool that keeps it:

- Design Workbench: **Global Variables**, **Programs**, then **Assets**, holding **User-Defined Function Blocks**, **User-Defined Functions** and **Data Types**.
- CCW: **Programs**, **Global Variables**, **User-Defined Function Blocks**, **User-Defined Functions**, then **DataTypes**.

The programs are in the order each scan runs them. A program, function block or function opens its logic, and holds its **Local Variables**. Each heading is there even with nothing under it, as your tool shows it. Logicly lists each data type under the heading, where your tool groups them into Arrays, Structures and Defined Words; it has no tasks, no I/O configuration and no defined words.

Each ladder rung is drawn as the tool that keeps it draws it, with its number beside it and its comment above it. Rungs are numbered as your tool numbers them, in the viewer, the CLI and every ref: from 0 in Design Workbench, from 1 in CCW.

![The WatchdogBit program of a CCW project, each rung drawn as CCW draws it](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/micro800-project.png)

| Element | Design Workbench                                                                                                                                                                                                            | CCW                                                                                                                                                                |
| ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Contact | `-\| \|-`, `-\|/\|-`, and `-\|P\|-` or `-\|N\|-` on a rising or falling edge, its variable above it                                                                                                                         | As Design Workbench                                                                                                                                                |
| Coil    | `-( )-`, `-(/)-`, `-(L)-` to set and `-(U)-` to reset, its variable above it                                                                                                                                                | A circle, holding `S` to set and `R` to reset, its variable above it                                                                                               |
| Block   | A box headed with its type: its instance in a row named for the type, then each other pin's value in a field; the pins the wire runs through beside its right edge, `(Q)` on the wire and `(IN)` under it; no `EN` or `ENO` | A box holding its instance over its type, its inputs on the left and its outputs on the right, each wired to a field with its value; a function block's box filled |
| Branch  | Parallel paths, nested as the rung nests them                                                                                                                                                                               | As Design Workbench                                                                                                                                                |
| Jump    | A coil marked `JMP`, its label above it                                                                                                                                                                                     | `>>` and its label                                                                                                                                                 |
| Label   | A contact marked `LBL` at the rung's left, its name above it                                                                                                                                                                | Its name above the rung, `SKIP:`                                                                                                                                   |
| Return  | A coil marked `RET`                                                                                                                                                                                                         | `<RETURN>`                                                                                                                                                         |

Design Workbench heads the block its `.stf` calls `1 gain` **MOVE**, and so does Logicly. Neither drawing shows the live value your tool keeps a second line of each field for.

The rung's wire enters a block at its first input and leaves by its first output. A rung Logicly cannot draw truthfully, such as one whose block has a variable at the pin the wire would reach, is its text and why it is not drawn. Structured text is its lines, and a function block diagram is not drawn.

- **Changes** marks each rung added or changed against the baseline, and marks on it each element added and removed. **Show baseline rung** draws the rung as it was under it.
- **Text** shows the program's `.stf` as its tool wrote it.
- **Rung comments** hides or shows the comments. A Micro800 rung draws no variable's comment, so there is no **Descriptions** switch.
- A rung Logicly cannot draw shows its comment beside its text. **Comment not read** and why is on each rung of a Design Workbench program whose `.AcfMlge` is missing or does not list each of its rungs.
- Select a rung or an element to see it in the inspector, follow its variables, pin it for your agent or annotate it.
- A variable's page gives its scope (**Global**, or its program), its type and the rungs, lines and diagrams that name it.
- The variable lists have the columns of your tool's variable table, in its order: **Alias** where a variable has one, **Data Type**, **Dimension** (such as `[1..10]`), **Initial Value** and **Comment**, and from the columns button CCW's **Retained** and **String Size** or Design Workbench's **String Size** and **Attribute**. The online **Value** or **Project Value** and Design Workbench's **External Access** are not offered: no file holds the one, and Logicly does not read the other. See [Browse a project](Browse-a-project#columns).
- A user-defined function block's page is at `udfb/<Name>` and a function's at `udf/<Name>`; each lists its parameters with their **Data Type**, **Direction**, **Dimension**, **Comment** and **Initial Value** in your tool's order, its **Local variables** the same without **Direction**, and its **Logic**. **String Size** is offered from each table's columns button, and none of an add-on instruction's default, required or visible columns is.
- The status bar names the CCW version a CCW project was saved by, and nothing for a Design Workbench project, which names none.

The viewer offers none of what Logicly does with a Logix project alone: there is no Studio, no target or test, and no live value.

## What Logicly reads

- Programs, user-defined function blocks and user-defined functions, in ladder, structured text or function block diagram.
- Ladder rungs with their parallel branches, nested up to 32 deep: contacts (`XIC`, `XIO`, and `XIP` and `XIF` on a rising or falling edge), coils (`OTE`, `OTO`, `OTS`, `OTR`), functions and function blocks, jumps, labels and returns.
- Structured text as IEC 61131-3 writes it, line by line, with the variables each line reads and writes. A call of a function block instance, `T1(IN := Run, PT := T#5s);`, reads each input it names, writes each output it assigns (`Q => Done`), and uses the instance as the block's own storage, so `storage-reused` sees an instance called from text and from a rung. An input the library takes by its address, such as `COP`'s source and destination, is read and may be written.
- Function block diagrams, from their wires: a variable a wire leaves is read, and one a wire reaches is written, so the cross-reference and every rule see them. A diagram is not drawn.
- Global variables and each program's local variables, with their data types, arrays and the index each array starts at, I/O, alias, initial value, string size, and in CCW whether it is retained and in Design Workbench its attribute; and each user-defined function block's and function's parameters and local variables, with their comments, initial values and string sizes.
- Rung comments: CCW's from the `.stf`, and Design Workbench's from each program's `.AcfMlge`, which lists one entry for each rung, in the rungs' order. Where that file is missing or lists another number of rungs, Logicly reads no comment for that program, and `rung-comment` lists it as not checked rather than report a rung missing a comment it may have.

What Logicly cannot read is left unread and named, and the rest of the project is checked:

- A rung with an element Logicly does not know yet, or with branches nested deeper than 32, is left unread: the rules' coverage names it.
- A program, function block or function whose `.stf` Logicly cannot read is left unread: the rules' coverage names it as not checked, with why. That covers structured text that does not parse, a call whose reads and writes cannot be told (a call of something that is not an instance, arguments both named and in order, arguments in order Logicly cannot tie to the block's parameters, a parameter the block does not have or in the wrong direction, a negated output, or an output assigned to something that is not a variable), a diagram with a function block's box or a wire that does not join what the diagram holds, a `.stf` that holds another program or language than the project declares, and a language Logicly does not read, such as sequential function chart. Its page in the viewer says it was not read, and why.

A program group is refused by name.

A Micro800 project has none of what Logicly does with a Logix project: Studio jobs, download and upload, live tags, test runs, simulation, editing, explode and implode (and so `explode --replace`), and modules. Each command refuses it by name:

```text
logicly: Controller is not a Logix project, so it has no download: only a Logix project does
```
