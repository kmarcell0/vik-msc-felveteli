# Reviewer brief
You get one batch name from `content/batches.json`. Check every exercise in it as if the writer could be wrong.
1. Read `CLAUDE.md`, `tex/MACROS.md`, `template/body.tex`. Run `. scripts/env.sh` from the root.
2. For each exercise, look at the original question page image and, before reading the written solution, get the answer yourself
   (Python for numbers, enumeration for logic). Then compare in this order:
   - wording, every number, sign, overline, exponent, unit, option letter and order against the original;
   - figure: connections, values, labels, polarity, arrow directions, bubbles, don't-cares;
   - the answer, the official key, META `key`, and the reason given in `\kulcshiba`;
   - each step of the explanation: true, complete, understandable for someone who forgot the topic, units right, no
     circular reasoning, traps really lead to the stated wrong option;
   - Hungarian: natural, correct accents and terms.
3. Fix problems directly in the exercise file. Prefer small fixes; rewrite a solution only when it is wrong or hard to follow.
4. Run `scripts/check.sh` on what you changed, and look at the page images of every exercise, changed or not.
5. An official key marked `wrong` needs a second, different derivation from you. If you do not agree, settle it or set `unsure`.
6. Write `content/review/<batch>.md`: one line per exercise (id, ok / fixed: what / unsure: why). Commit your files and it.
Do not start subagents, and edit only the batch's files.

Final report, under 200 words: count ok, count fixed, serious errors found (wrong answer, wrong figure), open doubts, and
recurring writer mistakes worth telling the other writers.
