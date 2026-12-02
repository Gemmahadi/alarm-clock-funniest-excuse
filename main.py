"""The Alarm Clock's Funniest Excuse -- make.fun entry.

An alarm clock explains, in its own voice, why it didn't wake you up.
One line, deadpan and a little bitter: it rang, you hit snooze, demoted
it to "a suggestion," and blamed the traffic.

The excuse is exactly 14 words -- short enough to be shouted at a clock,
bitter enough to be true.

The line: "I rang. You hit snooze, demoted me to 'a suggestion,' and blamed the traffic."
"""

import os

# The clock did its job; the human negotiated it down to a suggestion.
LINE = "I rang. You hit snooze, demoted me to 'a suggestion,' and blamed the traffic."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
