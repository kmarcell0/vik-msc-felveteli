# Review: digit-4
Every answer was derived again before reading the solution (simulation or hand derivation) and agrees with the official answer
where there is one. Every figure, table cell, waveform and blank table was compared with the original page image. No wrong
answer and no wrong figure was found.

- 2019-jan-D2: fixed: the trap said one output toggles in a), b) and c), but in b) both do
- 2019-maj-D2: ok
- 2020-jan-D2: ok
- 2021-jan-D1: fixed: the note now says that only part 1 has a published answer and part 2 has none; no marks of the attempt are described
- 2022-jan-D5: fixed: same as above, here part 1 has no published answer
- 2023-proba-D2: fixed: "csak a 01 és a 10 között ugrál" was not true for the first edge from 00 or 11
- 2023-proba-D3: ok
- 2023-proba-D10: ok
- 2009-jun-D2: ok
- 2010-jan-D2: ok (unofficial key, same table)
- 2010-jun-D2: ok
- 2011-maj-D2: ok
- 2012-jan-D2: ok (2016-jan-D3 is a true duplicate; it only prints fewer empty rows)
- 2014-jan-D3: ok
- 2016-maj-D3: ok
- 2021-jan-D8: ok
- 2023-proba-D6: ok
- 2008-szept-D3: fixed: "a 10 és 15 közötti értékek" could be read as 11 to 14
- 2009-jan-D3: ok
- 2009-jun-D3: ok
- 2010-jun-D4: ok (starts correctly from all 16 states)
- 2012-maj-D4: ok (starts correctly from all 16 states)
- 2015-maj-D4: ok
- 2016-jan-D5: ok

Answers without a published key, simulated independently:
- 2021-jan-D1 part 2, data-lock-out: 500 random input sequences with X changing 8 times per half period. Z changes only at
  falling edges, and its new value depends only on X just before the preceding rising edge. X at any other time has no effect.
  The exact text of the list item is not known, only the behaviour is certain.
- 2022-jan-D5 part 1, down counter: from all four states Q1Q0 counts up, and the labelled outputs Z1Z0 (both are inverted
  outputs) count 3, 2, 1, 0, 3. Both flip-flops share the clock, so it is synchronous. With X = 0 every state is kept.
