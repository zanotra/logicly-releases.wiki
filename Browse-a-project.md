# Browse a project

Find a tag, see where it is used, and open the relevant logic.
These views read project files and work without a controller connection.

## Search

Click **Search** or press **Ctrl+K**.
Search looks through routine names, tag names, rung text and comments in the selected project.
A name matches when it holds the letters you type in order, so `mtrspd` finds `Motor_Speed`; rung text and comments match only what you type as typed.
Names holding what you typed come first, best match first, then rungs, then names holding its letters apart.
The letters that matched are highlighted.

Try `Motor` in the Conveyor example.

```sh
logicly search Motor --project Conveyor
```

## The project tree

The **Project** view lays a Logix project out under the headings Studio 5000's Controller Organizer has:

| Heading               | Holds                                                                                                                               |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| **Controller**        | **Controller Tags**, then **Controller Fault Handler** and **Power-Up Handler**, each holding the program the controller runs there |
| **Tasks**             | Each task with its programs in scan order, then **Unscheduled**: the programs no task scans. A periodic task shows its period       |
| **Motion Groups**     | Each motion group with its axes and coordinate systems, then **Ungrouped Axes**                                                     |
| **Assets**            | **Add-On Instructions**, and **Data Types** under **User-Defined**, **Strings** and **Add-On-Defined**                              |
| **I/O Configuration** | Each bus of the controller with the modules on it, and under a module the bus it carries                                            |

A heading is there even with nothing under it, as Studio shows it.
A program lists its tags, then its main routine, its icon marked with a 1, then its other routines by name.
Predefined and module-defined data types, trends and the logical model are not listed.
A [Micro800 project](Micro800-projects#read-it-in-the-viewer) is laid out as its own tool lays it out.

## Tags and cross-references

1. Open **Controller Tags** under **Controller**, or a program's tags above its routines.
   They open in a tab, as a routine does: on a double-click while you are reading a routine, and
   on a single click anywhere else. A [Micro800 project](Micro800-projects) calls them **Global
   Variables** and each program's **Local Variables**.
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
A JSR reads the tags it passes as inputs and writes those it takes back as returns, in a rung or a line of structured text alike.
Cross-references cover ladder and supported structured-text references, not FBD or SFC logic.

```sh
logicly inspect tag Motor.Stop
logicly inspect tag StartPressed --program MainProgram
```

Program tags use `Program:Tag` in the viewer and reference commands.
If a controller and program both declare the same name, select the scope explicitly.

### Columns

A tags table has the columns its project's tool lists, in the tool's order and under its headings.
Click the columns button beside the filter to show or hide one.
Your choice is kept in this browser for each tool's tags tables, so every Studio 5000 project's tags open the way you left them.
**Name** is always shown, **Scope** shows in **All scopes**, and **Value** shows while the tab is online.
A column the project's files do not hold is not offered: Design Workbench's **Value** and CCW's **Project Value** are the editor's online values, and Design Workbench's **External Access** is not read.

| Tool             | Shown at first                                                                  | Offered as well                                          |
| ---------------- | ------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Studio 5000      | Data Type, Description, and Alias For when a tag in the list is an alias        | Usage, Base Tag, External Access, Constant, Style, Class |
| CCW              | Data Type, Dimension, Initial Value, Comment, and Alias when a variable has one | Retained, String Size                                    |
| Design Workbench | Data Type, Dimension, Comment, Initial Value, and Alias when a variable has one | String Size, Attribute                                   |

![The Conveyor project's Controller Tags with the columns menu open](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tag-columns.png)

A definition's parameters and local tags, and a data type's members, have a columns button of their own beside their heading.

## Motion groups and axes

Expand **Motion Groups**, then a group, and open an axis or a coordinate system.
Each is a controller tag, so it opens that tag with its cross-references. The group's own row opens the group's tag.
An axis or coordinate system assigned to no group is under **Ungrouped Axes**.

## Data types

Expand **Data Types** under **Assets** and open a type under **User-Defined** or **Strings**.
It opens in a tab beside your routines, by the same clicks as a scope's tags.
A type under **Add-On-Defined** opens its add-on instruction's definition.
The tab lists its members with their type, **Style** and description, and offers **External Access** from its columns button.
Its uses lead to tags, other types and add-on instruction declarations.
A type the agent changed says how beside its file, and that leads to its changes.

```sh
logicly inspect type MotorCmd
```

## Add-on instructions

Expand **Add-On Instructions** under **Assets**, then a definition, and open **Parameters and Local Tags**.
Its tab lists parameters and local tags, each with its **Default**, its uses and its routines, and says what the agent changed.
An alias parameter shows its **Alias For**, and the columns button offers **Style**, **External Access** and, for a parameter, **Constant**.

```sh
logicly inspect aoi Debounce
logicly rung AOI:Debounce/Logic:0
```

A call draws as Studio draws it: each visible parameter by name, inputs in the box's left half and outputs in its right, with a thin line between the halves. A visible parameter the call leaves unpassed shows its instance's value, and each visible BOOL output is a `-(Name)-` pin outside the box's right edge, lit by the instance's bit online.
Right-click a call for **Open instruction logic**, the definition's logic as that call runs it, **Open instance tag**, the tag that backs the call, or **Properties**.

Double-click a call, or choose **Properties**, to list every parameter of its definition, including those its box does not show.
Each row gives the parameter's usage and type, the **Argument** the call passes for it, and the **Value** its instance holds: stored offline, the controller's online.
An InOut parameter's value is the argument's own. The list is read-only.

AOI logic can be read, searched and pinned.
**Instance**, above the logic, picks which call it is read as. It lists each call a program makes, by its backing tag and its rung, and you can search it.
Read as a call, the logic shows that instance's values, stored offline and the controller's online; opening the logic from a call picks that call.
A pick changes the tab you are in, and a selected rung stays selected.
Read as **None**, as it opens from the tree, it shows no values, because they belong to a particular instance.
A call inside another add-on instruction's logic has no one instance, so it is not listed and its properties show no values.

## Source-protected logic

Studio exports a source-protected add-on instruction or routine with its logic encoded, so logicly reads only its name, description and an instruction's parameters.
The project tree says **Not read** in place of its rung count, and its page says why. An instruction's page shows its parameters with a **Not read** badge, and no local tags or routines.
With **Changes** on, a protected routine shows its file's text changes.

What its logic names is unknown, so:

- A tag's cross-references name each protected routine that could use it, and `logicly check` lists protected logic as not checked rather than call a tag only it uses unused.
- Its rungs cannot be edited, and a tag it may name, or a data type it may use, cannot be renamed, retyped or deleted. Make those changes in Studio.
- `logicly rung` and `logicly inspect aoi` say `not read` where its rungs, local tags and routines would be.

The project exports with its protected logic as it came.

## I/O modules

Expand **I/O Configuration** and open a module.
Modules are listed by bus: the controller's backplane and its network, then under a rack or an adapter the chassis it carries. A module on a bus with slots has its slot before its name, such as `[1] Inputs`, and a bus lists the module that carries it in that module's own slot, as Studio does.
Its tab shows its position, configuration, connections and references, and what the agent changed.

```sh
logicly inspect module Inputs
logicly inspect tag Local:1:I
```

## Files and project index

The **Files** panel shows workspace files, including specs and models.
Files and folders Git ignores are named in grey.
A file or folder opens in a tab; a folder's subfolders open in its own tab, and its files beside it.
Opening a file is read-only. Change it in your editor or through your agent.

### Markdown files

A Markdown file (`.md` or `.markdown`) opens as a formatted document: your agent's notes, a README, `.logicly/context.md`.
Click **Source** to read its text with line numbers, and **Preview** to return.
A changed file still opens on **Changes** from the tree.

![A Markdown file of notes on the Conveyor line, shown formatted](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/markdown-preview.png)

| In the file                                                                | In the preview                                                 |
| -------------------------------------------------------------------------- | -------------------------------------------------------------- |
| A link to another workspace file or folder                                 | Opens it in a tab                                              |
| A link to a line of a file, such as `specs/start.yaml#L12`                 | Opens that file's text at the line                             |
| A link to a heading of the file                                            | Scrolls to it                                                  |
| A link to a heading of another file, such as `Install.md#update`           | Opens that file at the heading                                 |
| A web link                                                                 | Opens in your browser                                          |
| An image in the workspace (PNG, JPEG, GIF, WebP, AVIF or SVG, up to 8 MiB) | Shown                                                          |
| An image on the web                                                        | A link with the image's description. Logicly does not fetch it |
| HTML                                                                       | Shown as text, never run                                       |
| Front matter                                                               | Listed as its keys and values                                  |
| A fenced code block                                                        | Shown in a fixed-width font, without colouring                 |

Paths are read as a Git host reads them: relative to the file's folder, or from the workspace root when they start with `/`.
The address of the page opens the preview, the same address ending in `#source` opens the text, and one ending in a line such as `#L12` opens the text at that line.
The preview follows the file and its images as they are written.

Run `logicly index` for a project summary and saved cross-reference index.
Only that command writes the saved index, so run it again after edits before using positional rung references in scripts.

[Inspection commands](CLI-inspect) · [References](References-and-rung-text) · [Live tags](Live-tags)
