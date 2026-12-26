# Review: elektronika-7
Every answer was derived again before reading the solution; all 19 agree with the official key, which was read from the key pages.
Numbers were recomputed in Python. The charge-balance PLL was simulated as a closed loop: 2017-proba-E10 and 2023-proba-E20 lock at
50 kHz with duty cycle 0.25 and 5 V control voltage; for 2021-jan-E18 the original circuit does not lock, changes a, b, c do, d does not.
The charge-balance circuit was compared with all five originals. The four files 2017-proba-E10, 2018-jun-E9, 2018-jun-E10 and
2023-proba-E20 use identical figure code, as the originals are the same circuit; 2021-jan-E18 differs as printed (active PI, IC labels, Up/Dn).

- 2023-proba-E16: ok (no cause found for options c, d)
- 2017-proba-E8: fixed: trap wording for b) and d) made unambiguous
- 2017-proba-E10: fixed: switch arm now touches the grounded contact, as printed (no cause found for option c)
- 2018-jan-E9: ok
- 2018-jan-E10: ok
- 2018-jun-E9: fixed: wrong definition of the four types (see below); switch arm as above
- 2018-jun-E10: fixed: switch arm as above
- 2019-jan-E9: fixed: "√2-szeres" now says of what
- 2019-jan-E10: ok
- 2019-maj-E6: ok
- 2019-maj-E7: fixed: exponent of (Vs)^-1 was set too high
- 2020-jan-E6: ok
- 2020-jan-E7: ok
- 2021-jan-E17: ok
- 2021-jan-E18: fixed: condition added for the integrator to swing back (current of R4 larger than that of R3); switch arm as above
- 2022-jan-E16: fixed: wrong definition of the four types (see below); role of IC3, IC4, IC5 explained; switch arm touches contact 1
- 2022-jan-E17: ok
- 2023-proba-E19: ok
- 2023-proba-E20: fixed: switch arm as above (no cause found for option d)

"Skalár" and "vektoros": the two sample papers do not use the words. The course notes do ("Elektronika 2, Fáziszárt hurok", 2008,
section PLL.3, found at https://hobbielektronika.hu/forum/getfile.php?id=391503): signal carriers are analogue (scalar: one nearly
sinusoidal voltage; vector: 2 or 3 voltages) or two-state (edge-controlled: one chosen edge; level-controlled: both edges, duty cycle
near 50 %). So all four options belong to one classification. The solutions had said that scalar/vector is a different grouping and that
the analogue multiplier is level-controlled; in the course it is the scalar type.

2022-jan-E16: the paper calls IC4 a comparator, but C3 feeds back from its output to its inverting input, so it is an integrator. The same
circuit is in the notes as "szimmetrikus integráló VFC" (section PLL.4.2). The wording is kept, the solution says so, the answer is not affected.
