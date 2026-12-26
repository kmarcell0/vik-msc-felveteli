#!/usr/bin/env bash
cd "$(dirname "$0")/.."; . scripts/env.sh
for v in feladatok megoldasok; do tectonic -Z search-path=tex -Z search-path=tex/figs -Z search-path=template --outdir template template/sablon-$v.tex 2>&1 | grep -vE '^(note: downloading|note: "version)' | tail -25; done
