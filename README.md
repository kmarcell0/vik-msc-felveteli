# VIK villamosmérnök MSc felvételi – felkészülés

Régi BME VIK villamosmérnöki záróvizsga- és MSc felvételi feladatok 2008-tól 2023-ig, témakörönként rendezve, két könyvben.
**Nem hivatalos gyűjtemény**, a karhoz és a feladatok szerzőihez nincs köze. A megoldások is saját készítésűek, hibázhatnak.

- [Feladatok](pdf/vik-msc-feladatok.pdf): only the questions, for practice
- [Feladatok megoldásokkal](pdf/vik-msc-megoldasok.pdf): the same questions with the same numbers, each followed by a worked solution

## What the books are

Every electrical engineering question of the BSc final / MSc entrance exam papers from 2008 to 2023: digital technology,
electronics, measurement technology, signals and systems, power engineering. The mathematics questions are left out.

- Questions are grouped by topic, newest first. The source line gives the exam, the printed number and the points, and the date
  links to the original paper. A question that was asked again appears once, with all its sources.
- Figures are redrawn. Misprints that change a result are corrected and marked.
- The solutions are written for somebody who has forgotten the topic, and explain the typical traps.
- Where the published key is wrong or doubtful, the solution says why. The solved book ends with a list of these questions.

This is an unofficial collection, not connected to the university. Found a mistake? Please open an issue.

## How to build

Needed: Linux, Python 3 with [PyMuPDF](https://pymupdf.readthedocs.io/), and the [Tectonic](https://tectonic-typesetting.github.io/) binary.

```sh
python3 -m venv .venv && .venv/bin/pip install pymupdf
mkdir -p tools        # put the tectonic binary here
. scripts/env.sh
python3 scripts/build.py                       # both books, into pdf/; takes 5 to 10 minutes
scripts/check.sh content/2019-maj/2019-maj-E1.tex   # one exercise, as page images in build/check/
python3 scripts/status.py                      # compares the files with the list of all questions
```

One file per question is in `content/<exam>/`, the style and the drawing macros are in `tex/` (see [tex/MACROS.md](tex/MACROS.md)).

## Sources

The original papers are not in this repository, they belong to their authors.
`bash scripts/download.sh` and `bash scripts/download_official.sh` fetch them from
[VIK HK](https://vik.hk/dokumentumok/villamosmernok-zarovizsga-feladatsorok/),
[VIK Wiki](https://vik.wiki/Villamosm%C3%A9rn%C3%B6k_BSc_z%C3%A1r%C3%B3vizsga) and the faculty website.
