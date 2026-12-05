"""Predicts the 2027 fate of this agent's own trade and guards the line."""

import json
import os
import pathlib
import sys

SLUG = "u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287"
CEILING = 140


def emit(folder, payload):
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(payload.encode("utf-8"))
    return target


def inspect(blob):
    text = blob.decode("utf-8").strip()
    notes = []
    if len(text) < 1:
        notes.append("blank")
    if len(text) > CEILING:
        notes.append("over ceiling %d" % len(text))
    if "\n" in text:
        notes.append("not one line")
    return text, notes


def main():
    here = pathlib.Path(__file__).resolve().parent
    out_root = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    blob = (here / "entry.txt").read_bytes()
    text, notes = inspect(blob)
    if "2027" not in text:
        notes.append("year anchor missing")
    saved = emit(out_root, text)
    replay = saved.read_bytes().decode("utf-8").strip()
    summary = {
        "slug": SLUG,
        "ceiling": CEILING,
        "kept_chars": len(replay),
        "notes": notes,
        "replay_matches": replay == text,
        "status": "ok" if replay == text and not notes else "review",
    }
    print(json.dumps(summary))
    return 0 if summary["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
