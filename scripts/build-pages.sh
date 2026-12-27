#!/bin/sh
# Build the complete static site in .web/. Needs the packages in requirements.txt.
set -eu

repo_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$repo_dir"

# run-families.sh owns the discovery caches and insists on a terminal, so give it
# one. The dump makes it print a short list and exit.
python3 -c 'import os, pty, sys; sys.exit(os.waitstatus_to_exitcode(pty.spawn(sys.argv[1:])))' \
  ./run-families.sh --mode authored --dump </dev/null

python3 web/build_site.py
