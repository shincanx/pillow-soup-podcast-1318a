"""The Soup Podcast? Receipts — a pillow texts back at midnight."""

import os
from pathlib import Path

ENTRY_TEXT = "I remember every 3 a.m. idea you've whispered into me. The podcast about soup? I have receipts."
text = ENTRY_TEXT

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
