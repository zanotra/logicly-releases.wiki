# Conventions: line

How logic is written to this standard. **This document is the style authority**: where it and any
skill pack disagree, this wins. Anyone (human or agent) authoring logic here reads it first and
matches what it says.

Drafted from: the Conveyor program, its `MainProgram` and `Diagnostics` programs
Reviewed by: a controls engineer, before the line standard's first version

## Tag naming

- Controller scope: what more than one program reads, named for the thing it is: `Motor`,
  `LineRunning`.
- Program scope: what one program alone uses, named for the moment it holds: `StartPressed`.
- Casing and separators: PascalCase, no separators.
- Prefixes or suffixes that carry meaning: `Bypass` ends a tag that overrides an interlock.

## Shared definitions

- Add-on instructions and data types: from the `Library` project, as released in
  https://github.com/example/plc-library. Change one there, never in a line's own copy.

## Program and routine structure

- Program breakdown: one program per job, `MainProgram` for the line and `Diagnostics` for its
  health.
- Routine naming and ordering: `Main` first, then a routine per concern (`IOMap`, `Totals`).
- The main routine and what it does: dispatch and the line's own state, nothing per device.
- Where a new rung goes in an existing routine: after the rungs it depends on.

## Alarm pattern

No pattern yet: match the neighbouring routine.

## Mode-selection pattern

No pattern yet: match the neighbouring routine.

## Comment style

- What earns a rung comment: every rung that writes a tag another program reads.
- Voice and tense: present tense, describing the condition: "Line runs while the motor runs".

## Tests

- Specs: `tests/specs`, the default spec root.
- The check profile: `default`.

## House rules

- Debounce an input through the `Debounce` add-on instruction, never a timer of its own.
