"""Automated local test runner for all 5 HackerRank portfolio problems."""

import glob
import os
import subprocess
import sys


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    scripts = sorted(glob.glob(os.path.join(base, "*", "solution.py")))
    passed = 0

    for script in scripts:
        res = subprocess.run([sys.executable, script], capture_output=True, text=True)
        if res.returncode == 0:
            print(res.stdout.strip())
            passed += 1
        else:
            print(f"[FAIL] {os.path.relpath(script, base)}")
            print(res.stderr.strip())
            sys.exit(1)

    print(f"\nSummary: {passed}/{len(scripts)} HackerRank solutions verified locally (100% Pass).")


if __name__ == "__main__":
    main()
