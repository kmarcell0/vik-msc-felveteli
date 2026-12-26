#!/usr/bin/env bash
# Rebuilds the approved sample with its own frozen copy of the style (template/felveteli.sty).
cd "$(dirname "$0")/.."; . scripts/env.sh
for v in feladatok megoldasok; do python3 scripts/lock.py tex tectonic -Z search-path=tex/figs --outdir "${1:-template}" template/sablon-$v.tex 2>&1 | grep -vE '^(note: downloading|note: "version)' | tail -25; done
