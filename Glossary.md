# Glossary

| Term            | Meaning                                                                                                   |
| --------------- | --------------------------------------------------------------------------------------------------------- |
| ACD             | Studio 5000's project file format. Logicly uses Studio to read or write it                                |
| Agent, coding   | An AI tool that edits your workspace files                                                                |
| Agent, engine   | A Windows service connecting Studio, Echo and controller access to the daemon                             |
| AOI             | Add-on instruction, with parameters, local tags and routines                                              |
| Arm             | A person's permission for hardware writes to one target until disarmed or the engine session ends         |
| Baseline        | Git commit used to show project changes                                                                   |
| Case            | One execution of a spec, including one parameter combination from `each`                                  |
| Correlate       | Compare the target's uploaded project with the current workspace tree                                     |
| Daemon          | Logicly's background service, shared by the viewer and commands                                           |
| Derived project | Generated simulation copy of a parent project                                                             |
| Echo            | FactoryTalk Logix Echo, Rockwell's controller emulator                                                    |
| Engine          | The process providing controller, Studio and Echo operations                                              |
| Explode         | Import one L5X or ACD into an editable project tree                                                       |
| Finding         | A validation error or warning with a location and rule                                                    |
| Fragment        | Reusable test steps inserted with `use`; not an independent test                                          |
| Harness         | `harness.yaml`: the project a workspace's specs resolve against, its models and its spec root             |
| Spec root       | The directory whose `.yaml` and `.yml` files are the workspace's specs                                    |
| Hold            | Exclusive run ownership, or simulation ownership that permits interactive writes; not hardware permission |
| Implode         | Validate and gather a project tree into L5X or ACD                                                        |
| L5X             | Studio 5000's XML export format                                                                           |
| Model           | Python code providing simulated plant or peer-machine behavior                                            |
| Online          | Reading values from the selected target in this viewer tab                                                |
| Pairing         | A target name's recorded association with a controller identity                                           |
| Pin             | Saved project reference and optional note for a person or agent                                           |
| Project         | One imported controller program within a workspace                                                        |
| Quality         | Whether a reading is current, stale, absent or in error                                                   |
| Reference       | An address within a project, such as `MainProgram/Main:0`                                                 |
| RLL             | Relay ladder logic, represented by rung mnemonic text                                                     |
| Run             | One invocation of one spec or a directory of specs, with recorded cases and results                       |
| Simulation      | Interactive execution of the harness's models against a target, without a test verdict                    |
| Snapshot        | Saved Echo logic, data, time and execution state                                                          |
| Spec            | YAML describing writes and sampled assertions                                                             |
| Target          | Saved connection name for a controller or emulator                                                        |
| Tree            | Editable files produced by explode                                                                        |
| UDT             | User-defined data type                                                                                    |
| Validate        | Check the project's supported static rules                                                                |
| Verify          | Import and compile the project in Studio                                                                  |
| Via             | The enrolled engine assigned to a target; absent means local                                              |
| Workspace       | Folder holding projects, tests and shared registrations                                                   |

[Home](Home) · [First project](First-project)
