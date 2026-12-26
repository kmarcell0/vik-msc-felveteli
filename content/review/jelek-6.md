# Review: jelek-6
- 2015-jan-J2: ok
- 2015-jan-J7: ok
- 2015-maj-J5: fixed: trap box now also says why option d is wrong
- 2017-jan-J10: fixed: trap box now also explains the 5° option (it is |H|, not an angle)
- 2018-jan-J2: fixed: trap box now also explains 0,66 = 4/6
- 2018-jan-J10: ok, key `wrong` confirmed (see below)
- 2018-jun-J3: fixed: trap box now also explains the 2 (value of the wrong form c at s = 0)
- 2019-jan-J1: fixed: trap box now also explains the 1/3 (reciprocal of the initial value)
- 2019-maj-J3: ok
- 2019-maj-J12: ok
- 2020-jan-J2: fixed: unclear reference in the trap box ("these are also in the left half plane" followed the zero at 0)
- 2020-jan-J3: ok
- 2021-jan-J31: fixed: trap box now also explains the 12,60 ms
- 2021-jan-J40: ok, definition checked (see below)
- 2023-proba-J43: ok
- 2008-szept-J9: ok
- 2008-szept-J10: ok
- 2008-szept-J12: ok
- 2008-szept-J15: ok, two true options confirmed (see below)
- 2009-jan-J9: fixed: removed a definition repeated right after the symbol list
- 2009-jan-J10: ok
- 2009-jan-J13: ok
- 2009-jan-J14: ok
- 2009-jun-J10: ok
- 2010-jan-J10: ok (the unofficial key agrees)
- 2010-jun-J12: ok
- 2010-jun-J14: fixed: "every LTI system can be built" now says causal

## 2018-jan-J10, part 2
The signs were read again at 200 dpi in the question paper and the key: option c prints -5,625 + 3,375e^(-4t) - 5,25e^(-2t) in both.
1. Partial fractions: residues -45/8, 27/8 and +21/4 at s = 0, -4, -2.
2. Without partial fractions: the differential equation of H(s), solved numerically for a unit step, gives 3; -1,727; -4,853; -5,612 at
   t = 0; 0,3; 1; 3. The form with +5,25 gives the same values, option c gives -7,5; -7,490; -6,274; -5,638.
No printed option is exact. Option c is the intended one (one wrong sign). The wiki error list does not mention it.

## 2008-szept-J15
Zeros 0,593 and -0,843, both poles at 0: the system is FIR and also minimum phase. The key marks only c, with the reason that only
values of the excitation appear in the equation. META stays `ok` because c is true and is the official answer; the solution says that a is true too.

## 2021-jan-J40
A = -6 puts the zero at the origin. The official answer (-6,00) accepts it, so the definition is "no zero in the right half plane". The 2008-szept
key (question 8) uses the same wording: a minimum-phase system cannot have a positive zero. The solution names the stricter definition, which gives -1,5.
