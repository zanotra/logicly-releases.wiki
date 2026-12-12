# report

Merge check reports.

## Example

```sh
logicly report merge validate.json rules.json test.json > report.json
```

## What to know

Each file is one report of a check: its sections for one tree. Two checkouts of one commit hold one tree, so their reports merge. Files are merged earliest first, so a later file's section for a layer replaces an earlier one's and keeps the earlier one's baseline and configuration in its history. A section that did not run never replaces one that ran. The merged report goes to stdout as JSON, with or without `--json`.

A file of another tree is refused with exit `1`, naming both hashes, and nothing is printed. A file that is not a report, or is of a `schema_version` this release does not read, is refused with exit `2` naming the file. This release reads `schema_version` 4, whose suppressions each hold in one project, so a report an earlier release wrote is refused: check again with this release. Reports follow [report.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/report.schema.json). See [Results and history](Results-and-history).

## report

```text
logicly report [OPTIONS] <COMMAND>
```

### Commands

| Name                     | Description                                                                                                                         |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| [`merge`](#report-merge) | Merge report files of one tree and print the merged report as JSON: 0 merged, 1 a file of another tree, 2 a file that does not read |

## report merge

```text
logicly report merge [OPTIONS] <FILES>...
```

Merge report files of one tree and print the merged report as JSON: 0 merged, 1 a file of another tree, 2 a file that does not read

### Arguments

| Name         | Description                                                                                                                                                                                               |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `<FILES>...` | The report files, earliest first: a later file's section for a layer replaces an earlier one's and keeps what that was computed from in its history, unless the earlier one ran and the later one did not |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
