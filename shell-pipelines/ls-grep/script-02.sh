#!/bin/bash

set -euo pipefail

# TODO: Write a command to output the names of the files in the sample-files directory whose name starts with an upper case letter.
# Your output should contain 10 files.

# The ^ tells grep to look for a capital letter right at the start.
LC_ALL=C ls -1 sample-files | grep '^[[:upper:]]'
