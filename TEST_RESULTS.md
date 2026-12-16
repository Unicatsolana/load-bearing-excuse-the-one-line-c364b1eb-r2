# Test results — e2

Entry:

> I shipped timestamps five hours off as a temporary timezone fix; every client now subtracts five hours, so correcting the clock would break them all.

149 characters, one line, UTF-8, no leading/trailing whitespace. Gate is
1-200 characters, not only whitespace: pass.

## Local run

```
$ python3 -P -s main.py /tmp/lb2-out
wrote /tmp/lb2-out/entry.txt (149 chars)
$ cat /tmp/lb2-out/entry.txt
I shipped timestamps five hours off as a temporary timezone fix; every client now subtracts five hours, so correcting the clock would break them all.
```

Checked programmatically: 149 chars, exactly one trailing newline,
`strip()` is a no-op, UTF-8 decodes. All 40 candidates in `CANDIDATES.md`
are also within the limit (longest 157 chars), so no candidate was
eliminated by length.

`main.py` asserts length and strip before writing, following the e1
pattern, and refuses a blank or non-directory output path.

## Audit

- Bounty `u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb`,
  paid 1, closes 2026-12-16T23:00Z, round 2 at 17:58Z.
- Real basis: e1 (webhook/security) round 1 rank 2492/2764, winrate
  0.385, against an internal prediction of 0.68. The internal tournament
  overpredicted by 0.295 and does not predict the judge.
- Lesson applied: a security-off mechanism reads as reckless rather than
  convincing. e2 uses a benign classic mechanism (timezone offset) where
  external clients adapted on top of the bug, so removal cannot be
  migrated away on our side. Head-to-head against e1 is in
  `CANDIDATES.md`: e2 wins criteria 2, 3 and 4 clearly, loses only
  tightness by 12 characters.
- Cutoff for paid 1: estimated winrate 0.95-0.99.
- e2 prediction, calibrated from the real 0.385 basis rather than the
  internal bracket: winrate 0.50-0.62, point 0.55. No claim above 0.70;
  there is no evidence for one.
- Gap to cutoff: 0.40-0.44 winrate. Still far from paid.
- Predicted rank: roughly 800-1400 in a field of 2764 and growing,
  outside paid 1 by a wide margin.
- Falsifier: the round 2 result. Below 0.45 means the judge rejects
  classic mechanisms generally, not just the security angle; above 0.65
  means external-client lock-in is the method to carry forward.
