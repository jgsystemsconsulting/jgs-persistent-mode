# Copyright (c) 2026 JG Systems Consulting Ltd.
# Licensed under the Mozilla Public License 2.0. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
#
# PowerShell wrapper around install.py. Forwards all arguments.

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

function Test-PythonCandidate($cmd, $prefixArgs) {
  $ErrorActionPreference = "Continue"
  $found = Get-Command $cmd -ErrorAction SilentlyContinue
  if (-not $found) { return $false }
  try {
    & $cmd @prefixArgs -c "import sys" *> $null
    return ($LASTEXITCODE -eq 0)
  } catch {
    return $false
  }
}

if (Test-PythonCandidate "python" @()) {
  python -I "$scriptDir\install.py" @args
  exit $LASTEXITCODE
} elseif (Test-PythonCandidate "py" @("-3")) {
  py -3 -I "$scriptDir\install.py" @args
  exit $LASTEXITCODE
} else {
  [Console]::Error.WriteLine("ERROR: python or py -3 not found on PATH")
  exit 127
}
