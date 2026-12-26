"""Called by check.sh. Compiles the given exercises (or, with --macros, the examples of tex/MACROS.md) and writes page images."""
import glob, os, re, shutil, sys, tempfile, time
import pymupdf
from common import ROOT, Exercise, compare_with_catalog, load_catalog, load_sections, locate, marked, other_sources, read_log, tectonic
import lock

HEAD = "\\documentclass[11pt,oneside,openany]{report}\n\\usepackage{felveteli}\n"


def render(tmp, name, body, solved):
    """Compiles one version and renders its pages. Returns (messages, engine output, image names)."""
    with open(f"{tmp}/{name}.tex", "w", encoding="utf8") as f:
        f.write(HEAD + ("\\megoldastrue\n" if solved else "") + "\\begin{document}\n" + body + "\\end{document}\n")
    with lock.held("tex"):
        code, out = tectonic(f"{tmp}/{name}.tex", tmp, timeout=300)
        images = []
        if os.path.exists(f"{tmp}/{name}.pdf"):
            with pymupdf.open(f"{tmp}/{name}.pdf") as d:
                for i, page in enumerate(d, 1):
                    page.get_pixmap(dpi=110).save(f"{tmp}/{name}-{i}.png")
                    images.append(f"{name}-{i}.png")
    msgs, _ = read_log(f"{tmp}/{name}.log")
    if code and not any(m.kind == "error" for m in msgs):
        print("ERROR  the compiler failed:", *(out[-6:] or [f"exit code {code}"]), sep="\n  ")
    return msgs, code, images


def finish(tmp, first):
    """Moves the results into place in one step, so that parallel callers never see a half-written folder."""
    dest = f"{ROOT}/build/check/{first}"
    with lock.held("check"):
        shutil.rmtree(dest, ignore_errors=True)
        os.replace(tmp, dest)
    return os.path.relpath(dest, ROOT)


def main():
    macros = "--macros" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    os.makedirs(f"{ROOT}/build/check", exist_ok=True)
    errors, exercises = 0, {}
    if macros:
        first = "macros"
        text = open(f"{ROOT}/tex/MACROS.md", encoding="utf8").read()
        body = "\\setlength{\\fboxsep}{0pt}\n"
        for title, block in re.findall(r"^(#+ .*?)$|^```latex\n(.*?)^```", text, re.M | re.S):
            body += (f"\\par\\bigskip\\needspace{{6\\baselineskip}}{{\\sffamily\\bfseries\\color{{fo}}\\detokenize{{{title.strip('# ').replace('`', '')}}}}}\\par\n" if title
                     else "\\par\\medskip\n" + block + "\\par\n")
        inside = "".join(f"\\begin{{megoldas}}{{teszt}}\n{b}\\end{{megoldas}}\n" for b in re.findall(r"^```latex\n(.*?)^```", text, re.M | re.S))
        versions = [("macros", True, body), ("megoldasban", True, inside)]  # also inside a grabbed environment
    else:
        if not args:
            sys.exit("usage: scripts/check.sh content/<exam>/<id>.tex ...")
        sections, catalog = load_sections(), load_catalog()
        body = "\\renewcommand{\\thefeladat}{\\csname aktid\\endcsname}\n"
        for a in args:
            path = a if os.path.exists(a) else f"{ROOT}/content/{a.rsplit('-', 1)[0]}/{a}.tex"  # a bare id works too
            ex = Exercise(path, sections)
            bad, odd = compare_with_catalog(ex, catalog)
            ex.errors += [(1, t) for t in bad]
            ex.warnings += [(2, t) for t in odd]
            for n, t in ex.errors:
                print(f"ERROR  {ex.rel}:{n or ''} {t}")
            for n, t in ex.warnings:
                print(f"warn   {ex.rel}:{n or ''} {t}")
            errors += len(ex.errors)
            if ex.broken:
                print(f"       {ex.rel} is not compiled until its braces and environments match")
            elif ex.text:
                exercises[ex.id] = ex
                body += marked(ex, f"\\def\\aktid{{{ex.id}}}" + other_sources(ex.id, catalog))
        if not exercises:
            return 1
        first = next(iter(exercises))
        versions = [("feladatok", False, body), ("megoldasok", True, body)]
    for old in glob.glob(f"{ROOT}/build/check/.tmp-*"):  # left by an interrupted run
        if time.time() - os.path.getmtime(old) > 3600:
            shutil.rmtree(old, ignore_errors=True)
    tmp = tempfile.mkdtemp(prefix=".tmp-", dir=f"{ROOT}/build/check")
    seen, images = set(), []
    for name, solved, source in versions:
        msgs, code, imgs = render(tmp, name, source, solved)
        images += imgs
        errors += bool(code) and not any(m.kind == "error" for m in msgs)
        stray = {}
        for m in msgs:
            if m.kind == "stray":  # printed as one line per exercise
                stray[m.id] = stray.get(m.id, "") + m.text.split()[0]
                continue
            ex = exercises.get(m.id)
            where = f"{ex.rel}:{locate(ex, m)}" if ex else f"{name}.tex:{m.line}"
            if (where, m.kind, m.text) in seen or (m.kind == "overfull" and m.size <= 5):
                continue
            seen.add((where, m.kind, m.text))
            errors += m.kind in ("error", "glyph")
            print({"error": "ERROR  {} {}", "glyph": "ERROR  {} missing glyph {}", "overfull": "warn   {} overfull: {}"}[m.kind].format(where, m.text))
        for i, t in stray.items():
            if (i, "stray", t) not in seen:
                seen.add((i, "stray", t))
                print(f"warn   {i or name}: text lost inside a tikzpicture (missing \\node or extra ;): {t[:80]}")
    os.chmod(tmp, 0o770)
    dest = finish(tmp, first)
    for i in images:
        print(f"{dest}/{i}")
    print(f"{errors} error(s)" if errors else "OK: now look at the images")
    return 1 if errors else 0


sys.exit(main())
