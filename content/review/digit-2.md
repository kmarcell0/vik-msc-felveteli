# Review: digit-2
Maps, prime implicants, hazard-free minimal forms and the 2010 hazards were derived again by enumeration. Every map cell,
overline and wire was compared with the original page image. 22 answers match the official key, 2010-jan has only an unofficial
one, and the official key of 2010-jun-D1 is wrong.

- 2018-jun-D1: ok (input lines stop at the flat side: NAND)
- 2019-jan-D1: ok (all input lines run through to the arc: NOR, which gives option b; read as NAND, no option fits)
- 2020-jan-D1: ok
- 2021-jan-D6: ok
- 2022-jan-D4: fixed: the text suggested the options were known. Now it says that only 1001 is visible, that the exam system marked it correct (green tick, 1.00/1.00), and that seven combinations satisfy F = 0. Trap completed
- 2023-proba-D1: ok
- 2012-jan-D1: fixed: "two possibilities" was not true, the two-cell loops (19 gate inputs) are now mentioned too
- 2013-maj-D1: ok
- 2014-maj-D1: fixed: the list of loops for the single 0 is now complete, and all are judged the same way
- 2016-jan-D2: ok
- 2016-maj-D2: ok
- 2017-proba-D6: ok
- 2019-maj-D6: ok
- 2020-jan-D6: ok
- 2021-jan-D9: ok
- 2022-jan-D3: ok
- 2010-jan-D1: ok (unofficial key misses the static hazard 0010-0011 of F, see below)
- 2010-jun-D1: ok, key `wrong` confirmed (see below)
- 2011-jan-D3: ok
- 2012-maj-D3: ok
- 2013-jan-D3: ok
- 2014-jan-D2: fixed: figure had a "C" label at the clock inputs that is not in the original
- 2015-maj-D3: fixed: labels y1 and y2 touched the wires
- 2017-jan-D3: ok

## 2010-jan-D1 and 2010-jun-D1: second derivation
Gates read from the enlarged page: the two upper ones are NOR (lines run through to the arc), the three lower ones NAND, the last one AND.
Every order in which the separate paths of one input can switch was tried (A has 2 paths, D has 3), which covers any delays.
Static hazards of F: 0011-1011, 0111-1111, 0010-0011. Dynamic: 0110-0111. Nothing else.
At 0010-0011 f1 = /D and f2 = D, so F = /D D. With equal gate delays f1 falls after three gates and f2 rises after two, so the
pulse appears even without unusual delays. Neither key marks this transition in F. The other marks in both keys are right.
