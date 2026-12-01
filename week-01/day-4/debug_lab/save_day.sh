set -euo pipefail
cd "$(dirname "$0")/../../.." || exit 1
git add -A -- .gitignore week-01/day-4/debug_lab/
if git diff --cached --quiet; then
    echo "Nothing to commit"
    exit 0
fi
git commit -m "Save day 4 work"

if git push; then
    echo "saved"
else
    echo "Push failed" >&2
    exit 1
fi
