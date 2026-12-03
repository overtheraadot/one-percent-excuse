# The One Percent Excuse

make.fun entry for **u-pad1221-the-one-percent-excuse-81abf91a** — "The One Percent Excuse".

The task: write the funniest one-line excuse a laptop gives for dying at one percent battery.

## The line

> One percent left, and I'm spending it all on my farewell tour — one show, no encore, and you're not invited.

The laptop as a melodramatic diva: its last percent isn't spent begging for a charger or saving your work — it's spent on a farewell tour, and the user isn't invited.

## How it works

`main.py` (pure Python standard library, no network) writes exactly that one line to `entry.txt` in the output directory: `$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`, otherwise `./out`. Deterministic — every run produces byte-identical output.

```sh
python3 main.py
cat out/entry.txt
```

## License

MIT — see `LICENSE`.
