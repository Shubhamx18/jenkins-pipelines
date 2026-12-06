#!/usr/bin/env bash
set -euo pipefail

if ! command -v git >/dev/null 2>&1; then
  echo 'ERROR: Git is required to identify the checked-out revision.' >&2
  exit 127
fi

revision="$(git rev-parse --short HEAD 2>/dev/null)" || {
  echo 'ERROR: No Git revision available.' >&2
  exit 2
}

# Only these known-safe identifiers are printed. Never dump all environment variables.
printf 'Git revision: %s\n' "$revision"
printf 'Build number: %s\n' "${BUILD_NUMBER:-local}"
printf 'Job name: %s\n' "${JOB_NAME:-local-test}"
printf 'Stage: read-only diagnostics\n'
