#!/bin/bash

set -euo pipefail

# The input for this script is the events.txt file.
# TODO: Write a command to show how many times anyone has entered and exited.
# It should be clear from your script's output that there have been 5 Entry events and 4 Exit events.

# Keep Entry or Exit from each row, then sort and count the repeats.
cut -d ' ' -f 1 events.txt | LC_ALL=C sort | uniq -c
