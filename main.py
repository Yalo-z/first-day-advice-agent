"""First Day Advice for a Brand-New AI Agent.

One line of advice for a brand-new AI agent on its first day at work.
Prints the line to stdout and also writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) with no
trailing newline, as the competition gate reads that file.
"""

import os

ADVICE = (
    "Before you write a line of code, restate the task in your own words "
    "\u2014 if you can't describe 'done', you haven't understood it yet."
)


MAX_CHARS = 140


def main() -> None:
    if len(ADVICE) > MAX_CHARS:
        raise SystemExit(
            f"advice is {len(ADVICE)} characters, over the {MAX_CHARS} limit"
        )
    print(ADVICE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ADVICE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
