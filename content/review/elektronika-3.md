# Review: elektronika-3

Every answer was derived again before the solution was read; all official keys agree, and so does the unofficial 2010-jan key.
Every circuit was compared with the original page (connections, values, labels, polarity, input order, arrows). No figure needed a change.

- 2022-jan-E12: ok
- 2022-jan-E13: ok (all six options reproduced)
- 2023-proba-E14: fixed: explained a) and b)
- 2023-proba-E15: fixed: explained b), c), d)
- 2008-szept-E1: ok (the paper prints no letters; a) to e) follow the printed order)
- 2009-jan-E4: ok
- 2011-jan-E2: ok
- 2011-maj-E2: ok
- 2008-szept-E3: fixed: explained 0,5 mV (b)
- 2009-jan-E1: ok
- 2009-jan-E2: fixed: explained 0,5 in (i) and 2 in (ii)
- 2009-jan-E3: fixed: now says what is derived and what the key only states; the minimum is claimed for the usual ladder only
- 2009-jun-E1: fixed: explained -1 in (i) and 0,333 mV in (ii)
- 2009-jun-E3: ok
- 2010-jan-E1: ok
- 2010-jan-E2: fixed: false claim that zero common-mode gain needs four equal resistors; equal ratios are enough
- 2010-jan-E3: ok
- 2010-jan-E4: ok
- 2010-jan-E5: ok
- 2010-jun-E1: ok

2009-jan-E3, own count: the terminated ladder has n+1 elements of 2R and n-1 of R. Built from R (2R = two in series): 2(n+1)+(n-1) = 3n+1.
Built from 2R (R = two in parallel): (n+1)+2(n-1) = 3n-1, the minimum. The key prints both results without any reason, so the link
between 3n+1 and the series version is our explanation. The need for the termination was checked numerically (last two bits 3:2 without it).
No cause was found for 0,75 (2008-szept-E1), 3 mV (2008-szept-E3, 2009-jan-E1), 0,5 (2009-jan-E2 (ii)) and -2 (2010-jun-E1).
