"""Saves every AI output so we can measure it later (needed for the report)."""
import json
from datetime import datetime
from pathlib import Path

OUT = Path("outputs")


def log_event(version, record):
    OUT.mkdir(exist_ok=True)
    record = {"time": datetime.now().isoformat(timespec="seconds"), "version": version, **record}
    with open(OUT / f"log_{version}.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def save_story(version, passages):
    folder = OUT / "stories"
    folder.mkdir(parents=True, exist_ok=True)
    name = datetime.now().strftime(f"story_{version}_%Y%m%d_%H%M%S.txt")
    path = folder / name
    path.write_text("\n\n".join(passages), encoding="utf-8")
    return path
