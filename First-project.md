# Your first project

Open a small Conveyor project, inspect its ladder and export it again.
This walkthrough needs no controller, Studio installation or Python environment.

## 1. Download the example

Save [Conveyor.L5X](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/Conveyor.L5X) to your computer.
You can use your own Studio L5X export instead.

For change comparisons, install [Git](https://git-scm.com/install/) before importing.
If Git has no author identity, set your own name and email:

```sh
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 2. Create a workspace

Open Logicly. With no workspace yet, it opens on **Add a workspace**.
Choose a folder on the computer running Logicly, then choose **Add workspace**.

Or use a terminal:

```sh
logicly start
logicly workspace add ./plant
cd plant
```

Open the URL printed by `logicly start` if you use the browser viewer.
Paths entered in the viewer refer to the daemon computer, which may differ from your browser computer.

## 3. Import the L5X

A new workspace goes straight on to **Add a project**. Under **This computer**, choose **Choose an L5X or ACD**, select `Conveyor.L5X`, then choose **Explode**.
The app calls this operation **Explode**: one export becomes a folder of editable files.

![The Add a project dialog with the Conveyor L5X selected](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/import-project.png)

Terminal equivalent, with your actual download path:

```sh
logicly explode /path/to/Conveyor.L5X
```

Logicly registers the project and opens its main routine.
When Git is available, it creates an initial commit for a workspace outside an existing repository.
If Git setup fails, the project still opens and the command explains how to create the baseline.

## 4. Explore the ladder

1. Expand **Tasks > MainTask > MainProgram** in the project tree.
2. Open **Main**.
3. Select rung **0**.
4. Open the **Inspector** to read its text and referenced tags.

Rung 0 seals in `LineRunning` until `Motor.Stop` becomes true.
Rung 1 drives `Motor.Start`. The **IOMap** routine maps physical I/O.

![The Conveyor main routine with a selected rung and Inspector](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/ladder.png)

Try the same inspection in a terminal:

```sh
logicly rung MainProgram/Main:0
logicly inspect tag Motor.Stop
logicly search LineRunning
```

## 5. Validate and export

```sh
logicly validate
logicly implode -o Conveyor-reviewed.L5X
```

The unchanged example should report no findings and produce `Conveyor-reviewed.L5X`.
Read the coverage statement with the result. Export checks project structure, not runtime behavior.

For a real project, continue with Studio verification and behavior testing before commissioning.

**Next:** [Work with an AI agent](AI-agent) · [Viewer tour](Viewer-tour) · [Run your first test](Run-tests)
