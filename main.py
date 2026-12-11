#!/usr/bin/env python3
"""The Houseplant's Long Memory — one passive-aggressive note, <=200 chars.

Draft angles considered:
1. Funeral droop: "No rush — I only spent the week rehearsing my funeral
   droop; the soil's been crisp since Tuesday, but do enjoy your coffee
   first." Courtesy + concrete soil, but two jokes compete.
2. Shed leaves as a signal: "Please don't apologise; I simply dropped
   three leaves so you'd have something to notice when you finally
   glanced at the windowsill." Backhanded, but "apologise" opens a
   complaint rather than pure courtesy.
3. Furniture: "Thank you for the reminder that I am, in fact, furniture
   — the leaves I shed this week were just me tidying up." Dry, yet the
   neglect itself stays abstract.
4. Cactus envy: "It's fine, honestly — the cactus sends his regards;
   he's the only one here who signed up for this." Funny, but the guilt
   lands on the cactus, not the owner.
5. Counting cracks: a plant with nothing to do but audit its own dry
   soil — an exact, only-a-plant memory, and the tally makes the
   neglect measurable. Paired with a last green leaf kept for waving,
   the courtesy ("no rush at all") does the cutting.
Chosen: angle 5, tightened so one line carries courtesy, concrete
plant life (cracked soil, drooping, last leaf) and no explanation.
"""

import os

# v2: "I've had all week" turns the tally into a duration of neglect —
# the courtesy now measures exactly how long the owner took.
TEXT = (
    "No rush at all — I've had all week to count the forty-one cracks "
    "in my soil and save my last green leaf to wave with, since the "
    "drooping was apparently too subtle."
)

assert 1 <= len(TEXT) <= 200, len(TEXT)
assert "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
