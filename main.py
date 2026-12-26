"""One line to the alarm clock, 160 gate, a deadpan bargain. Stdlib only; writes entry.txt."""
import os
from pathlib import Path

ENTRY = "Five more minutes and I'll be asleep by nine tonight, I swear on tomorrow-me — a man who has never once honoured a promise I made him."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY), ENTRY)

if __name__ == "__main__":
    main()
