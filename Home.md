# Logicly user guide

Logicly helps you work on Studio 5000 projects with a coding agent, an editor or Python scripts.
Import a project, review its ladder, check changes and test behavior on an emulator or controller.

**New to Logicly?** [Install the app](Install-and-update), then [open your first project](First-project).

![Conveyor project open in Logicly, with ladder, project tree and a pinned note](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/ladder.png)

## Start here

| I want to...                            | Read                                                               |
| --------------------------------------- | ------------------------------------------------------------------ |
| Install Logicly or update it            | [Install and update](Install-and-update)                           |
| Try a small example                     | [First project](First-project)                                     |
| Learn the screen                        | [Viewer tour](Viewer-tour)                                         |
| Ask an AI agent to change logic         | [Work with an AI agent](AI-agent)                                  |
| Inspect a diff or get a pass/fail check | [Review changes](Review-changes), [Check a change](Check-a-change) |
| Validate and export L5X or ACD          | [Validate and export](Validate-and-export)                         |
| Check a CCW or Design Workbench project | [Micro800 projects](Micro800-projects)                             |

## Connect, simulate and test

| I want to...                                    | Read                                                                                                   |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Connect a controller or emulator                | [Targets](Targets), [Live tags](Live-tags)                                                             |
| Use Studio or Echo on another computer          | [Windows engine](Windows-engine), [Studio operations](Studio-operations)                               |
| Create an Echo controller                       | [Echo controllers](Echo-controllers)                                                                   |
| Play an existing plant interactively (sessions) | [Plant view](Plant-view#sessions), [Plant models](Plant-models#play-the-plant-in-a-session)            |
| Build a simulation and plant model from scratch | [Simulation projects](Simulation-projects), [Build a plant from a layout](Build-a-plant-from-a-layout) |
| Inject a fault or jam into a plant              | [Break a plant with an action](Break-a-plant-with-an-action)                                           |
| Check behavior with repeatable test specs       | [Run tests](Run-tests), [Results and history](Results-and-history)                                     |
| Run offline checks in GitHub Actions            | [Check in GitHub Actions](Check-in-GitHub-Actions)                                                     |
| Run Echo test specs from CI                     | [Run specs in CI](Run-specs-in-CI)                                                                     |

## Reference

- [Every CLI command and option](Command-reference)
- [Every test-spec field](Test-spec-reference)
- [Every GitHub Action input and output](GitHub-Action-reference)
- [Python automation and API](Python-automation)
- [Settings and keyboard shortcuts](Settings-and-shortcuts)
- [Workspace files and configuration](Files-and-configuration)
- [Troubleshooting](Troubleshooting)
- [Terms used in this guide](Glossary)

## What you need

| Task                                                                 | Requirements                                        |
| -------------------------------------------------------------------- | --------------------------------------------------- |
| Import L5X, view, edit, validate and export                          | Logicly on Windows, macOS or Linux                  |
| Compare changes with earlier versions                                | Git, with a first commit in the workspace           |
| Read and write controller tags                                       | A reachable Logix controller or emulator            |
| Use ACD files, Studio verification, downloads or revision conversion | Windows with Studio 5000 and the Logix Designer SDK |
| Manage Echo controllers, snapshots and time                          | Windows with FactoryTalk Logix Echo and its SDK     |
| Run Python scripts or plant models                                   | Nothing more: scripting comes with Logicly          |
| Check a Micro800 project from CCW or Design Workbench                | Logicly and Git: neither tool needs to be installed |

You can keep the viewer on macOS or Linux and connect a [Windows engine](Windows-engine) for Studio and Echo operations.
Logicly does not include Rockwell software or licenses.

This guide covers **Logicly 0.25.0**. Screenshots show that release running generic examples.
Use `logicly --version` to check your installation.

[Download Logicly](https://github.com/zanotra/logicly-releases/releases/latest) · [Report a problem](https://github.com/zanotra/logicly-releases/issues)
