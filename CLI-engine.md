# engine

Check the installed engine path and available controller, Studio and Echo operations.

## Example

```sh
logicly engine
```

## What to know

The normal installation keeps `Logicly.Engine` beside `logicly`, and the PLC library the engine reads tags through beside the engine: `libplctag.so`, `libplctag.dylib` or `plctag.dll`. Both executables have `.exe` extensions on Windows. `LOGICLY_ENGINE` can select another executable, which reads tags only with that library beside it.

This diagnostic checks the local engine. Use `logicly status` or `logicly agent list` for connected remote engines. See [Connect a Windows engine](Windows-engine).

## engine

```text
logicly engine [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
