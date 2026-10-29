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

1. Open **Controller Tags** at the top of the project tree, or a program's tags above its routines.
   They open in a tab, as a routine does: on a double-click while you are reading a routine, and
   on a single click anywhere else.
2. Select a tag.
3. Select a reference to open its rung or structured-text location.

The tab's **Scope** picker shows another program's tags in the same tab, or **All scopes** when
you have a name and not the scope it was declared at. A tag the agent changed carries git's letter,
which opens its changes; a removed tag is listed last, struck through. **Changed** lists only those.

![Motor.Stop definition and cross-references in the running app](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tag-references.png)

Expand a structure or array to inspect its members.
A member reference, such as `Motor.Stop`, narrows the results to that member.
Uses of a containing structure appear separately.
**Stored values** lists the values the project file holds for the tag, not the controller's live values.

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

Expand **Add-On Instructions**. Each definition is a folder, as in Studio.
Its **Parameters and Local Tags** row opens the definition's parameters and local tags, each with its **Default**, its uses and its routines, which follow in the folder.

```sh
logicly inspect aoi Debounce
logicly rung AOI:Debounce/Logic:0
```

A call draws each visible parameter by name. A visible parameter the call leaves unpassed shows its instance's value, and each visible BOOL output is a pin on the box's right edge.
Right-click a call for **Open instruction logic**, the definition's logic as that call runs it, or **Open instance tag**, the tag that backs the call.

AOI logic can be read, searched and pinned.
Logic opened from a call can go online at that instance's values. Opened from the tree it has no online overlay, because live values belong to a particular instance.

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
