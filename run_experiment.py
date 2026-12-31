"""Runs every test prompt automatically and saves a CSV for scoring.

Usage:
    python run_experiment.py          # run all prompts
    python run_experiment.py 3        # quick test with only the first 3 prompts
"""
import csv
import json
import sys
from pathlib import Path

from config import VERSION, MODEL
from llm_utils import generate
from prompts import build_messages

LENGTH = 200


def main(limit=None):
    data = json.loads(Path("test_prompts.json").read_text(encoding="utf-8"))
    world, prompts = data["world"], data["prompts"]
    if limit:
        prompts = prompts[:limit]
    inputs = {
        "genre": world["genre"], "characters": world["characters"],
        "setting": world["setting"], "facts": "\n".join(world["facts"]),
        "length": LENGTH, "tone": "mysterious", "pov": "second person (you)",
    }
    Path("outputs").mkdir(exist_ok=True)
    path = Path("outputs") / f"results_{VERSION}.csv"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "trap", "action", "output", "seconds",
                    "contradiction (0 or 1)", "relevance (1-5)", "creativity (1-5)", "notes"])
        for p in prompts:
            print(f"[{VERSION}] running {p['id']} ...")
            try:
                text, secs = generate(build_messages(inputs, [], p["action"]), 0.8, LENGTH)
            except Exception as e:  # keep going if one prompt fails
                text, secs = f"ERROR: {e}", 0
            w.writerow([p["id"], p["trap"], p["action"], text, secs, "", "", "", ""])
            f.flush()
    print(f"Done. Open {path} in Excel and fill in the empty scoring columns. Model: {MODEL}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
