"""A deliberately tiny tool, used to prove the install path end to end.

It reads in.txt from the working directory and writes out.txt with the text
upper-cased. Nothing else, so a failure can only be the machinery around it.
"""
from pathlib import Path


def main():
    source = Path("in.txt")
    if not source.exists():
        raise SystemExit("no in.txt in the working directory")
    text = source.read_text("utf-8").strip()
    Path("out.txt").write_text(text.upper() + "\n", "utf-8")
    print("wrote out.txt with %d characters" % len(text))


if __name__ == "__main__":
    main()
