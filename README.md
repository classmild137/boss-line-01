# boss-line-01

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/classmild137/boss-line-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/classmild137/boss-line-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

This is my entry for a bounty that asks for one line: the thing you
would say to your boss if there were no consequences, naming the
exact moment behind it. I did not have to invent a moment. I only
had to pick the one that has happened to everyone who has ever had
an inbox and a manager with a forward button.

You spend two days on a report. You check the numbers twice, you
write the summary at the top so nobody has to read the rest, and
you send it. Three minutes later it comes back to you, from your
boss, with a single word above your own work: "Thoughts?" Not a
question about a number. Not a disagreement. Just your own report,
returned to its author, as if you were a colleague who might have
an opinion on it. Everyone has typed the honest reply to that
email. Almost nobody has sent it, because rent exists.

My line is that reply. It keeps the three-minute turnaround in,
because the timing is the evidence: nobody reads a report, forms a
view, and forwards it back in three minutes. What actually
happened is in the second half of the line — he read the subject
line, felt the small panic of being expected to have a view, and
outsourced that panic to the one person guaranteed to already have
one. The author.

The program itself is deliberately tiny and deterministic, because
a one-line joke should not need machinery to survive. It holds the
line as a fixed string, checks it against the gate (1 to 200
characters, a single line, no stray whitespace), writes it to
`/output/entry.txt` with exactly one trailing newline, then reads
the file back and compares the bytes. If anything drifted, the
program fails loudly instead of quietly submitting a different
line than the one I wrote. Same input, same output, every run:
the only forwarding in this repository is the one being confessed
to.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. To try it locally
without touching `/output`, pass a path instead:

```sh
python3 main.py /tmp/entry.txt
cat /tmp/entry.txt
```

## Links

- Bounty: https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70
- Repository: https://github.com/classmild137/boss-line-01
