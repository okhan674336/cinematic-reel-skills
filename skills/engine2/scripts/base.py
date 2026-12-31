"""Shared by every script: UTF-8 text on every system, and temp files kept inside the project.
Windows reads text as cp1252 by default, which breaks Hindi. A shared /tmp let one reel pick up another reel's voice."""
import os, sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

PY = sys.executable


def tmp(name):
    os.makedirs('tmp', exist_ok=True)
    return os.path.join('tmp', name)


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
