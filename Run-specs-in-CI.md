# Run specs in CI

`logicly check` runs the workspace's specs only on a registered target, through a daemon that reaches it. A hosted runner reaches none, so run the check on a self-hosted runner beside the daemon, where every layer runs in one job and writes one report, or [split it across two jobs](#split-the-check-across-two-jobs) and merge their reports.

## Without a target

With no target named, `test` is not run and says why:

```text
test (version 1): not_run
  not checked (no target: name one with --target or check.target):
    - test

warn under the default profile: report c9ef287b12d7, clean at dc294c1
```

The check exits `0` for it, under `default` and `strict` alike.

Once `logicly.yaml` names `check.target`, a check with no daemon running is refused and exits `2`, and `strict` fails a `test` that did not run. So a job on a hosted runner, such as one for a fork, skips it:

```sh
logicly check --skip test --report report.json
```

Its `test` section then says `skipped by flag`, which no profile fails.

## Where the specs run

```text
runner + daemon  <────  engine agent + Echo
(macOS or Linux)        (Windows)
```

Echo runs on a Windows computer, and that computer accepts no inbound connection: its [engine agent](Windows-engine) dials out to the daemon. Nothing reaches Echo but through that agent, so the runner reaches the daemon the agent dials, and the daemon runs the cases on Echo.

The runner runs on the daemon's computer, as the user the daemon runs as. `check` finds the daemon the way every command does, and the daemon reads the runner's checkout from its own disk.

Run specs in CI on an Echo controller. A hardware target needs a person's [arm](Hardware-writes), and a CI job cannot give one. Attended cases need a person too: `check` records them `not-run`, which warns.

## Load the commit first

The specs check a tree only on a target whose last load logicly recorded is of that tree. A job's checkout is a workspace of its own, with no load recorded, so a check there fails `test` under every profile, naming the download that fixes it:

```text
test (version 1): fail
  error echo test.load: nothing records a load to echo, so no case ran: logicly download --project Conveyor --target echo
  not checked (not run, since the target is not shown to hold this tree):
    - the specs on echo
```

So the job downloads its tree before it checks, and where the harness declares a [start state](Run-tests#start-every-run-from-a-start-state), records it again after the download, since a download makes the old one stale:

```sh
logicly target mode --target echo --set program
logicly download --target echo
logicly target mode --target echo --set run
logicly harness start record   # only where the harness declares a start state
logicly check --report report.json
```

A target loaded from Studio, by a person or by another checkout, has no load this checkout recorded, so the check fails the same way until the job downloads.

## One run at a time per target

A target runs one run at a time. A check whose target another run holds is refused, exits `2` and records nothing:

```text
logicly: 192.0.2.10 is held by run 20261102-043703-4ds6 against echo in plant, started at 2026-11-02T04:37:03.576Z
```

Key the job's concurrency group on the target, so a second job waits for the first:

```yaml
jobs:
  check:
    runs-on: [self-hosted, logicly-echo]
    concurrency:
      group: logicly-target-echo
      queue: max
    steps:
      - uses: actions/checkout@v5
        with:
          fetch-depth: 0
      - run: logicly workspace add . --name ci-plant
      - run: logicly target mode --target echo --set program
      - run: logicly download --target echo
      - run: logicly target mode --target echo --set run
      # Only where the harness declares a start state.
      - run: logicly harness start record
      - run: logicly check --base origin/${{ github.base_ref }} --report report.json
```

The concurrency group holds the target from the download to the check, so no other job loads it in between.

`queue: max` lets every pull request's job wait its turn; without it, GitHub keeps one waiting job per group and cancels it when a newer one queues. A group holds within one repository; a job from another repository on the same target is refused while this one runs.

Keep `report.json` with the build.

## Split the check across two jobs

A hosted runner can run every layer but `test`, so the runner beside the daemon need run only the specs. Each job checks its own checkout of the commit, and their reports merge because both are of one tree.

On the hosted runner:

```sh
logicly check --base origin/main --skip test --report hosted.json
```

On the runner beside the daemon, after [loading the commit](#load-the-commit-first):

```sh
logicly check --only test --report test.json
```

Pass both files to one job, as workflow artifacts, and merge them there:

```sh
logicly report merge hosted.json test.json > report.json
```

- Each job exits for the layers it ran: the first fails on a finding, the second on a failed case or a target not loaded with this tree.
- Validation runs in both, since it cannot be skipped.
- The order of the files does not lose a result: a section that did not run never replaces one that ran.
- Both jobs must check the same commit. A report of another tree is refused, and `report merge` exits `1` naming both hashes.

## Set up the runner

On the daemon's computer, the one Echo's engine agent dials:

1. Install the same Logicly release as the Windows computer, and keep the daemon running: `logicly start --host 0.0.0.0`. See [Connect a Windows engine](Windows-engine).
2. Check that the agent is connected and the target answers: `logicly agent list`, then `logicly target probe echo` in a workspace that registers it.
3. Install a [GitHub Actions self-hosted runner](https://docs.github.com/en/actions/hosting-your-own-runners) as the same user, with a label such as `logicly-echo`. One runner runs one job at a time.
4. Commit the target in `.logicly/targets.json`, with `via` naming the agent as the daemon enrolled it, and name it in `logicly.yaml`. `logicly echo create echo ... --shared` makes the Echo controller and registers its target there; without `--shared` it is registered in `.logicly/state/targets.json`, on this machine alone, which the job's checkout does not have. `logicly target add` registers a controller that already exists:

   ```yaml
   version: 1
   check:
     target: echo
   ```

5. Give the target the Echo controller the specs run on. Each job loads its own commit onto it, as [Load the commit first](#load-the-commit-first) says. See [Echo controllers](Echo-controllers).

The job holds its checkout under a name of its own (`workspace add . --name ci-plant`), since the daemon refuses a second workspace under a name it already holds, and a person's checkout of the same repository has the same directory name. Holding it again is harmless.

[Check a change](Check-a-change) · [Run tests](Run-tests) · [Windows engine](Windows-engine)
