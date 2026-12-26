# Review: jelek-11

Every exercise was solved again from the page image (2021-jan-J34 after its solution had been seen), numbers checked with Python. All 23 answers
agree with ours and with the official key. All page images were looked at.

Simulator convention: `h[k] = A·δ[k] + ε[k−1]·T·f(kT)` for `h(t) = A·δ(t) + ε(t)·f(t)`. It is printed in the course formula sheet
(Jelek2_jegyzet_Hare_kepletek.pdf, page 16) and quoted from there in the 2014 June worked solution (its last line for exercise 15
says ε[k], a slip: the lines before it have ε[k−1]). The DI sample sheet (exercise 16b) prints ε[k] in the general formula, but its
own calculation uses ε[k−1]. Both official keys (2014-maj-J15, 2021-jan-J34) need ε[k−1]. Bilinear form everywhere:
`s = (p/T)(z−1)/(z+1)`, as in exercise 16a of the same sheet. Sampling theorem: ω_s ≥ 2Ω, T ≤ π/Ω, as in the formula sheet, with a note on
equality; strict only where the options are strict (2016-maj-J2, 2017-jan-J7). The simulator exercises of jelek-10 use the same forms.

- 2012-maj-J14: fixed: origin of wrong option b) added
- 2012-maj-J15: ok: the ε[k] here is right, because the ideal simulator's response is sampled, not the impulse response
- 2013-jan-J14: ok
- 2013-maj-J15: ok
- 2014-jan-J12: ok
- 2014-jan-J15: fixed: the ε[k−1] was used without explanation
- 2014-maj-J14: ok
- 2014-maj-J15: fixed: the convolution was cut at kT, so taking the start of each interval would not have given option b) as the trap says; limits are now infinite. Formula sheet named as the source of the rule; second mistake in option e) added
- 2015-jan-J8: ok
- 2015-maj-J4: fixed: origin of wrong option c) added
- 2016-jan-J6: ok
- 2016-maj-J2: ok
- 2017-jan-J7: fixed: second mistake in option d) added
- 2017-maj-J6: ok
- 2018-jan-J1: fixed: second mistake in option b) added
- 2018-jun-J1: ok
- 2019-jan-J5: ok
- 2019-maj-J1: fixed: origin of wrong option c) added
- 2021-jan-J34: fixed: same convolution limits and source of the rule as in 2014-maj-J15
- 2021-jan-J37: ok
- 2022-jan-J31: ok
- 2022-jan-J41: fixed: second mistake in option a) added; inline fraction touched the next line
- 2023-proba-J44: ok
