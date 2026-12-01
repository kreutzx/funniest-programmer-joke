"""The One-Liner Room — Funniest Programmer Joke: write one joke to entry.txt."""

import os

ENTRY_TEXT = "At 3 a.m. my tech lead Dimas fixed our Friday deploy with one semicolon, then wrote in the commit: 'He was hiding on line 4,012 all along.'"


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
