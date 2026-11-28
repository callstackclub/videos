#!/bin/sh
# Run the tests in this folder: ./run_tests.sh (works from any directory). Nothing to install.
cd "$(dirname "$0")" || exit 1
for py in python3 python py; do
  if "$py" -c 'import sys; sys.exit(sys.version_info < (3, 8))' >/dev/null 2>&1; then
    exec "$py" ../run_tests.py .
  fi
done
echo "Python 3.8+ was not found. Get it from https://www.python.org/downloads/" >&2
exit 1
