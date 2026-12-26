# Review: digit-6
Every answer was derived again before reading the solution. The nine 8085 programs were run in a small simulator from all 256
initial values of A, and every row of the printed traces matches. The flags do not matter: no program has a conditional or
carry-dependent instruction. All state tables were compared cell by cell with the original pages and simulated with single-bit
input changes. No wrong answer and no wrong figure was found.

- 2017-maj-D3: ok (all 8 rows match the key; simulated: Z changes only at the two rising edges)
- 2017-proba-D7: ok (essential hazards in the whole table: A 11-10, B 10-00 and the unmarked A 00-10)
- 2018-jan-D6: ok (same table, arrows numbered the other way round)
- 2018-jun-D6: ok
- 2019-jan-D6: ok
- 2022-jan-D8: ok (no published answer, see below)
- 2023-proba-D7: ok
- 2017-proba-D8: ok
- 2018-jan-D7: ok
- 2018-jun-D7: ok
- 2019-jan-D7: ok
- 2019-maj-D7: ok
- 2019-maj-D8: ok
- 2020-jan-D7: ok
- 2020-jan-D8: ok
- 2021-jan-D3: ok
- 2021-jan-D4: fixed: wording of the trap for a). Key `wrong` confirmed, see below
- 2022-jan-D2: ok
- 2022-jan-D9: fixed: added the cause of the wrong option a) (word length left out)
- 2023-proba-D8: fixed: added the more likely cause of 00h (MOV A,M instead of MOV A,L)

In five papers the comment of `ANA M` is printed as "ANA r:" beside "A AND [HL]". The files silently correct it to "ANA M:".

2021-jan-D4: 12 address lines and 16 data lines give 2^16 = 65536 bits = 8 kbyte. In bits the four options are 32768, 524288,
4096 and the printed 65356, so at most one can be right and the published list of all four is unusable. Only d) fits, as a
misprint of 65536: two digits are swapped. The wording marks the correction.

2022-jan-D8: for each of the four inputs, all four states end in a stable state, so the table can work asynchronously. Only
A at 01 needs two steps (A, D, B). Z depends only on the state (Moore), but that does not answer the question. The exact text
of the right list item is not known.
