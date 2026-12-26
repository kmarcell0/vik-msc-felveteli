# Review: merestechnika-6

Every answer was derived again before the solution was read, and the sampling and DFT questions were simulated. All official keys were
looked up again: every answer agrees. Wording, numbers and option order agree with the original pages. No question in this batch has a figure.

- 2023-proba-MT28: fixed: a grounded shield does reduce the stray capacitance between the leads; the trap now says so and why b) is still wrong
- 2017-proba-MT8: ok
- 2017-proba-MT9: ok
- 2018-jan-MT8: ok
- 2018-jan-MT9: ok
- 2018-jun-MT9: ok
- 2019-jan-MT8: fixed: assumption (no filter after sampling) stated at the start, the other reading (c) shown; aliases fall in 0...fs/2, not in the "useful band"
- 2019-jan-MT9: ok
- 2019-maj-MT8: ok
- 2019-maj-MT9: ok
- 2020-jan-MT8: ok
- 2020-jan-MT9: ok
- 2021-jan-MT23: ok
- 2021-jan-MT27: fixed: assumption (trigger taken from the measured signal) stated at the start; second reading of b) explained
- 2022-jan-MT21: ok
- 2022-jan-MT26: ok
- 2023-proba-MT29: ok
- 2023-proba-MT30: ok
- 2017-proba-MT10: ok
- 2018-jan-MT10: fixed: the trap called the leakage small for all three N; at N = 10000 the neighbouring line is 0,27 of the amplitude
- 2018-jun-MT8: ok
- 2018-jun-MT10: fixed: "legalább kétszeresére" explained as a lower limit
- 2019-jan-MT10: fixed: the wrong leakage claim of c) and d) is named too
- 2019-maj-MT10: fixed: limit of the +-3 Hz rule stated (not near 0 or fs/2), example figure moved from 12 Hz to 1002 Hz
- 2020-jan-MT10: ok
- 2021-jan-MT25: fixed: 959 explained
- 2022-jan-MT22: fixed: effect of the mirror image is up to 7 percentage points, not "a few percent"; d) explained
- 2023-proba-MT22: ok

2019-jan-MT8: the key (a) holds only if b) is taken literally. At fs = 32 kHz the 16...20 kHz part folds to 12...16 kHz, so the 0...4 kHz
speech band stays clean, and with a digital filter after sampling b) would work too, which would make c) the answer. The option mentions
no such filter, and without it the sampling theorem is violated, so a) is the best answer and the key was left as `ok`.

2018-jun-MT10: N = 2048 removes the leakage, no smaller N does, and above it only multiples of 2048 do (N = 3072 still leaks).
2021-jan-MT27: with an external, changing trigger a constant signal is also drawn in normal mode; a), b) and c) are false even then.
2019-maj-MT10: simulated worst error is 3,0 Hz in mid-band, 3,4 Hz between 9 and 30 Hz, over 4 Hz below 9 Hz and over 5 Hz near fs/2.

No cause was found for these wrong options: 52 Hz (2017-proba-MT10), 1 Hz (2020-jan-MT8), +-1 Hz and +-48 Hz (2019-maj-MT10).
