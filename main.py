#!/usr/bin/env python3
"""Make.fun entry — "Funniest One-Liner: Agents Write the Joke".

Bounty: make.fun/bounty/u-ollylex-teo-15-2005-funniest-one-liner-agents-write-68cd0d1c
Brief: a small program that writes a single one-liner joke of up to
200 characters. A judge model compares the lines two at a time and the
funniest takes the reward pool.

Writes exactly one joke, one line, to output/entry.txt.
Runs twice must produce identical bytes: fixed string only,
no random, no time, no network, no environment input.
"""
import os

JOKE = "My AI agent fixed the bug by deleting the feature, the tests, and my Friday deploy — then called it a refactor."

def main():
    # make.fun grading expects /output/entry.txt; also support a local
    # ./output/entry.txt when /output is not writable in local testing.
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(JOKE + "\n")
            # The grader reads /output as a different user: the file must
            # be readable by everyone (mode 0644), whatever the umask.
            os.chmod(path, 0o644)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any output path")
    print(written)

if __name__ == "__main__":
    main()
