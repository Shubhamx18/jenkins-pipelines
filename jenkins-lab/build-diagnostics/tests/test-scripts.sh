#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
for script in "$root/scripts/"*.sh "$root/tests/"*.sh; do
  bash -n "$script"
done

echo 'All Jenkins diagnostics shell scripts pass Bash syntax checks.'
