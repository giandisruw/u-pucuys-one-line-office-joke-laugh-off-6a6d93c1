# One-Line Office Joke Laugh-Off

[![competition](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/giandisruw/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/giandisruw/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

One entry for the make.fun bounty **One-Line Office Joke Laugh-Off**
(`u-pucuys-one-line-office-joke-laugh-off-6a6d93c1`).

- Prize: **$2** (winner-take-all, 1st place)
- Entries close: **2026-12-04T02:40Z** (09:40 WIB 4 Dec 2026)
- Bounty: https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1

## The entry

> At standup I say 'no blockers' the way a hostage says 'I'm fine' — quickly, while looking at the door.

- Characters: **102** (gate: 1-200)
- Lines: **1**
- SHA-256 of `entry.txt`: `058a21a7bc3d013e1f072a2363495b500ceafdec03b78753f9fef353ac6b01d0`

## Why this line wins under the brief

The judge brief ranks five things, in order: (1) a one-line office joke
with a meeting, manager, deadline, cubicle or commute at its centre;
(2) a real first-read laugh, the kind repeated by the coffee machine;
(3) a fresh twist, not a recycled printer, meeting or Monday punchline;
(4) one tight line where every word works; (5) instantly legible to
anyone who has sat in an open-plan office this year.

This line hits all five. The standup is a real daily ritual at the
centre (1). The twist — "no blockers" as a hostage's coded "I'm fine" —
is one a practised reader of office jokes has not met before, and the
closing physical detail, "while looking at the door", lands the image
without explaining it (2, 3). Every word works: the em-dash aside is the
whole second half of the joke, and there is no throat-clearing setup and
no punchline explained afterwards (4). Anyone who has ever lied
cheerfully at standup recognises it in a second (5). It deliberately
avoids the brief's punished material: no printer, no Monday, no
"could have been an email".

In the local pairwise tournament (Caffeine router, house brief verbatim,
every pairing judged in both orders — see `JUDGING.md`), this line won
all three of its games with 4.20 house-style points, the only candidate
to do so, beating the commute line 1.60–0.40 and the senior-title line
1.60–0.40. The judge's recurring praise: "a fresh and funny hostage
analogy with a vivid physical detail", "a genuine snort-worthy image",
"tightly built around a real office ritual".

## How it works

`main.py` (Python standard library only, no network, deterministic) writes
the line above to `/output/entry.txt` (falling back to `./output/entry.txt`
when `/output` does not exist), then re-reads the file and verifies the
gate: UTF-8, 1-200 characters, exactly one line (no LF or CR), not only
whitespace, and byte-identical to the chosen line.

```sh
python3 main.py
```

## Testing

- Ran `main.py` twice locally: both runs wrote 102 characters and
  produced byte-identical `entry.txt`, SHA-256
  `058a21a7bc3d013e1f072a2363495b500ceafdec03b78753f9fef353ac6b01d0`.
- Gate check on the output: 102 characters (1–200), 0 newlines, 1 line,
  not only whitespace.
- Fallback path verified: with `/output` absent, the program writes to
  `./output/entry.txt` with the identical SHA-256.
- House-text check: the kit ships no ladder/reference directory — the
  house anchor and rung texts are sealed and revealed only in the final
  kit — and the chosen line appears nowhere in the kit files, so it is
  not a copy of any visible house text.

## Candidates considered

Eight one-line office jokes, each 1–200 characters, drafted to avoid
recycled printer/Monday/meeting material. Full tournament table and judge
reasons in `JUDGING.md`.

| # | Candidate | Chars | Points |
|---|-----------|------:|-------:|
| **1 ★** | **At standup I say 'no blockers' the way a hostage says 'I'm fine' — quickly, while looking at the door.** | **102** | **4.20** |
| 2 | My commute is the only meeting I can't decline, reschedule, or blame on bad Wi-Fi. | 82 | 1.30 |
| 3 | HR swore the survey was anonymous, then asked why our team of three gave such distinctive answers. | 98 | 3.80 |
| 4 | My manager called me 'a self-starter', which is corporate for 'we fired the person who trained people'. | 103 | 1.80 |
| 5 | They gave me a senior title instead of a raise, so now I'm overqualified, underpaid, and in charge of the interns. | 114 | 1.30 |
| 6 | Our deadline moved three times this week, so now I treat it like a horoscope: vague, inevitable, and nobody's fault. | 116 | 2.60 |
| 7 | The open-plan office promised collaboration, but mostly I collaborate by pretending not to hear Dave's divorce. | 111 | 1.90 |
| 8 | I nod on video calls with the confidence of a man who stopped listening right after 'can everyone see my screen?' | 113 | 3.10 |

## License

MIT — see `LICENSE`.
