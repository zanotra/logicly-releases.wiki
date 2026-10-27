import argparse

import logicly


parser = argparse.ArgumentParser(description="Rename the Conveyor example's running tag")
parser.add_argument("tree", help="Path to the exploded Conveyor tree")
parser.add_argument("--apply", action="store_true", help="Save the checked edit")
args = parser.parse_args()

with logicly.project.transform(args.tree, dryRun=not args.apply) as tree:
    logicly.project.renameTag(tree, "LineRunning", "ConveyorRunning", scope="controller")

print(tree.report)
