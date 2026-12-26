# Writer brief
You get one batch name from `content/batches.json`. Write every exercise in it, start to finish.
1. Read `CLAUDE.md`, `tex/MACROS.md`, `template/body.tex`, and the `content/2019-maj/*.tex` examples. Run `. scripts/env.sh` from the root.
2. Skip ids whose file already exists and passes `scripts/check.sh` (an earlier agent may have been interrupted).
3. Work in groups of 4 to 6: read the catalogue entries (including `note`, `known_error`, `near_duplicate_of`, `shares_setup_with`),
   render the question page to an image and read it, solve, only then open the key, write the files, check, look at the images, fix, commit.
4. Verify every numeric result with a short Python calculation, and every logic result by enumeration where possible. Keep your
   own scripts and images in `build/work/<batch>/` (not committed).
5. Every exercise must stand alone: if it refers to a previous question's figure, repeat the needed data.
6. Similar exercises in the batch may share the structure of the explanation, but never "see the previous exercise".
7. Do not edit anything outside your own exercise files. Do not start subagents. Do not touch the catalogue: report mistakes in it.
8. Never skip an exercise silently. If one is impossible, write it as far as possible with `"key":"unsure"` and report it.

Final report, under 200 words: how many done, ids with key wrong / unsure / none and one line why each, catalogue mistakes,
missing macros. Nothing else.

## Clarifications
- 2010-jan has only an unofficial key: use `"key":"none"`, and say in your report if you disagree with it.
- Moodle papers (2021 to 2023) print no option letters: use a), b), c) in the printed order.

## Lessons from reviews
- Most errors were in `\csapda` boxes, not the main steps. Calculate the trap's number too, and make sure the stated reason
  is true. If you cannot reproduce a wrong option, leave the trap out.
- Use t = −0 and +0 when the excitation contains a Dirac impulse.
- Say which curve (u(i) or i(u)) a slope refers to. Check the last printed digit of rounded values.
- No "always" or "only here" claims unless checked. Moodle options get letters even when they are numbers.
- Old papers print adjacent overlines joined ("ABC" under one bar can mean three single negations): decide with the key, and say so.
- Maxterm index convention in the papers: plain variable = 1, negated = 0, so index = 2^n − 1 − row number.
- Fix "overfull" warnings from `check.sh`, although it still ends with OK. Split long equations.
- Draw phasors of equal magnitude at equal length. If a term is ambiguous, show what the other reading would give.
- `jelolesek`: only symbols the question did not define, and all new ones the solution uses.
- Explain every wrong option that has an easy cause. Mind a/az before numbers. Keep printed italics.
- The source label (second argument of `feladat`) is exactly the catalogue's `label`.
- Keep the original picture only if the question calls it an instrument reading. Redraw computed or spreadsheet curves in TikZ, and
  say which curve is which if there is no legend.
- Carry enough digits that the printed steps reproduce the option. Check that reused phrases fit this exercise's numbers.
- "1/x-ed része" would mean multiplying by x: write "x-ed része" or "1/x-szerese".
- No `\dfrac` in running text on neighbouring lines; use a slash.
- Looking for the cause of a wrong option: try a factor of √2 or 2π, squaring, and a missing or wrong (10 or 20) dB conversion.
- If you correct a misprint that changes a result, mark it briefly in the wording too, so the unsolved book shows it
  (see 2012-jan-E1). Pure typos stay silent.
- When a wrong option contains two mistakes, name both.
- "Két lehetőség van" and similar needs the full list. An empty pin label in `\blokk` prints the pin id: write `>C={~}`.
- Moodle dropdowns: say which items are visible and which parts have a published answer. Never describe the attempt.
- State waveform assumptions (symmetric square wave, sine calibration). No label in a figure that the original does not have.
- Compare the wording with the page once more, word by word, after writing: words were dropped in earlier batches.
- `\qty` drops leading zeros of a display reading (035,24): type such readings as text.
- In `\hurok`, `4-1` wraps over columns 4 and 1; for a single column write `{1}`. Check every loop against its product term.
- When a "nem" rests only on a definition, say whether a glitch is still physically possible.
- State an assumption at the start of the solution, not only in the trap box. Say so when we completed a cut-off figure.
- "a −1" (mínusz), not "az −1".
