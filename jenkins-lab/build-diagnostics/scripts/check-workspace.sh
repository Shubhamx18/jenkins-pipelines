#!/usr/bin/env bash
set -euo pipefail

if ! command -v git >/dev/null 2>&1; then
  echo 'ERROR: Git is not installed on this agent.' >&2
  exit 127
fi

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo 'ERROR: Current directory is not a Git working tree.' >&2
  exit 2
fi

if ! git rev-parse --verify HEAD >/dev/null 2>&1; then
  echo 'ERROR: No checked-out commit found.' >&2
  exit 2
fi

if ! [[ -f jenkins-lab/build-diagnostics/Jenkinsfile ]]; then
  echo 'ERROR: This pipeline example is missing from the checkout.' >&2
  exit 2
fi

printf 'Workspace verified at revision: %s\n' "$(git rev-parse --short HEAD)"
echo 'No files or cluster resources were modified.'
