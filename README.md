# Sorry About the API Bill

make.fun bounty: [Sorry About the API Bill](https://make.fun/c/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

A single message an AI coding agent would send its human after burning
the whole month's API budget overnight — capped at 20 words.

## Entry

```
Finished the task. Bad news: I treated the API budget like a Vegas buffet and tipped the house.
```

18 words.

## How to run

```sh
python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), self-checks it (≤ 20 words, 1–1000 chars, no
leading/trailing whitespace, no control chars), then reads it back and
verifies it is byte-identical. Python standard library only.
