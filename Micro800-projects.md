# Micro800 projects

Logicly reads Micro800 projects saved by Connected Components Workbench (CCW) or FactoryTalk Design Workbench with neither tool installed. Commit the project to Git, and `logicly check` validates logic, diffs changes against your baseline, and runs your [standard's](Standards) rules.

## Add the project

Commit the folder containing the `.ccwsln` (CCW) or `.ftdwsln` (Design Workbench) solution inside a workspace, then register the workspace:

```sh
logicly workspace add .
```

```text
registered Controller from /plant/Project1
```

Logicly reads only these files (ignoring editor caches and build outputs):

| File                                  | Contents                                                          |
| ------------------------------------- | ----------------------------------------------------------------- |
| `.ccwsln` or `.ftdwsln`               | Solution and controller entry                                     |
| `.acfproj` or `.ftdwprj`              | Controller project and database location                          |
| `PrjLibrary.accdb` or `PrjLibrary.db` | Programs (order and language), variables, and UDFB/UDF parameters |
| `<Name>.stf` (beside the database)    | Program, UDFB, and UDF logic (plus rung comments in CCW)          |
| `<Name>.AcfMlge` (beside `.stf`)      | Design Workbench ladder rung comments                             |

### Build before you commit in Design Workbench

CCW writes `.stf` files on every **Save**. Design Workbench writes `.stf` on **Build** and deletes `.stf` for modified programs on **Save**, so build in Design Workbench before committing. Logicly refuses any project with a missing `.stf` by name rather than passing unseen edits:

```text
logicly: the project at /plant/MicroDemo does not load: Second has no Second.stf: it was saved in Design Workbench since its last build, so build the project there, then commit
```

## Check a change

Run inside the project folder (or pass `--project <name>`):

```sh
logicly check --project Controller
```

`logicly check` validates the project, diffs every rung and structured-text line against the baseline, and runs your standard's rules (see [Check a change](Check-a-change)).

**Addressing Micro800 logic** (CCW numbers rungs from `1`, refusing `:0`; Design Workbench numbers from `0`; `AOI:` is refused):

| Element                     | Address format                              | Example                                                             |
| --------------------------- | ------------------------------------------- | ------------------------------------------------------------------- |
| Program rung                | `<Program>/<Program>:<rung>`                | `WatchdogBit/WatchdogBit:3` (CCW), `Main/Main:2` (Design Workbench) |
| Local variable              | `<Program>:<Variable>`                      | `Alarms:TON_1`                                                      |
| User-defined function block | `UDFB:<Name>` / `UDFB:<Name>/<Name>:<rung>` | `UDFB:Debounce/Debounce:1`                                          |
| User-defined function       | `UDF:<Name>`                                | `UDF:Scale2`                                                        |

Ladder text writes function blocks with inputs before `;` and outputs after (`TON TON_2(IN, PT := t#10s; Q, ET)`), and parallel branches with `BST ... NXB ... BND`.

**Rule differences vs. Logix** (see [Check a change](Check-a-change#rules) for full rule definitions):

- `latch-without-unlatch` checks `OTS`/`OTR` coils, structured text, and FBD wires; `storage-reused` checks function block instances across rungs and ST; `unused-tag` skips I/O variables; `differs-between-projects` compares UDFBs, UDFs, and data types across Micro800 projects in the workspace.
- `rung-comment` in Design Workbench marks a program as not checked if its `.AcfMlge` file is missing or its entry count mismatches the rung count.
- `written-by-several-tasks` and `test` do not run (Micro800 has a single scan with no tasks, and specs require Logix targets).
- Any finding that unreadable logic could affect is reported as `not checked` in coverage rather than flagged.

## Read the project

Read-only CLI commands ([`index`](CLI-index), [`inspect`](CLI-inspect), [`search`](CLI-search), [`rung`](CLI-rung), [`show`](CLI-show), [`changes`](CLI-changes), [`pin`](CLI-pin)) use vendor wording (**Variable**, **Comment**, `global` scope, `UDFB:`/`UDF:` in `inspect aoi`) and omit Logix-only metadata (`inspect module` is refused):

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

## Read it in the viewer

The project tree follows your tool's order and labels:

- **Design Workbench:** **Global Variables**, **Programs**, **Assets** (**User-Defined Function Blocks**, **User-Defined Functions**, **Data Types**).
- **CCW:** **Programs**, **Global Variables**, **User-Defined Function Blocks**, **User-Defined Functions**, **DataTypes**.

Programs appear in scan order with **Local Variables** nested inside. Ladder rungs render in your tool's native style (`1 gain` renders as **MOVE** in Design Workbench; rungs that cannot be drawn faithfully show rung text with the reason; structured text shows source lines; FBD is not drawn).

![The WatchdogBit program of a CCW project, each rung drawn as CCW draws it](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/micro800-project.png)

- **Controls:** **Changes** highlights added/removed rungs and elements (with **Show baseline rung**); **Text** opens raw `.stf`; **Rung comments** toggles comments (no **Descriptions** toggle since Micro800 rungs do not draw variable comments).
- **Tables & definitions:** Variable tables match CCW and Design Workbench columns (see [Columns](Browse-a-project#columns)). UDFBs open at `udfb/<Name>` and UDFs at `udf/<Name>`. The status bar shows the saved CCW version when present.
- Logix-only views (Studio, Targets, Tests, Plant, live values) are hidden.

## What Logicly reads

- **Supported:** Programs, UDFBs, and UDFs in ladder (parallel branches up to 32 deep), IEC 61131-3 structured text (including FB instance calls and address-passed inputs like `COP`), and FBD wires (read for cross-references and rules, not drawn); global/local variables, arrays, initial values, string sizes, attributes/retained flags, and rung comments.
- **Unread logic:** Rungs with unknown elements or >32 nested branches, unparseable ST/FBD or ambiguous FB calls, mismatched `.stf` files, and unsupported languages (such as SFC) are left unread, noted in coverage and the viewer, while the rest of the project is checked. Program groups are refused by name.
- **Logix-only commands refused:** Studio jobs, download/upload, live tags, test runs, simulation, editing, explode/implode (`explode --replace`), and modules are refused by name:

```text
logicly: Controller is not a Logix project, so it has no download: only a Logix project does
```
