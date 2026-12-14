"""Rebuild Q1–Q10 from an existing warehouse, or redraw from published CSVs."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--charts-only', action='store_true',
                        help='Skip MySQL and use the existing aggregate exports.')
    args = parser.parse_args()
    scripts = []
    if not args.charts_only:
        scripts.extend(['04_extraction/02_python/01_q01_q04.py',
                        '04_extraction/02_python/02_q05_q10.py'])
    scripts.extend(['05_visualization/01_scripts/01_q01_q04.py',
                    '05_visualization/01_scripts/02_q05_q10.py',
                    '05_visualization/01_scripts/03_build_dashboard.py'])
    for script in scripts:
        print(f'Running {script}', flush=True)
        subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
