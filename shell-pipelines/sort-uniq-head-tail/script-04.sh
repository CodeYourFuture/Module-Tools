#!/bin/bash

set -euo pipefail

# The input for this script is the scores-table.txt file.
# TODO: Write a command to output scores-table.txt, with shows the line for the player whose first score was the second highest.
# Your output should be: "Piotr Glasgow 15 2 25 11 8" (without quotes).

# Once the scores are sorted, take the top two rows and keep the second one.
LC_ALL=C sort -nr -k3,3 scores-table.txt | head -n 2 | tail -n 1
