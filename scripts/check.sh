#!/usr/bin/env bash
# usage: scripts/check.sh content/<exam>/<id>.tex ...   Compiles only these exercises, unsolved and solved.
# Page images: build/check/<first id>/feladatok-N.png and megoldasok-N.png. Exit code 1 if there is an error.
# scripts/check.sh --macros renders every example of tex/MACROS.md to build/check/macros/.
here=$PWD; cd "$(dirname "$0")/.."; . scripts/env.sh; args=()
for a in "$@"; do [ -e "$here/$a" ] && a="$here/$a"; args+=("$a"); done
exec python3 scripts/check.py "${args[@]}"
