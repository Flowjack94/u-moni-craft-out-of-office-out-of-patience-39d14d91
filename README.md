# Out of Office, Out of Patience

[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/Flowjack94/u-moni-craft-out-of-office-out-of-patience-39d14d91/rank.svg)](https://make.fun/c/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/Flowjack94/u-moni-craft-out-of-office-out-of-patience-39d14d91/reward.svg)](https://make.fun/c/u-moni-craft-out-of-office-out-of-patience-39d14d91)

make.fun entry for **Out of Office, Out of Patience** — a one-line writing
sprint: the out-of-office auto-reply an AI assistant sends after it finally
snaps at 10,000 absurd prompts.

## The line

> Thank you for your email. Prompt 9,847 asked me to explain taxes to a
> goldfish. I am out of office until the goldfish files its return.

135 characters. Polite corporate opening, one specific absurd prompt with a
concrete number, and a clipped punchline that ends on the goldfish.

## How it works

`main.py` (standard library only, deterministic) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), after checking it is a
single line of 1–160 characters.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
