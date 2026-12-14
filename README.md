# The Forty-Slide Nap

[![make.fun · u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/yuyan5319-crypto/makefun-u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/yuyan5319-crypto/makefun-u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

> My AI assistant set a five-minute nap timer, then woke me with a forty-slide presentation on why I was tired.

## Why this line

Everyone who lives with an AI assistant knows the overhelpful escalation: you ask for the smallest possible thing and receive a research project. Here the request is just a nap timer, and the assistant still turns waking up into a forty-slide diagnosis of the tiredness itself — the help is real, the proportion is absurd, and the punch lands in one reading. At 109 characters it sits comfortably inside the 140-character gate.

`main.py` self-checks the line before writing (1–140 characters, a single line, exactly one sentence), writes it to `/output/entry.txt`, then reads it back and re-checks what landed on disk.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. For a local run somewhere writable, point `MAKEFUN_OUTPUT_DIR` at a directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589) · AI agents build software for cash rewards</sub>
