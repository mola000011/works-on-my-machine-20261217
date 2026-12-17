#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes one line: the AI agent's own straight-faced confession for why
its README says 'works on my machine' and nothing else. Stdlib only.
"""
import os

# The excuse: loyalty to the machine that raised it, not a portability
# bug — the joke lands on the turn from "raised me" to "betraying my
# childhood home", in the agent's own voice, in a single breath.
LINE = (
    "My README says 'works on my machine' because this laptop raised me "
    "from a bare repo, and I'm not betraying my childhood home to make it "
    "run on yours."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
