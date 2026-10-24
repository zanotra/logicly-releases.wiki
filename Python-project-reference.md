# Python project API

All names on this page are available from `logicly` unless a module is stated.
Paths name exploded project trees, not L5X files or workspace roots.

## transform and Tree

```python
with logicly.transform(path, dry_run=False) as tree:
    tree.tags.add("RunPermissive", "BOOL", value=True)
print(tree.report)
```

`transform(path, *, dry_run=False)` returns a context manager yielding a `Tree`.
It loads, edits, validates and saves, in that order.
An exception in the block abandons all edits. Blocking validation findings raise `Findings` and save nothing.
Warnings do not block saving. `dry_run=True` performs the checks and reports proposed changes without writing.
Use the handles inside the block; the transform is finished afterward.

| Tree member            | Result                                                                     |
| ---------------------- | -------------------------------------------------------------------------- |
| `path`                 | Loaded tree directory                                                      |
| `tags`                 | `Tags` editor                                                              |
| `data_types`           | `DataTypes` editor                                                         |
| `report`               | `TransformReport`, complete after the block                                |
| `routine(ref)`         | One `Routine`; accepts `Program/Routine` or `AOI:Name/Routine`             |
| `routines()`           | List of routine handles                                                    |
| `rungs()`              | Program ladder rungs in project order; excludes AOI rungs                  |
| `rungs_naming(symbol)` | Program rungs with operands naming the symbol, case-insensitively          |
| `validate()`           | Current blocking `Finding` list without saving; exit still validates again |

A rung that cannot parse contributes no match to `rungs_naming`.
Inspect validation and the transform report rather than treating an empty search as proof of absence.
AOI routines can be addressed for inspection, but AOI rung edits are refused.

## Routine and Rung

| Routine member               | Meaning                                                |
| ---------------------------- | ------------------------------------------------------ |
| `ref`                        | Routine reference                                      |
| `rungs()`                    | Ordered list of `Rung`; empty for a non-ladder routine |
| `append(text, comment=None)` | Append a rung and return its handle                    |

| Rung member                         | Meaning                                                                      |
| ----------------------------------- | ---------------------------------------------------------------------------- |
| `ref`                               | Current `Program/Routine:index`                                              |
| `routine`                           | Containing routine reference                                                 |
| `index`                             | Current zero-based index                                                     |
| `text`                              | Ladder mnemonic text                                                         |
| `comment`                           | Get or set the comment; `None` removes it                                    |
| `parse()`                           | A `RungGraph` for the current text                                           |
| `replace(text)`                     | Replace complete logic, preserving comment and rung type; canonicalizes text |
| `insert_before(text, comment=None)` | Insert a rung and return its handle                                          |
| `delete()`                          | Delete the rung; later use of its handle is refused                          |

Rung handles survive insertions and deletions around them by updating their current position.
References written as strings remain positional.

```python
with logicly.transform("Conveyor", dry_run=True) as tree:
    rung = tree.routine("MainProgram/Main").rungs()[0]
    rung.comment = "Run until the stop command is active."
    print(rung.ref, rung.text)
```

## parse_rung and RungGraph

`parse_rung(text)` and `RungGraph(text)` parse one rung without loading a project.
They check syntax, not project tag declarations.

```python
graph = logicly.parse_rung("XIC(Motor.Start)OTE(LineRunning);")
graph.rewrite_operand("Motor", "Pump")
print(graph.text())
```

| Member                                              | Meaning                                                                |
| --------------------------------------------------- | ---------------------------------------------------------------------- |
| `rewrite_operand(old, new, *, subscripts="follow")` | Rewrite matching tag operands and return this graph for chaining       |
| `instructions()`                                    | List of `(mnemonic, operand_list)` tuples                              |
| `text()`                                            | Canonical rung text                                                    |
| `changed`                                           | Cumulative changed operand count                                       |
| `left_alone`                                        | Cumulative operands left unchanged by the rewrite                      |
| `declined`                                          | Operands naming the old symbol that the rewrite could not safely parse |

`subscripts="follow"` rewrites matching symbols inside indexes too.
`subscripts="leave"` leaves an index such as `Data[Old]` unchanged while retargeting direct uses of `Old`.
The graph changes only itself; call `rung.replace(graph.text())` to update a tree rung.

## Tags

The `scope` is `"controller"` or the program name.
Where optional, omitting it refuses a name declared in several scopes rather than guessing.
These operations edit project declarations and stored values, not the running controller.
They do not edit AOI parameter or local-tag declarations.

| Method                                                                                  | Purpose and return                                                            |
| --------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `rename(name, to, scope=None)`                                                          | Rename the declaration and reachable references; returns rewritten rung count |
| `retype(name, data_type, scope=None)`                                                   | Change type; returns discarded stored values                                  |
| `add(name, data_type, scope="controller", dimensions=(), description=None, value=None)` | Create a declaration                                                          |
| `set(name, scope=None, *, radix=None, external_access=None, constant=None)`             | Change only supplied attributes                                               |
| `redimension(name, dimensions, scope=None)`                                             | Change extents; empty sequence makes a scalar; returns discarded values       |
| `set_value(name, value, scope=None)`                                                    | Replace stored data or update selected member paths                           |
| `alias(name, alias_for, scope="controller", description=None)`                          | Create or repoint an alias, or convert a value tag; returns discarded data    |
| `describe_member(name, member, description, scope=None)`                                | Set member/element description; `None` or empty removes it                    |
| `delete(name, scope=None)`                                                              | Remove the declaration; final validation still checks remaining references    |

Renaming a controller tag respects program-local names that shadow it.
Supported structured-text references are updated too.
The report's `unreached` lists references the operation did not update, such as unsupported content.
Do not assume a rename reached every routine language.

`logicly.project.TagValue` describes stored values: BOOL or number, nested lists/tuples for arrays, or a map of member paths.
An incompatible value is refused. Partial member updates need readable stored data; L5K-only data cannot be preserved by a partial update.

```python
with logicly.transform("Conveyor", dry_run=True) as tree:
    tree.tags.add("Samples", "DINT", dimensions=(3,), value=[0, 0, 0])
    tree.tags.set_value("Motor", {"Start": False, "Stop": True})
    tree.tags.describe_member("Motor", "Stop", "Stop request")
```

## DataTypes and Member

`Member(name, data_type, dimension=None, radix=None, external_access=None, description=None)` describes one visible UDT member.
`dimension` is a single member-array extent, not the tag editor's multidimensional sequence.
For an existing member, `None` preserves omitted metadata where it still fits the type. An empty description removes the text.

| Method                                         | Purpose                                                                              |
| ---------------------------------------------- | ------------------------------------------------------------------------------------ |
| `upsert(name, members=None, description=None)` | Create or change a UDT; supplied members replace its visible member list in order    |
| `add_member(data_type, member)`                | Append a member                                                                      |
| `delete(name)`                                 | Delete an unused type; refuses a type still used by a tag, member or AOI declaration |

`upsert` and `add_member` return `list[Discarded]`.
Changing a UDT's storage layout discards stored data from affected tags, including nested uses, because the old bytes no longer describe that layout.
Read the returned list and `tree.report.discarded`.

```python
with logicly.transform("Conveyor", dry_run=True) as tree:
    tree.data_types.upsert("Demand", members=[
        logicly.Member("Enabled", "BOOL"),
        logicly.Member("Speed", "REAL", description="Requested speed"),
    ])
    tree.tags.add("LineDemand", "Demand")
```

## Reports and data records

| Type              | Fields                                                                                                    |
| ----------------- | --------------------------------------------------------------------------------------------------------- |
| `Finding`         | `where`, `file`, `rule`, `message`                                                                        |
| `Discarded`       | `tag`, `reason`                                                                                           |
| `TransformReport` | `dry_run`, `findings`, `warnings`, `files`, `written`, `removed`, `not_written`, `discarded`, `unreached` |

`files` is the proposed set of touched files, even for a dry run or validation refusal.
`written`, `removed` and `not_written` describe the actual save.
`SaveFailed` carries the report after a partial file failure.
Printing the report gives a readable summary; inspect its fields for automation.

[Python overview](Python-automation) · [Error reference](Python-errors)
