# Summarize Both Sides, In Rhyme

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/qingwaUU/group-chat-rhyme-rule-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/qingwaUU/group-chat-rhyme-rule-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

> New rule: whoever types next has to summarize both sides fairly, in rhyme, before disagreeing.

## Why it works

This reply does not declare a winner, which is why it can actually end the fight: nobody has to defend themselves against a verdict. Instead it is a procedural trap — it raises the price of speaking next. Whoever types next must first summarize both sides fairly, which rules out strawmanning because everyone just watched the argument, and must do it in rhyme, which adds effort and a little public embarrassment on top. Faced with that cost, each person waits for someone else to pay it, the argument loses momentum, and silence does the rest. And if someone does pay and produces a fair rhyming summary, the chat laughs, cools down, and moves on — either way, the argument is over.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the entry against the length limits (at most 280 characters and 25 words) before writing anything, then writes it to `/output/entry.txt` and prints it to stdout. Pure Python standard library, no dependencies and no network access.

## License

MIT
