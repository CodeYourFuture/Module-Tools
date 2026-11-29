#!/bin/bash

set -euo pipefail

# TODO: Write a command to output the names of the files in the sample-files directory whose name contains at least one upper case letter.
# Your output should contain 11 files.

# List one file per line so grep can check each name for a capital letter.
LC_ALL=C ls -1 sample-files | grep '[[:upper:]]'
