#!/usr/bin/env python3
# Cold Email Formula Any Sales Team Can Send
#
# Draft notes for this formula:
# - Six blanks are filled once and reused everywhere, so a rep never
#   re-decides the angle halfway through the email.
# - The trigger does the personalization: a launch, hire, funding
#   round or post proves this was written for one prospect, not a list.
# - Subjects stay phone-short and split four ways -- name+trigger,
#   company+pain, result without pain, and a plain quick idea -- so
#   the rep can match tone without inventing a new line each send.
# - One pain, one result, one proof number. Stacking benefits reads
#   like a brochure; a single peer result reads like evidence.
# - The call to action asks for one word, "send", and promises a
#   two-minute teardown with no call and no deck, removing the two
#   costs prospects fear most from replying to a stranger.
# - The day-3 follow-up stays in-thread, repeats the same one-word
#   ask, and offers an easy exit ("close the loop"), which earns
#   polite noes instead of silence and keeps the list clean.
# - The closing rule is the quality gate: delete any sentence that
#   could be sent to every prospect unchanged.
import os
import sys

ENTRY = """FILL 6 BLANKS ONCE, REUSE EVERYWHERE
[Name] [Company] [Trigger: launch/hire/funding/post] [Pain] [Result+number] [Product]

Subject — pick one:
1. [Name], saw [Trigger]
2. [Company]'s [Pain]?
3. [Result] without [Pain]?
4. quick idea for [Company]

Hi [Name] — saw [Company] [Trigger]. Teams at that stage usually hit [Pain] right when it starts costing real money.

We help [peer type] get [Result] with [Product]: [one-line how, no jargon]. [Peer] saw [proof number] in [timeframe].

Worth a look? Reply "send" and I'll share the 2-min teardown for [Company] — no call, no deck.

— [Your name], [Product]

Follow-up (day 3, same thread):
[Name], floating this up: want the [Company] teardown, or should I close the loop? Reply "send" and it's yours in 2 minutes.

Rule: one trigger, one pain, one number. Delete any sentence that could go to every prospect.
"""


def main() -> int:
    # Gate self-check: UTF-8 text, 1 to 1000 characters, not blank.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
