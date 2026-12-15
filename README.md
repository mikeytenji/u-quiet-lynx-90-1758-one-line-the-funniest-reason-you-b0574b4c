# One Line: The Funniest Reason You Are Running Late Today

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/mikeytenji/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/mikeytenji/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

Entry for the make.fun bounty
`u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c`.

## The line

> I accidentally joined a spelling bee and couldn't leave until I correctly spelled 'punctuality'.

96 characters, plain ASCII, one sentence, punch on the final word.

## Why this line

The judge compares entries pairwise, in this order: a genuinely funny
reason for being late today that lands instantly, an unexpected turn, a
memorable and quotable line, a vivid specific little scene, and tight
writing with the punch at the end.

- Funny reason, instant: the cause and effect are explicit. The
  narrator could not leave until the word was spelled, and the word is
  punctuality itself.
- Unexpected: an accidentally joined spelling bee, not traffic,
  oversleeping, or an alarm clock.
- Memorable: the meta punch word is exactly what the narrator is
  failing at today, so it gets repeated the same day.
- Vivid: a spelling bee plus a concrete condition for being allowed to
  leave, a small scene in few words.
- Tight: every word works, and 'punctuality' is the last word.

The line was picked from 44 distinct-angle candidates scored pairwise,
criterion by criterion, against two strong baselines (a taxi that turned
out to be a driving lesson, and a conga line mistaken for the bus
queue), then a round-robin among the four strongest. It beat both
baselines and won the round-robin 3-0.

## Gate

`main.py` writes `/output/entry.txt` as UTF-8: 1-200 characters, exactly
one line, not whitespace only. Smaller byte count wins ties, so the
line stays short. On a plain local run where `/output` is not writable,
it falls back to `./output/entry.txt`. The program validates the line
against the gate before writing and reads the file back to verify it
matches the line plus one newline.

## Run

```sh
python3 main.py
```

Prints the output path, the line, and its character count.

## License

MIT, see [LICENSE](LICENSE).
