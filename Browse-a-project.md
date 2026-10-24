# Browse a project

Find a tag, see where it is used, and open the relevant logic.
These views read project files and work without a controller connection.

## Search

Click **Search** or press **Ctrl+K**.
Search looks through routine names, tag names, rung text and comments in the selected project.

Try `Motor` in the Conveyor example.

```sh
logicly search Motor --project Conveyor
```

## Tags and cross-references

1. Open **Tags**, or expand the tags in the project tree.
2. Select a tag.
3. Select a reference to open its rung or structured-text location.

![Motor.Stop definition and cross-references in the running app](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tag-references.png)

Expand a structure or array to inspect its members.
A member reference, such as `Motor.Stop`, narrows the results to that member.
Uses of a containing structure appear separately.

Read, write, read/write, latch and unlatch roles help you distinguish how logic uses the tag.
Cross-references cover ladder and supported structured-text references, not FBD or SFC logic.

```sh
logicly inspect tag Motor.Stop
logicly inspect tag StartPressed --program MainProgram
```

Program tags use `Program:Tag` in the viewer and reference commands.
If a controller and program both declare the same name, select the scope explicitly.

## Data types

Expand **Data Types** and open a type.
The page lists its members, types, dimensions, radix and descriptions.
Its uses lead to tags, other types and add-on instruction declarations.

```sh
logicly inspect type MotorCmd
```

## Add-on instructions

Expand **Add-On Instructions** and open a definition.
Inspect parameters, local tags, uses and its routines.

```sh
logicly inspect aoi Debounce
logicly rung AOI:Debounce/Logic:0
```

AOI logic can be read, searched and pinned.
It has no online overlay because live values belong to a particular instance.

## I/O modules

Expand **I/O Configuration** and open a module.
The page shows its position, configuration, connections and references.

```sh
logicly inspect module Inputs
logicly inspect tag Local:1:I
```

## Files and project index

The **Files** panel shows workspace files, including specs and models.
Opening a file is read-only. Change it in your editor or through your agent.

Run `logicly index` for a project summary and saved cross-reference index.
Refresh it after edits before using positional rung references in scripts.

[Inspection commands](CLI-inspect) · [References](References-and-rung-text) · [Live tags](Live-tags)
