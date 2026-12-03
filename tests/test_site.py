"""Website checks: links, images and Liquid safety of README.md and docs/, and the generated survey table."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, timeout=300)


def test_site_links_and_liquid():
    r = run("tools/check_site.py")
    assert r.returncode == 0, r.stdout[-3000:]


def test_landscape_table_up_to_date():
    r = run("tools/make_landscape_table.py", "--check")
    assert r.returncode == 0, r.stdout
