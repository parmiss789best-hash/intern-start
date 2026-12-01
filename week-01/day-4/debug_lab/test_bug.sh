
#!/usr/bin/env bash

set -u

FAIL=0
set -u
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
check() {
    if "$@"; then
        echo "PASS: $*"
    else
        echo "FAIL: $*"
        FAIL=$((FAIL + 1))
    fi
}

check git check-ignore -q .env
check git check-ignore -q .venv
check bash -c '! git ls-files --error-unmatch .env >/dev/null 2>&1'
check bash -c '! git ls-files --error-unmatch .venv >/dev/null 2>&1'

echo "Total FAIL: $FAIL"
exit "$FAIL"
