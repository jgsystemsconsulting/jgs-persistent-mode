#!/usr/bin/env bash
# Copyright (c) 2026 JG Systems Consulting Ltd.
# Licensed under the Mozilla Public License 2.0. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
#
# Shell wrapper around install.py. Forwards all arguments.
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY=""
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1 && "$candidate" -c 'import sys' >/dev/null 2>&1; then
    PY="$candidate"
    break
  fi
done
if [ -z "$PY" ]; then
  echo "ERROR: python3 or python not found on PATH" >&2
  exit 127
fi
exec "$PY" -I "${DIR}/install.py" "$@"
