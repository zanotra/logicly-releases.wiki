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
**Name** is always shown, **Scope** shows in **All scopes**, and **Value** shows while the tab is online with **Values** on.
A column the project's files do not hold is not offered: Design Workbench's **Value** and CCW's **Project Value** are the editor's online values, and Design Workbench's **External Access** is not read.

| Tool             | Shown at first                                                                  | Offered as well                                          |
| ---------------- | ------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Studio 5000      | Data Type, Description, and Alias For when a tag in the list is an alias        | Usage, Base Tag, External Access, Constant, Style, Class |
| CCW              | Data Type, Dimension, Initial Value, Comment, and Alias when a variable has one | Retained, String Size                                    |
| Design Workbench | Data Type, Dimension, Comment, Initial Value, and Alias when a variable has one | String Size, Attribute                                   |

![The Conveyor project's Controller Tags with the columns menu open](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/tag-columns.png)

A definition's parameters and local tags, and a data type's members, have a columns button of their own beside their heading.

## Data types

Expand **Data Types** and open a type.
It opens in a tab beside your routines, by the same clicks as a scope's tags.
The tab lists its members with their type, **Style** and description, and offers **External Access** from its columns button.
Its uses lead to tags, other types and add-on instruction declarations.
A type the agent changed says how beside its file, and that leads to its changes.

```sh
logicly inspect type MotorCmd
```

## Add-on instructions

Expand **Add-On Instructions**, then a definition, and open **Parameters and Local Tags**.
Its tab lists parameters and local tags, each with its **Default**, its uses and its routines, and says what the agent changed.
An alias parameter shows its **Alias For**, and the columns button offers **Style**, **External Access** and, for a parameter, **Constant**.

```sh
logicly inspect aoi Debounce
logicly rung AOI:Debounce/Logic:0
```

A call draws as Studio draws it: each visible parameter by name, inputs in the box's left half and outputs in its right. A visible parameter the call leaves unpassed shows its instance's value, and each visible BOOL output is a `-(Name)-` pin outside the box's right edge, lit by the instance's bit online.
Right-click a call for **Open instruction logic**, the definition's logic as that call runs it, or **Open instance tag**, the tag that backs the call.

AOI logic can be read, searched and pinned.
Logic opened from a call can go online at that instance's values. Opened from the tree it has no online overlay, because live values belong to a particular instance.

## I/O modules

Expand **I/O Configuration** and open a module.
Its tab shows its position, configuration, connections and references, and what the agent changed.

```sh
logicly inspect module Inputs
logicly inspect tag Local:1:I
```

## Files and project index

The **Files** panel shows workspace files, including specs and models.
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
Refresh it after edits before using positional rung references in scripts.

[Inspection commands](CLI-inspect) · [References](References-and-rung-text) · [Live tags](Live-tags)
