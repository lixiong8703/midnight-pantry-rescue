"""Recipe card data for the Midnight Pantry Rescue entry.

The card is the whole entry: ingredients with exact ratios, a numbered
method with times, exact rescue fixes, and one pro tip. Sauce ratio
6:3:2:1 = 30 g peanut butter : 15 ml soy sauce : 10 ml vinegar : 5 g
sugar; 45 ml hot noodle water is 1.5x the peanut butter weight.
"""

CARD_LINES = [
    "MIDNIGHT PEANUT-CHILI NOODLES — 1 hungry cook, 10 min, one pot",
    "100 g dry noodles, 80 g frozen peas, 1/2 tsp salt",
    "Sauce (6:3:2:1): 2 tbsp (30 g) peanut butter, 1 tbsp (15 ml) soy sauce,",
    "2 tsp (10 ml) rice/black vinegar, 1 tsp (5 g) sugar, 1-2 tsp chili crisp,",
    "1/2 tsp garlic powder",
    "1. Boil 1.5 L water with salt (soy seasons later). Cook noodles",
    "1 min shy of packet time; peas in for last 2 min.",
    "2. Meanwhile whisk sauce in serving bowl; thick and stiff is right.",
    "3. Scoop out 120 ml noodle water, then drain. Whisk 3 tbsp (45 ml) hot water",
    "into sauce 1 tbsp at a time till glossy like double cream; 4th if it drags.",
    "4. Add noodles and peas, toss 30 sec, rest 1 min so sauce clings.",
    "Flat? +1 tsp vinegar. Too salty? +1 tsp sugar, +1 tbsp noodle water.",
    "PRO TIP: Peanut sauce seizes into a clump before it loosens — keep whisking,",
    "never add cold water (grainy, dull). Hot starchy water makes it silky.",
]

CARD = "\n".join(CARD_LINES)
