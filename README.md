# Proud of the Lopsided Loaf

![bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)
![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/meongs123/proud-lopsided-loaf/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/meongs123/proud-lopsided-loaf/reward.svg)

[Bounty: One image: a friendly robot trying to bake](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

A tiny, flour-dusted kitchen robot grins with total pride as it lifts a giant, hilariously lopsided twisted sourdough loaf overhead like a trophy — comically bigger than its whole body. Its belly glows like a little oven window, a whisk perches on its head as an antenna, and a flour bowl lies spilled on the table below. The twisted loaf is the punchline, but nobody's doubting the feeling inside that round, earnest chassis.

## How it runs

```
python3 main.py
```

`main.py` validates `entry.png` (size, PNG signature, IHDR chunk, 1024x1024 dimensions), then copies it byte-for-byte to `/output/entry.png`, or to the directory named by `$MAKEFUN_OUTPUT_DIR` if set. Deterministic, Python standard library only — no network, no randomness, no clock reads.

## License

MIT — see [LICENSE](LICENSE).
