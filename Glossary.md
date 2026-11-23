# Glossary

| Term            | Meaning                                                                                                                                        |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| ACD             | Studio 5000's project file format. Logicly uses Studio to read or write it                                                                     |
| ACD repository  | A Git repository that commits each ACD with its exported tree beside it, set up by `git install-hooks`                                         |
| Agent, coding   | An AI tool that edits your workspace files                                                                                                     |
| Agent, engine   | A Windows service connecting Studio, Echo and controller access to the daemon                                                                  |
| AOI             | Add-on instruction, with parameters, local tags and routines                                                                                   |
| Arm             | A person's permission for hardware writes to one target until disarmed or the engine session ends                                              |
| Baseline        | Git commit used to show project changes                                                                                                        |
| Case            | One execution of a spec, including one parameter combination from `each`                                                                       |
| Check           | `logicly check`: validate, changes, rules and test, each a section of one report                                                               |
| Correlate       | Compare the target's uploaded project with the current workspace tree                                                                          |
| Daemon          | Logicly's background service, shared by the viewer and commands                                                                                |
| Derived project | Generated simulation copy of a parent project                                                                                                  |
| Echo            | FactoryTalk Logix Echo, Rockwell's controller emulator                                                                                         |
| Engine          | The process providing controller, Studio and Echo operations                                                                                   |
| Explode         | Import one L5X or ACD into an editable project tree                                                                                            |
| Replace         | Explode a newer backup of a project in place of its tree, so its changes show against the last commit                                          |
| Finding         | A validation error or warning with a location and rule                                                                                         |
| Fragment        | Reusable test steps inserted with `use`; not an independent test                                                                               |
| Harness         | The `harness` section of `logicly.yaml`: the project, or system, a workspace's specs resolve against, its models and its spec root             |
| Spec root       | The directory whose `.yaml` and `.yml` files are the workspace's specs                                                                         |
| Standard        | What a workspace's logic is written to: conventions in Markdown and rule settings, named and versioned, kept in your library                   |
| Library         | The standards you keep in Logicly's own files on your computer, the latest version of each                                                     |
| Hold            | Exclusive run ownership, or simulation ownership that permits interactive writes; not hardware permission                                      |
| Implode         | Validate and gather a project tree into L5X or ACD                                                                                             |
| Kind            | The dotted name of one sort of check result, such as `validate.duplicate-writer`                                                               |
| L5X             | Studio 5000's XML export format                                                                                                                |
| Micro800        | A project CCW or Design Workbench keeps for a Micro800 controller. Logicly reads and checks its logic: [Micro800 projects](Micro800-projects)  |
| `.stf`          | A Micro800 program's, function block's or function's logic as text, which CCW writes on every save, and Design Workbench writes on every build |
| Model           | Python code providing simulated plant or peer-machine behavior                                                                                 |
| Online          | Reading values from the selected target in this viewer tab                                                                                     |
| Pairing         | A target name's recorded association with a controller identity                                                                                |
| Pin             | Saved project reference and optional note for a person or agent                                                                                |
| Profile         | `default` or `strict`: what fails a check. `strict` fails a validation warning                                                                 |
| Project         | One imported controller program within a workspace                                                                                             |
| Quality         | Whether a reading is current, stale, absent or in error                                                                                        |
| Reference       | An address within a project, such as `MainProgram/Main:0`                                                                                      |
| RLL             | Relay ladder logic, represented by rung mnemonic text                                                                                          |
| Run             | One invocation of one spec or a directory of specs, with recorded cases and results                                                            |
| Simulation      | Interactive execution of the harness's models against a target, without a test verdict                                                         |
| Snapshot        | Saved Echo logic, data, time and execution state                                                                                               |
| Spec            | YAML describing writes and sampled assertions                                                                                                  |
| System          | Controllers a harness tests together, each address of their specs and models qualified with one's name: `skid/FromLine.Word`                   |
| Suppression     | A reasoned decision that a kind of check result does not count somewhere                                                                       |
| Target          | Saved connection name for a controller or emulator                                                                                             |
| Text ladder     | A routine as rung text, one comment and rung per block, as `git diff` shows it in an ACD repository and `logicly mcp` shows a rung             |
| Tree            | Editable files produced by explode                                                                                                             |
| UDT             | User-defined data type                                                                                                                         |
| Validate        | Check the project's supported static rules                                                                                                     |
| Verify          | Import and compile the project in Studio                                                                                                       |
| Via             | The enrolled engine assigned to a target; absent means local                                                                                   |
| Workspace       | Folder holding projects, tests and shared registrations                                                                                        |
| Workspace file  | `logicly.yaml` at the workspace root: the harness, what a check runs under, and the standard the workspace carries a copy of                   |

[Home](Home) · [First project](First-project)
