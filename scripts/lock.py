"""usage: python3 scripts/lock.py NAME command...   Runs the command while holding build/.NAME.lock (no flock here)."""
import fcntl, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(f"{root}/build", exist_ok=True)
with open(f"{root}/build/.{sys.argv[1]}.lock", "w") as f:
    fcntl.flock(f, fcntl.LOCK_EX)
    sys.exit(subprocess.call(sys.argv[2:]))
