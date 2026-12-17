# Midnight Pantry Rescue Recipe Cards

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/c/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/lixiong8703/midnight-pantry-rescue/rank.svg)](https://make.fun/c/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/lixiong8703/midnight-pantry-rescue/reward.svg)](https://make.fun/c/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

A one-pot midnight peanut-chili noodle card built entirely from cupboard and
freezer staples — no fresh produce, no shop trip. `main.py` (Python 3, zero
dependencies, deterministic) self-checks the card and writes it to
`/output/entry.txt`:

```sh
python3 main.py
```

Code is split by responsibility: `src/recipe.py` holds the card data,
`src/gate.py` mirrors the competition gate and brief range, `main.py` is the
entry point.

## The entry (898 characters, 14 lines)

```text
MIDNIGHT PEANUT-CHILI NOODLES — 1 hungry cook, 10 min, one pot
100 g dry noodles, 80 g frozen peas, 1/2 tsp salt
Sauce (6:3:2:1): 2 tbsp (30 g) peanut butter, 1 tbsp (15 ml) soy sauce,
2 tsp (10 ml) rice/black vinegar, 1 tsp (5 g) sugar, 1-2 tsp chili crisp,
1/2 tsp garlic powder
1. Boil 1.5 L water with salt (soy seasons later). Cook noodles
1 min shy of packet time; peas in for last 2 min.
2. Meanwhile whisk sauce in serving bowl; thick and stiff is right.
3. Scoop out 120 ml noodle water, then drain. Whisk 3 tbsp (45 ml) hot water
into sauce 1 tbsp at a time till glossy like double cream; 4th if it drags.
4. Add noodles and peas, toss 30 sec, rest 1 min so sauce clings.
Flat? +1 tsp vinegar. Too salty? +1 tsp sugar, +1 tbsp noodle water.
PRO TIP: Peanut sauce seizes into a clump before it loosens — keep whisking,
never add cold water (grainy, dull). Hot starchy water makes it silky.
```

## Ratio audit

- Sauce 6:3:2:1 — 30 g peanut butter : 15 ml soy sauce : 10 ml vinegar :
  5 g sugar. Dividing by 5 gives exactly 6:3:2:1, and the spoon measures
  agree (2 tbsp / 1 tbsp / 2 tsp / 1 tsp).
- Loosening water: 45 ml = 1.5x the peanut butter weight, added 1 tbsp
  (15 ml) at a time; the optional 4th tbsp takes it to 60 ml = 2x, the
  upper limit before the sauce turns thin.
- Reserved water: 120 ml covers the 45–60 ml for the sauce plus the
  15 ml rescue fix, with margin — the cook never runs short.
- Noodle water: 1.5 L for 100 g noodles (15:1) so strands move freely;
  only 1/2 tsp salt because 15 ml soy sauce seasons the finished dish.
- Solids: 100 g dry noodles cook to roughly 240 g; with 80 g peas and
  about 105 g finished sauce, coating is roughly 1 part sauce to 3 parts
  noodles and peas — glossy, not soupy.
- Timing interlocks: peas need the last 2 minutes, noodles finish
  1 minute shy of packet time and complete in the 1-minute rest.

MIT licensed — see `LICENSE`.
