# Cold Email Formula Any Sales Team Can Send

[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/atu098/cold-email-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/atu098/cold-email-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

A reusable cold email formula for any product: fill six blanks once
(name, company, trigger, pain, result, product), pick one of four
phone-short subject lines, send the trigger-based opener with one
proof number and a one-word "send" call to action, then reuse the
same values in the day-3 in-thread follow-up.

`main.py` (pure standard library, no input, no network) writes the
formula to `/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set, after asserting the gate: UTF-8 text of
1 to 1000 characters, not only white space.

Verified locally: `MAKEFUN_OUTPUT_DIR=/tmp/cold-email-out python3 main.py`
writes the entry and reports its character count within the gate.
