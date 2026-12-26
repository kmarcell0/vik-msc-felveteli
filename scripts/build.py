"""Builds pdf/vik-msc-feladatok.pdf and pdf/vik-msc-megoldasok.pdf from content/.
usage (after . scripts/env.sh):  python3 scripts/build.py [--content DIR] [--sections FILE] [--out DIR]
A broken exercise is left out of both books and reported; the exit code is then 1, but the PDFs are written.
Logs and generated files: build/book/."""
import argparse, collections, hashlib, os, resource, shutil, sys, time
import pymupdf
from common import (ROOT, Exercise, compare_with_catalog, content_files, exams, load_catalog, load_sections, locate, marked, other_sources,
                    read_log, sort_key, tectonic)
import lock

BOOKS = {"feladatok": ("vik-msc-feladatok", "Feladatok", False), "megoldasok": ("vik-msc-megoldasok", "Feladatok megoldásokkal", True)}
PREAMBLE = r"""\documentclass[11pt,oneside,openany]{report}
\usepackage{felveteli}\usepackage{longtable}
\hypersetup{bookmarksnumbered,bookmarksdepth=2,bookmarksopen,bookmarksopenlevel=0,pdftitle={VIK MSc felvételi – %(kind)s},pdflang=hu}
\makeatletter\newcommand{\aktid}{}
%% every exercise gets a link target, a bookmark and a line in the log (the numbers of the two books are compared)
\renewcommand{\feladathorog}[2]{\label{f:\aktid}\pdfbookmark[2]{\thefeladat. \forrasdatum{#1}, #2}{b:\aktid}\typeout{}\typeout{@@NUM \aktid\space\thefeladat}}
\setcounter{tocdepth}{1}\renewcommand{\@pnumwidth}{2em}
\makeatother
%(flag)s\begin{document}
\begin{titlepage}\sffamily\raggedright\vspace*{52mm}
{\large\bfseries\color{szurke}BME Villamosmérnöki és Informatikai Kar\par}\vspace{6pt}
{\fontsize{30}{36}\selectfont\bfseries\color{fo}Villamosmérnöki záróvizsga és MSc felvételi\par}\vspace{10pt}
{\color{fo}\hrule height 1.2pt}\vspace{14pt}
{\LARGE\bfseries\color{%(colour)s}%(kind)s\par}\vspace{16pt}
{\large\color{szurke}%(first)s--%(last)s · %(count)d feladat\par}
\vfill{\small\color{szurke}Nem hivatalos gyűjtemény. A feladatok forrása minden feladatnál szerepel, a dátumra kattintva az eredeti feladatsor nyílik meg.\par}
\end{titlepage}
\setcounter{page}{2}\pdfbookmark[0]{Tartalom}{tartalom}\tableofcontents
"""


def body(chapters, chosen, catalog):
    """The chapters in LaTeX. Empty chapters and sections are skipped."""
    out = []
    for key, title, sections in sorted(chapters, key=lambda c: c[0] == "matek"):
        filled = [(t, chosen[k]) for k, t in sections if chosen.get(k)]
        if not filled:
            continue
        if key == "matek":
            out.append("\\appendix\\renewcommand{\\fejezetszo}{függelék}\n")
        out.append(f"\\chapter{{{title}}}\n")
        for t, exs in filled:
            out.append(f"\\section{{{t}}}\n")
            out += [marked(e, f"\\renewcommand{{\\aktid}}{{{e.id}}}" + other_sources(e.id, catalog)) for e in exs]
    return "".join(out)


def key_table(chosen):
    """Closing table of the solved book: exercises whose official key is wrong or unsure, in book order."""
    rows = [e for exs in chosen for e in exs if e.meta["key"] in ("wrong", "unsure")]
    if not rows:
        return ""
    out = ["\\cleardoublepage\\phantomsection\\chapter*{Vitatott hivatalos kulcsok}\\addcontentsline{toc}{chapter}{Vitatott hivatalos kulcsok}",
           "\\markboth{Vitatott hivatalos kulcsok}{}",
           "Ezeknél a feladatoknál a közzétett megoldókulcs hibás, vagy a helyessége nem dönthető el egyértelműen. Az indoklás a feladat megoldásában olvasható.\n",
           "{\\small\\setlength{\\tabcolsep}{5pt}\\renewcommand{\\arraystretch}{1.25}",
           "\\begin{longtable}{@{}l>{\\raggedright\\arraybackslash}p{.36\\linewidth}>{\\raggedright\\arraybackslash}p{.34\\linewidth}l@{}}",
           "\\toprule\\textbf{Feladat} & \\textbf{Forrás} & \\textbf{Megoldásunk} & \\textbf{Hivatalos kulcs}\\\\\\midrule\\endhead\\bottomrule\\endfoot"]
    for e in rows:
        state = "\\textcolor{baj}{hibás}" if e.meta["key"] == "wrong" else "bizonytalan"
        out.append(f"\\ref{{f:{e.id}}}. & \\forrasdatum{{{e.exam}}}, {e.subject} & {e.solution} & {state}\\\\")
    return "\n".join(out) + "\n\\end{longtable}}\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--content", default="content")
    p.add_argument("--sections")
    p.add_argument("--out", default="pdf")
    a = p.parse_args()
    start, order = time.time(), {e: i for i, e in enumerate(exams())}
    dates = list(exams().values())
    chapters, catalog = load_sections(a.sections), load_catalog()
    if chapters is None:
        sys.exit("content/sections.json is missing (use --sections FILE for a test)")
    work = f"{ROOT}/build/book"
    os.makedirs(work, exist_ok=True)
    out = os.path.join(ROOT, a.out)
    os.makedirs(out, exist_ok=True)

    exercises = {}
    dropped = collections.OrderedDict()  # path -> reasons
    for f in content_files(a.content):
        e = Exercise(f, chapters)
        bad, _ = compare_with_catalog(e, catalog)
        for t in bad:  # only a duplicate is left out for this
            if "duplicate" in t:
                e.errors.append((1, t))
            else:
                print(f"warn   {e.rel}: {t}")
        if e.errors:
            dropped[e.rel] = [f"line {n}: {t}" for n, t in e.errors]
        elif e.id in exercises:
            dropped[e.rel] = ["the same id exists twice"]
        else:
            exercises[e.id] = e
    if not exercises:
        sys.exit("no usable exercise in " + a.content)

    def write(name):
        _, kind, solved = BOOKS[name]
        chosen = collections.defaultdict(list)
        for e in sorted(exercises.values(), key=lambda e: sort_key(e.id, order)):
            chosen[e.section].append(e)
        used = [order[e.exam] for e in exercises.values()]
        with open(f"{work}/{name}.tex", "w", encoding="utf8") as f:
            f.write(PREAMBLE % dict(kind=kind, flag="\\megoldastrue\n" if solved else "", colour="jo" if solved else "fo", count=len(exercises),
                                    first=dates[min(used)][:4], last=dates[max(used)][:4]))
            f.write(body(chapters, chosen, catalog))
            if solved:
                f.write(key_table([chosen[k] for _, _, s in sorted(chapters, key=lambda c: c[0] == "matek") for k, _ in s]))
            f.write("\\end{document}\n")

    def aux_state(name):
        """The files TeX hands from one pass to the next. When they stop changing, the book is finished."""
        state = [open(f, "rb").read() if os.path.exists(f) else b"" for f in (f"{work}/{name}.{x}" for x in ("aux", "toc", "out"))]
        return hashlib.sha256(b"|".join(state)).hexdigest()

    def compile_book(name):
        """One engine pass at a time. An exercise with an error is dropped and the next pass goes on without it.
        The .aux files stay in build/book/, so rebuilding after a small change needs fewer passes."""
        reset = False
        for attempt in range(1, 31):
            write(name)
            old = aux_state(name)
            t = time.time()
            code, engine = tectonic(f"build/book/{name}.tex", work, "-r", "0", "--keep-intermediates")
            msgs, numbers = read_log(f"{work}/{name}.log")
            bad = collections.OrderedDict()
            for m in msgs:
                if m.kind == "error":
                    bad.setdefault(m.id, []).append(m)
            culprits = [i for i in bad if i in exercises]
            if any("capacity exceeded" in m.text or "Emergency stop" in m.text for ms in bad.values() for m in ms) and len(culprits) > 1:
                culprits.pop()  # the last one may only be the victim of an earlier one
            print(f"{name}, pass {attempt}: {time.time() - t:.0f} s" + (f", leaving out {' '.join(culprits)}" if culprits else ""), flush=True)
            if culprits:
                for i in culprits:
                    e = exercises.pop(i)
                    dropped[e.rel] = [f"line {locate(e, m)}: {m.text}" for m in bad[i][:5]]
            elif bad or code:
                if reset:
                    sys.exit("\n".join([f"BUILD FAILED ({name}), and the error does not belong to one exercise:"]
                                       + [m.text for ms in bad.values() for m in ms][:10] + engine[-10:] + [f"log: build/book/{name}.log"]))
                reset = True  # perhaps only a damaged .aux file from an interrupted or broken pass
                for x in ("aux", "toc", "out"):
                    if os.path.exists(f"{work}/{name}.{x}"):
                        os.remove(f"{work}/{name}.{x}")
            elif aux_state(name) == old:
                return msgs, numbers
        sys.exit("BUILD FAILED: not finished after 30 passes")

    msgs, numbers = compile_book("megoldasok")
    before = set(exercises)
    msgs2, numbers2 = compile_book("feladatok")
    if set(exercises) != before:  # broken only in the unsolved book: both books must hold the same exercises
        msgs, numbers = compile_book("megoldasok")
    if numbers != numbers2 or set(numbers) != set(exercises):
        sys.exit("BUILD FAILED: the exercise numbers of the two books differ")

    seen = set()
    for m in msgs + msgs2:
        if m.kind == "glyph" or m.kind == "stray" or m.size > 5:
            seen.add(f"warn   {exercises[m.id].rel if m.id in exercises else 'front matter'}: " + {"glyph": "missing glyph ", "stray": "text lost inside a tikzpicture: "}.get(m.kind, "overfull ") + m.text)
    print("\n".join(sorted(seen)[:60]) + (f"\n... and {len(seen) - 60} more warnings" if len(seen) > 60 else ""))
    for name, (pdf, _, _) in BOOKS.items():
        shutil.copyfile(f"{work}/{name}.pdf", f"{out}/{pdf}.pdf.tmp")
        os.replace(f"{out}/{pdf}.pdf.tmp", f"{out}/{pdf}.pdf")
        with pymupdf.open(f"{out}/{pdf}.pdf") as d:
            print(f"{os.path.relpath(out, ROOT)}/{pdf}.pdf: {len(d)} pages, {os.path.getsize(f'{out}/{pdf}.pdf') / 1e6:.1f} MB, {len(d.get_toc())} bookmarks")
    keys = collections.Counter(e.meta["key"] for e in exercises.values())
    print(f"{len(exercises)} exercises ({', '.join(f'{k} {v}' for k, v in keys.items())}), {time.time() - start:.0f} s, "
          f"peak memory {resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1e6:.2f} GB")
    if dropped:
        print(f"\n!!!!!!!!!! {len(dropped)} EXERCISE(S) LEFT OUT OF BOTH BOOKS !!!!!!!!!!")
        for f, why in dropped.items():
            print(f"  {f}\n" + "\n".join(f"      {w}" for w in why))
        return 1


with lock.held("book"):  # not the tex lock: a full build takes minutes and must not stop the writers' checks
    sys.exit(main())
