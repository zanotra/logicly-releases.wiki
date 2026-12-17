# Python project API

All operations and types on this page are in `logicly.project`.
Functions take the resource first; resource handles expose readable fields, not editing methods.
Paths name exploded project trees, not L5X files or workspace roots.

## transform and Tree

```python
import logicly

with logicly.project.transform("plc/Conveyor", dryRun=False) as tree:
    logicly.project.declareTag(tree, "RunPermissive", "BOOL", value=True)
print(tree.report)
```

`transform(path, *, dryRun=False)` returns a context manager yielding a `Tree`.
It loads, edits, validates and saves, in that order.
An exception in the block abandons all edits. Blocking validation findings raise `logicly.errors.ValidationFailed` and save nothing. A finding [Studio accepted](Validate-and-export#findings-studio-accepted) does not block: the report lists it in `accepted`.
Warnings do not block saving. `dryRun=True` performs the checks and reports proposed changes without writing.
Use the handles inside the block; the transform is finished afterward.

| Tree member | Result                                      |
| ----------- | ------------------------------------------- |
| `path`      | Loaded tree directory                       |
| `report`    | `TransformReport`, complete after the block |

| Project function                  | Result                                                                     |
| --------------------------------- | -------------------------------------------------------------------------- |
| `getRoutine(project, ref)`        | One `Routine`; accepts `Program/Routine` or `AOI:Name/Routine`             |
| `getRoutines(project)`            | List of routine handles                                                    |
| `getRungs(project)`               | Program ladder rungs in project order; excludes AOI rungs                  |
| `getRungsNaming(project, symbol)` | Program rungs with operands naming the symbol, case-insensitively          |
| `validate(project)`               | Current blocking `Finding` list without saving; exit still validates again |

A rung that cannot parse contributes no match to `getRungsNaming`.
Inspect validation and the transform report rather than treating an empty search as proof of absence.
AOI routines can be addressed for inspection, but AOI rung edits are refused.

## Safety content on a sealed controller

A controller is sealed while it is safety-locked or carries a safety signature.
Studio then lets none of its safety content change, and a signature covers that content as it was signed.
An operation that would change safety content of a sealed controller refuses `sealed`, changes nothing and names what it would have changed.
Standard logic stays editable.

Safety content is:

- A safety program's routines and tags
- A controller tag of safety class
- The safety tag map
- A data type that a safety tag holds
- A safety add-on instruction, the safety task and a CIP Safety module, none of which these operations edit

An operation that reaches both kinds is refused whole. Renaming a standard tag that a safety rung names would rewrite that rung, so nothing is renamed.
Make the change in Studio, with the controller unlocked and its signature deleted.
A [simulation copy](Simulation-projects) clears the lock and the signature of the copy, never of its parent.

```text
sealed: this would change safety content (the safety routine SafetyProgram/SafetyMain), and SkidCtl is safety-locked and carries a safety signature, under which none of it changes. Make the change in Studio, with the controller unlocked and its signature deleted
```

## Routine and Rung

| Routine member | Meaning           |
| -------------- | ----------------- |
| `ref`          | Routine reference |

| Rung member  | Meaning                                    |
| ------------ | ------------------------------------------ |
| `ref`        | Current `Program/Routine:index`            |
| `routineRef` | Containing routine reference               |
| `index`      | Current zero-based index                   |
| `text`       | Ladder mnemonic text                       |
| `comment`    | Read-only comment; `None` means no comment |

| Project function                             | Meaning                                                                      |
| -------------------------------------------- | ---------------------------------------------------------------------------- |
| `getRoutineRungs(routine)`                   | Ordered list of `Rung`; empty for a non-ladder routine                       |
| `appendRung(routine, text, comment=None)`    | Append a rung and return its handle                                          |
| `parseRung(rung.text)`                       | Independent `RungGraph` for the current text                                 |
| `replaceRungText(rung, text)`                | Replace complete logic, preserving comment and rung type; canonicalizes text |
| `insertRungBefore(rung, text, comment=None)` | Insert a rung and return its handle                                          |
| `deleteRung(rung)`                           | Delete the rung; later use of its handle is refused                          |
| `setRungComment(rung, comment)`              | Set the comment; `None` removes it                                           |

Rung handles survive insertions and deletions around them by updating their current position.
References written as strings remain positional.

```python
import logicly

with logicly.project.transform("plc/Conveyor", dryRun=True) as tree:
    routine = logicly.project.getRoutine(tree, "MainProgram/Main")
    rung = logicly.project.getRoutineRungs(routine)[0]
    logicly.project.setRungComment(rung, "Run until the stop command is active.")
    print(rung.ref, rung.text)
```

## parseRung and RungGraph

`parseRung(text)` returns a `RungGraph` without loading a project.
It checks syntax, not project tag declarations.

```python
import logicly

graph = logicly.project.parseRung("XIC(Motor.Start)OTE(LineRunning);")
logicly.project.rewriteOperand(graph, "Motor", "Pump")
print(logicly.project.toText(graph))
```

| Project function or graph field                           | Meaning                                                                |
| --------------------------------------------------------- | ---------------------------------------------------------------------- |
| `rewriteOperand(graph, old, new, *, subscripts="follow")` | Rewrite matching tag operands and return this graph for chaining       |
| `getInstructions(graph)`                                  | List of `(mnemonic, operand_list)` tuples                              |
| `toText(graph)`                                           | Canonical rung text                                                    |
| `graph.changedCount`                                      | Cumulative changed operand count                                       |
| `graph.leftAloneCount`                                    | Cumulative operands left unchanged by the rewrite                      |
| `graph.declined`                                          | Operands naming the old symbol that the rewrite could not safely parse |

`subscripts="follow"` rewrites matching symbols inside indexes too.
`subscripts="leave"` leaves an index such as `Data[Old]` unchanged while retargeting direct uses of `Old`.
The graph changes only itself; call `logicly.project.replaceRungText(rung, logicly.project.toText(graph))` to update a tree rung.

## Tags

The `scope` is `"controller"` or the program name.
Where optional, omitting it refuses a name declared in several scopes rather than guessing.
These operations edit project declarations and stored values, not the running controller.
They do not edit AOI parameter or local-tag declarations.

| Project function                                                                                       | Purpose and return                                                            |
| ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| `renameTag(project, name, to, scope=None)`                                                             | Rename the declaration and reachable references; returns rewritten rung count |
| `setTagDataType(project, name, dataType, scope=None)`                                                  | Change type; returns discarded stored values                                  |
| `declareTag(project, name, dataType, scope="controller", dimensions=(), description=None, value=None)` | Create a declaration                                                          |
| `setTagAttributes(project, name, scope=None, *, radix=None, externalAccess=None, constant=None)`       | Change only supplied attributes                                               |
| `setTagDimensions(project, name, dimensions, scope=None)`                                              | Change extents; empty sequence makes a scalar; returns discarded values       |
| `setTagValue(project, name, value, scope=None)`                                                        | Replace stored data or update selected member paths                           |
| `declareAlias(project, name, aliasFor, scope="controller", description=None)`                          | Create or repoint an alias, or convert a value tag; returns discarded data    |
| `setTagMemberDescription(project, name, member, description, scope=None)`                              | Set member/element description; `None` or empty removes it                    |
| `deleteTag(project, name, scope=None)`                                                                 | Remove the declaration; final validation still checks remaining references    |

Renaming a controller tag respects program-local names that shadow it.
Supported structured-text references are updated too.
A controller tag that the safety tag map names, as the standard or the safety tag of an entry, is renamed in the map in the same save.
On a [sealed controller](#safety-content-on-a-sealed-controller), a rename of a tag the map names, or one that would rewrite a safety routine or a safety tag, refuses `sealed`: rename the tag in Studio.
The report's `unreachedReferences` lists references the operation did not update, such as unsupported content or a map entry it could not read.
Do not assume a rename reached every routine language.

Deleting a mapped tag, making it an alias, or changing the data type or dimensions of one tag of a mapped pair, is not refused.
Final validation reports the entry as `safety-tag-map`, and the finding stops the save.
On a sealed controller the safety tag of the pair is safety content, so these changes to it refuse `sealed` instead; the standard tag of the pair still ends in the finding.

`logicly.project.TagValue` describes stored values: BOOL or number, a `str` for a string, nested lists/tuples for arrays, or a map of member paths.
A STRING or string-type tag, member or element takes a `str` of ASCII characters; its `LEN` follows the text, and a path into its `LEN` or `DATA` is refused.
A built-in type's members take values too: `TIMER`, `COUNTER`, `CONTROL`, `PID`, `PID_ENHANCED`, `FBD_TIMER`, `CONNECTION_STATUS`, `SFC_STEP`, `SFC_ACTION` and `SFC_STOP`.
A BOOL member packed in a word, such as a PID's `SWM` in `CTL`, is written in both; a word given sets its members.
`MESSAGE` keeps its configuration as message parameters, which logicly does not write, so its members take no value; validation still checks a path into one, such as `Request.DN`.
Every value written follows the layout Studio exports, and every value not written is kept as stored.
An incompatible value is refused. Partial member updates need readable stored data; L5K-only data cannot be preserved by a partial update.

```python
import logicly

with logicly.project.transform("plc/Conveyor", dryRun=True) as tree:
    logicly.project.declareTag(tree, "Samples", "DINT", dimensions=(3,), value=[0, 0, 0])
    logicly.project.setTagValue(tree, "Motor", {"Start": False, "Stop": True})
    logicly.project.declareTag(tree, "Loop", "PID", value={"SWM": True, "KP": 2.5})
    logicly.project.declareTag(tree, "Banner", "STRING", value="Line 1 running")
    logicly.project.setTagMemberDescription(tree, "Motor", "Stop", "Stop request")
```

## Data types and DataTypeMember

`DataTypeMember(name, dataType, dimension=None, radix=None, externalAccess=None, description=None)` describes one visible UDT member.
`dimension` is a single member-array extent, not the tag editor's multidimensional sequence.
For an existing member, `None` preserves omitted metadata where it still fits the type. An empty description removes the text.

| Project function                                                | Purpose                                                                              |
| --------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `upsertDataType(project, name, members=None, description=None)` | Create or change a UDT; supplied members replace its visible member list in order    |
| `addDataTypeMember(project, dataType, member)`                  | Append a member                                                                      |
| `deleteDataType(project, name)`                                 | Delete an unused type; refuses a type still used by a tag, member or AOI declaration |

`upsertDataType` and `addDataTypeMember` return `list[DiscardedValue]`.
Changing a UDT's storage layout lays out again the stored data of affected tags, including nested uses, and AOI defaults holding the type.
Each value the new layout still has a place for is kept as stored. A new member or element takes its default.
A value with no place, such as an element past a shrunk array or a member whose type changed, is returned.
So is data held only as L5K, which describes the old layout and cannot be read.
Read the returned list and `tree.report.discardedValues`.

```python
import logicly

with logicly.project.transform("plc/Conveyor", dryRun=True) as tree:
    logicly.project.upsertDataType(tree, "Demand", members=[
        logicly.project.DataTypeMember("Enabled", "BOOL"),
        logicly.project.DataTypeMember("Speed", "REAL", description="Requested speed"),
    ])
    logicly.project.declareTag(tree, "LineDemand", "Demand")
```

## Export one add-on instruction

`exportInstruction(tree, name, path)` writes add-on instruction `name` from the exploded project at `tree` to the L5X at `path`, as Studio exports one instruction: the instruction and the add-on instructions and data types it uses, for Studio to import into another project. It works offline, with no transform and no daemon, and returns an `InstructionExport`.

- A finding Studio has not accepted in the instruction, or in an instruction or data type it uses, raises `logicly.errors.ValidationFailed` and writes nothing.
- A finding elsewhere in the project does not stop it. `notChecked` lists the rest of the project.
- A name the project defines no add-on instruction by raises `Refused` with code `no_such_instruction`.

```python
import logicly

exported = logicly.project.exportInstruction("plc/Conveyor", "Debounce", "Debounce.L5X")
print(exported.byteCount, exported.notChecked)
```

## Reports and data records

| Type                | Fields                                                                                                                                                    |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Finding`           | `where`, `file`, `rule`, `message`                                                                                                                        |
| `DiscardedValue`    | `tag`, `reason`                                                                                                                                           |
| `TransformReport`   | `dryRun`, `findings`, `accepted`, `warnings`, `affectedFiles`, `writtenFiles`, `removedFiles`, `unwrittenFiles`, `discardedValues`, `unreachedReferences` |
| `InstructionExport` | `path`, `byteCount`, `accepted`, `warnings`, `notChecked` (each a `(what, why)` pair)                                                                     |

`affectedFiles` is the proposed set of touched files, even for a dry run or validation refusal.
`writtenFiles`, `removedFiles` and `unwrittenFiles` describe the actual save.
`logicly.errors.SaveFailed` carries the report after a partial file failure.
Printing the report gives a readable summary; inspect its fields for automation.

[Python overview](Python-automation) · [Error reference](Python-errors)
