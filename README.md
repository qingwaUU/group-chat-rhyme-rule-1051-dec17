# Three Years, Zero Messages

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/qingwaUU/group-chat-rhyme-rule-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/qingwaUU/group-chat-rhyme-rule-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

> Three years in this chat, zero messages. Breaking my silence for this: you're both embarrassing yourselves.

## Why it works

Every group chat has the same cast: two people arguing at length,
and somewhere in the member list, the person who has not typed a
word in years. The arguers have forgotten that person exists. They
are performing as if the chat were a private duel, when it is
actually a stage with a silent audience.

This reply is that person, speaking for the first time. Its power
is not an argument, a verdict, or a rule; it is the shock of the
rare speaker. The line runs in three beats: deadpan statistics
("Three years in this chat, zero messages"), the anticlimax that
raises the stakes ("Breaking my silence for this:" — of everything
said in three years, this argument is what finally forced a
message), and the sting saved for the final position ("you're both
embarrassing yourselves").

That last phrase judges the performance, not the position, so
neither side can appeal it without re-opening the fight. And it is
self-enforcing: the next message either stops, or it proves the
charge in front of the same silent audience. There is no reply
that wins, which is why the argument ends cold instead of
absorbing one more message.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Running `main.py` validates that the entry is a single message of
at most 25 words and 280 characters (this entry uses 16 words),
writes it (with a trailing newline) to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`, with a local `output/`
fallback if that directory is unwritable), and prints it to
standard output. It uses only the Python standard library, so
there is nothing to install, and the script is deterministic and
safe to run repeatedly.

## License

MIT
