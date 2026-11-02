# harness

Write the workspace's `harness.yaml` from what the workspace says today.

## Example

```sh
logicly harness init --project ConveyorSim
```

## What to know

`harness.yaml` names the project the specs resolve against, the model files every run and sim hosts, and the spec root. See [Files and configuration](Files-and-configuration#harness).

`init` writes it from the models the targets name and the spec root `.logicly/harnesses.json` names, then takes the models off the targets and removes that file. A target's `via` written as one name, as release 0.10.0 wrote it, becomes a list of that name. Logicly refuses a register that still names models, and a `.logicly/harnesses.json`, naming this command. Where neither is there, it writes a harness naming the project alone. Run again after a step failed, it keeps the `harness.yaml` it wrote, so long as what is left agrees with it, and finishes the rest.

`--project` names the project; without it, the workspace's only registered project is used. It refuses, moving nothing, where two targets name different models or the old file names several spec roots. Run again after a step failed, it finishes the rest where what is left agrees with the harness it wrote.

It edits the checkout's files and needs no daemon. A running daemon reads the target register again once it changes.

## harness

```text
logicly harness [OPTIONS] <COMMAND>
```

### Commands

| Name   | Description                                                                                                                                                                                                                                                                               |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `init` | Write harness.yaml at the workspace root: the project its specs resolve against, the models its targets name and the spec root .logicly/harnesses.json names, taking both off where they were, and write a via of one name as a list. Run again after a step failed, it finishes the rest |

## harness init

```text
logicly harness init [OPTIONS]
```

Write harness.yaml at the workspace root: the project its specs resolve against, the models its targets name and the spec root .logicly/harnesses.json names, taking both off where they were, and write a via of one name as a list. Run again after a step failed, it finishes the rest

### Options

| Name                  | Description                                                                         |
| --------------------- | ----------------------------------------------------------------------------------- |
| `--project <PROJECT>` | The registered project the specs resolve against (default: the only one registered) |
