"""Disk and file reports for the admin page."""
import subprocess


def disk_usage_kb(path):
    out = subprocess.run(
        f"du -sk {path}", shell=True, capture_output=True, text=True, check=True
    )
    return int(out.stdout.split()[0])


def line_count(path):
    out = subprocess.run(
        f"wc -l {path}", shell=True, capture_output=True, text=True, check=True
    )
    return int(out.stdout.split()[0])
