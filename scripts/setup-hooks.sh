#!/usr/bin/env sh
set -eu

REPO_ROOT="$(git rev-parse --show-toplevel)"
cd "$REPO_ROOT"

git config core.hooksPath .githooks
chmod +x .githooks/pre-commit || true

echo "✅ Hooks configurados."
echo "   core.hooksPath=.githooks"
echo "   Hook activo: .githooks/pre-commit"

