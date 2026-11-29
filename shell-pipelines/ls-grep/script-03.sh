#!/bin/bash

set -euo pipefail

# TODO: Write a command to output the names of the files in the sample-files directory whose name starts with an upper case letter and doesn't contain any other upper case letters.
# Your output should contain 7 files.

# Match a capital at the start and rule out any more capitals in the rest of the name.
LC_ALL=C ls -1 sample-files | grep '^[[:upper:]][^[:upper:]]*$'
