"""Rebuild all published aggregates and charts from the local MySQL warehouse."""
from pathlib import Path
import subprocess
import sys


def main():
    scripts = Path(__file__).resolve().parent
    for group in ('q01_q04', 'q05_q10'):
        for step in ('analyze.py', 'charts.py'):
            print(f'Running {group}/{step}', flush=True)
            subprocess.run([sys.executable, str(scripts / group / step)],
                           cwd=scripts.parent, check=True)
    subprocess.run([sys.executable, str(scripts / 'build_dashboard.py')], check=True)


if __name__ == '__main__':
    main()
