"""Run the small, read-only checks in their original working directories."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CHECKS = [
    ('ternary/pairs', 'audit.py'),
    ('ternary/divisibility', 'examples.py'),
    ('ternary/divisibility', 'audit.py'),
    ('ratios/rational', 'verify_certificate.py'),
]

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Please run with Python assertions enabled.')
    for folder, script in CHECKS:
        print(f'\nRunning {folder}/{script}', flush=True)
        subprocess.run([sys.executable, '-B', script], cwd=ROOT / folder, check=True)
    print('\nQuick checks passed.')
