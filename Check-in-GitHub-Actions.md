# Check in GitHub Actions

Check every pull request on GitHub: the logicly action runs [`logicly check`](Check-a-change) against the pull request's base, posts the result to the job, keeps the report and fails the job on a finding.

## Add the workflow

1. In the repository that holds your workspace, add `.github/workflows/logicly.yml`:

   ```yaml
   name: logicly
   on: pull_request
   permissions:
     contents: read
   jobs:
     check:
       runs-on: ubuntu-24.04
       steps:
         - uses: actions/checkout@v7
           with:
             fetch-depth: 0
             persist-credentials: false
         - uses: zanotra/logicly-action@vX.Y.Z
   ```

2. Replace `vX.Y.Z` with the release this guide covers, such as the one `logicly --version` names. The action installs that release.
3. Commit the file and open a pull request. The **logicly** check appears on it.

`fetch-depth: 0` gives the checkout the base commit, which `changes` compares against. Without it the action stops and says so.

If the workspace is not at the top of the repository, name its folder:

```yaml
- uses: zanotra/logicly-action@vX.Y.Z
  with:
    working-directory: plant
```

## Check a push

On a `push` event (unlike a pull request), a check returns **warn** at best (or **fail** on any rule/warning failing your profile) because `changes` is skipped and every finding counts at full severity:

- On a push to `main`, `main` is the base branch itself so there is no diff to compare against.
- On a push to another branch, GitHub's checkout fetches only that branch unless you specify `base`:

```yaml
- uses: zanotra/logicly-action@vX.Y.Z
  with:
    base: origin/main
```

## Read the result

The job's summary page shows check's own output under a heading:

| Heading                  | Exit | The job |
| ------------------------ | ---- | ------- |
| `passed`                 | `0`  | passes  |
| `failed`                 | `1`  | fails   |
| `no check could be made` | `2`  | fails   |

`passed` includes a report that only warns, and layers not run: read each section's `checked` and `not checked` lists, as in [Check a change](Check-a-change#run-a-check).

The report is kept with the run as the artifact `logicly-report`, a failed check's too. Download it from the run's page. The action sends it nowhere else.

## Specs and targets

A runner has no daemon, so `test` does not run there. Where `logicly.yaml` names `check.target`, skip it, or the check stops with exit `2`:

```yaml
- uses: zanotra/logicly-action@vX.Y.Z
  with:
    args: --skip test
```

Run the specs where a target is reachable, as [Check a change](Check-a-change#check-in-ci) describes.

## Runners

The action runs on Linux and macOS runners, GitHub-hosted or self-hosted. It installs logicly under the runner's temporary folder and nothing in the runner's home.

Every input and output is in the [GitHub Action reference](GitHub-Action-reference).
