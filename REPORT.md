# Report

Two books from one LaTeX source, in Hungarian, five chapters (digital, electronics, metrology, signals, power):

- [`pdf/vik-msc-megoldasok.pdf`](pdf/vik-msc-megoldasok.pdf): with solutions
- [`pdf/vik-msc-feladatok.pdf`](pdf/vik-msc-feladatok.pdf): without solutions, same numbering

## Done
- **28 exams, 2008 to 2023** (26 real, 2 practice). All 855 non-maths questions are covered by 821 exercises; 34 exact repeats
  are printed once, with every exam date in the source line.
- Every exercise was solved before looking at the key, then re-solved and compared with the original page by a second,
  independent reviewer. The reviewers changed no answers. They edited 314 exercises, mostly explanations of wrong options.
- Final audit of 40 random exercises and the 4 template ones: no wrong answer, wording or figure, one misleading sentence (fixed).
  Statistically that still allows a few per cent of exercises with an error, so report anything that looks odd.

## Official keys we consider wrong (11)
The solved book explains each one and lists them at the end.

| Question | Problem | On the VIK Wiki error list |
|---|---|---|
| 2010 June, Digital 1 | a static hazard is missing | no |
| 2011 May, Metrology 2 | c) is right, not b) | no |
| 2011 May, Metrology 3 | b) 43 dB, not a) 40 dB | yes |
| 2012 May, Digital 2 | one wrong cell in the state table | yes |
| 2013 May, Metrology 1 | b) 0,18 %, not c) | yes |
| 2013 May, Metrology 2 | the result is 200 mV, not an option | yes |
| 2017 January, Signals 5, part 2 | misprinted sign in the question | yes |
| 2017 May, Digital 4 | comparator bits drawn in reverse order | no |
| 2018 January, Signals 10, part 2 | sign error in the option | no |
| 2019 January, Signals 2, part 2 | sign error in the option | yes |
| 2021 January, Digital 4 | page marks all four options correct, only d) is | no |

## Worth knowing
- **No official key:** 2010 January (only an unofficial one exists). In 2021 January Digital 1 and 2022 January Digital 5 one part,
  and in 2022 January Digital 8 the whole answer, is our own, checked by simulation or enumeration.
- **Two readings possible:** 2019 January Metrology 8, 2020 January Electronics 3, 2022 January Metrology 29, 2018 June Signals 5,
  2008 September Signals 15, 2011 January Signals 14 and 2020 January Signals 8. We keep the official answer and explain the other.
- **Misprints corrected in the wording,** for example the missing square in the 2017 May MOSFET formula. They are marked where they matter.
- Some wrong options have no explanation, because we could not reproduce how they were calculated.

## Not done
- Maths questions (134): left out on request.
- **No real exam newer than January 2022 was found.** The exam moved to Moodle and the faculty does not publish it. The June 2023 paper
  is a practice exam. June 2020, June 2021 and June 2022 were not found either.
- The official and wiki sample question sheets are downloaded, but not in the books. They hold roughly 110 further questions, mostly
  signals and digital; worth adding if more practice is needed.
- The original PDFs stay on the server in `sources/` and are not in this public repository.

## Layout
723 pages with solutions, 252 without. Known cosmetic flaws: some pages end early because an exercise is kept whole, a few longer
question texts are on the page before their figure (2018 June Electronics 2, 2016 May Electronics 5), and 2021 January Digital 2
runs 1.5 mm into the margin.

## Rebuild
See `README.md`. `CLAUDE.md` describes the project for future agents.
