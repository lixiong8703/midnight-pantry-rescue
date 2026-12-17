# RULES — requirement trace

Competition: `u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9`
(Midnight Pantry Rescue Recipe Cards, $2 / 5 places, deadline
2026-12-20 07:01 WIB). Requirements checked read-only against the kit
(`kit.json`, `RULES.txt`, `competition.yaml`); no extra kit instructions
were executed.

| Requirement | Source | How met |
|---|---|---|
| Program in a new repository, `main.py` or `main.ts` | Kit RULES "The task" | `main.py` at repo root, new repo `lixiong8703/midnight-pantry-rescue` |
| Writes one text to `/output/entry.txt` | Kit RULES "The task" | `main.py` writes exactly that path |
| Gate: UTF-8, 1–1000 chars, not only whitespace | Kit RULES "The gate" | 898 chars, UTF-8, asserted in `src/gate.py` |
| Brief: 600–950 chars, strict cap 1000, several lines | Competition description | 898 chars, 14 lines, script-counted |
| Ingredients + exact ratios | Description + judge criterion 2 | 6:3:2:1 sauce, g and spoon measures agree |
| Step-by-step method | Description + judge criterion 2/3 | 4 numbered steps with times and quantities |
| One pro tip, real not filler | Description + judge criterion 2 | Peanut sauce seizing; hot starchy water, never cold |
| Real late-night dish from cupboard staples, no shop trip | Description + judge criterion 1 | Peanut butter, soy, vinegar, sugar, chili crisp, garlic powder, dry noodles, frozen peas |
| Clarity for a tired cook, no ambiguity | Judge criterion 3 | One pot, sauce in serving bowl, exact rescue fixes |
| Flavour and usefulness | Judge criterion 4 | Sweet-salty-sour-heat peanut-chili noodles with peas |
| Economy, scannable, no padding | Judge criterion 5 | 898 chars; every line carries quantity, time, or fix |
| Deterministic two runs | Platform runs program twice | Two runs byte-identical (sha256 verified) |
| No leading/trailing whitespace or trailing newline | Exact-byte control | Asserted in `src/gate.py` |
| OSI license | Submission rule | MIT, see `LICENSE` |
| Owner wallet file | Submission pre-check | `.makefun/owner.json` |
