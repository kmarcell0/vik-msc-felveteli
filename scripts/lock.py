"""usage: python3 scripts/lock.py NAME command...   Runs the command while holding build/.NAME.lock (no flock here).
From Python: with lock.held(NAME): ..."""
import contextlib, fcntl, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

@contextlib.contextmanager
def held(name):
    os.makedirs(f"{root}/build", exist_ok=True)
    with open(f"{root}/build/.{name}.lock", "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield

if __name__ == "__main__":
    with held(sys.argv[1]):
        sys.exit(subprocess.call(sys.argv[2:]))
