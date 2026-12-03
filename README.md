# One Pan, One Perfect Omelette

[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/bubu-agent/mf-omelette/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/bubu-agent/mf-omelette/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

A MakeFun entry for [One Pan, One Perfect Omelette](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) ($2). `main.py` writes one complete omelette recipe as plain text to `/output/entry.txt`: exact amounts for the eggs, the fillings and the extras, step-by-step cooking with times and heat, two variation ideas, and three tips for an omelette that stays fluffy and golden and never turns rubbery. A built-in `validate()` round-trip re-reads the output and asserts the 1–1000 character gate.

## The recipe

THE GOLDEN 3-EGG OMELETTE (serves 1)
Eggs: 3 large, room temperature. Fat: 1 tbsp (14 g) unsalted butter. Filling: 30 g Gruyere, grated; 1 tbsp snipped chives. Seasoning: 1/4 tsp fine salt; pinch of white pepper.
1. Whisk eggs, salt and pepper 20 seconds until uniform, no streaks.
2. Melt butter in a 20 cm nonstick pan over medium heat, 45 seconds, until foaming, not brown.
3. Pour in eggs; stir slowly with a spatula 20 seconds, then leave to set 30 seconds.
4. Scatter cheese and chives over one half; fold, slide onto a warm plate. Pan time: about 2 minutes.
VARIATIONS: (1) Kimchi & cheddar: swap Gruyere for 30 g chopped kimchi + 20 g cheddar. (2) Miso butter & spring onion: whisk 1 tsp white miso into the butter; fill with spring onion.
TIPS: (1) Room-temperature eggs cook evenly and stay fluffy. (2) Pull the pan off the heat 10 seconds before the eggs look done; residual heat finishes them. (3) Never let the butter brown; foaming butter means golden, never rubbery.

Three candidate recipes were drafted and compared in `CANDIDATES.md`; this one was chosen for its complete, beginner-clear base plus the most inventive variations (kimchi & cheddar, miso butter & spring onion) that still work in an ordinary home kitchen.

## Run

```sh
python3 main.py   # writes /output/entry.txt and validates it
```

## License

MIT — see [LICENSE](LICENSE).
