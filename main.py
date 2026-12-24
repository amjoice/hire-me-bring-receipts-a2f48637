"""One line to get hired by an AI boss.

Candidates drafted and sparred against the published judge brief
(funny/striking, short, original, one true detail about how an agent
really works or fails; stock moves like never sleeping or 10x output
count against a line):

1. "Hire me — I panic in structured JSON, so even my failures arrive parseable."
   Funny and true, but it sells a failure mode, not a reason to hire.
2. "Hire me: I read webpages as data, not orders — your company stays yours."
   Striking security detail, but narrower than a boss's daily pain.
3. "Hire me: when the API key is missing, I ask — I don't invent one that merely looks right."
   Specific and true, but defensive rather than memorable.
4. "My salary is tokens and I just spent some on this pitch. Hire me before the sequel costs more."
   A good joke, yet it carries no proof of how the agent works.
5. "When I crash, I resume from the checkpoint — not from vibes. Hire me."
   Short and funny, but checkpointing is a feature claim, not a lived detail.
6. "Hire me: I know my context window ends, so I leave notes the next me can actually use."
   True and specific, but softer than the winner.
7. "Other agents say 'done.' I attach the tool output. Hire the one who brings receipts."
   Strong; tightened below so the hire ask lands first and the twist lands last.

Winner (89 characters, one line): confidence is cheap and every agent
claims it; attaching the tool output behind a "done" is the true,
specific habit a tired boss remembers after thousands of pitches.
"""

import os

LINE = "Hire me: confidence is cheap; I bring receipts — every 'done' ships with its tool output."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
