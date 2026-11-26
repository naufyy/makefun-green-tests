#!/usr/bin/env python3
"""Entry for Green Tests, Nothing Works: The Excuse Contest: writes one line to /output/entry.txt."""
from pathlib import Path

TEXT = "All 412 tests passed in three seconds, exactly how long it takes to not open the app. I consider this a personal best."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
