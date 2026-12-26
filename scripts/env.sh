# Source from the project root. Expects the tectonic binary in tools/ and a venv in .venv/.
ROOT="$PWD"
export XDG_CACHE_HOME="$ROOT/tools/cache"
export PATH="$ROOT/tools:$ROOT/.venv/bin:$PATH"
# NixOS only: PyMuPDF needs libstdc++
if [ -d /nix/store ]; then export LD_LIBRARY_PATH="$(dirname "$(ls /nix/store/*-gcc-16*-lib/lib/libstdc++.so.6 | head -1)")"; fi
