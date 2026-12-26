"""Shared by check.py, build.py and status.py: reading the content files, linting them, running tectonic, reading its log."""
import glob, json, os, re, subprocess
import lock

ROOT = lock.root
KEYS = ("ok", "wrong", "none", "unsure")
SUBJECTS = ("D", "E", "MT", "J", "V", "M")
ID = re.compile(r"(\d{4}-[a-z]+)-(D|E|MT|J|V|M)(\d+)([a-z]?)")


def exams():
    """Exam keys from tex/forrasok.tex, oldest first, with their printed dates."""
    text = open(f"{ROOT}/tex/forrasok.tex", encoding="utf8").read()
    return dict(re.findall(r"^\\forras\{([^}]+)\}\{([^}]+)\}", text, re.M))


def load_sections(path=None):
    """[(chapter key, chapter title, [(section key, section title), ...]), ...] or None if the file is missing."""
    path = path or f"{ROOT}/content/sections.json"
    if not os.path.exists(path):
        return None
    data = json.load(open(path, encoding="utf8"))
    if isinstance(data, dict) and "chapters" in data:
        data = data["chapters"]

    def items(x):  # accepts [{"key":..,"title":..}, ...], {"key": {...}} and {"key": "title"}
        for e in ([{"key": k, **(v if isinstance(v, dict) else {"title": v})} for k, v in x.items()] if isinstance(x, dict) else x):
            e = {"key": e, "title": e} if isinstance(e, str) else e
            key = e.get("key") or e.get("id")
            yield key, e.get("title") or e.get("name") or e.get("cim") or key, e
    return [(k, t, [(sk, st) for sk, st, _ in items(e.get("sections") or [])]) for k, t, e in items(data)]


def load_catalog():
    """{id: entry} from content/catalog.json, or None if the file is missing."""
    path = f"{ROOT}/content/catalog.json"
    if not os.path.exists(path):
        return None
    return {x["id"]: x for x in json.load(open(path, encoding="utf8"))}


def other_sources(ident, catalog):
    """LaTeX definition that adds the exact duplicates of an exercise to its source line."""
    same = [x for x in (catalog or {}).values() if x.get("duplicate_of") == ident]
    return "\\renewcommand{\\tovabbiforras}{" + "".join(f"\\masikforras{{{x['exam']}}}{{{x['label']}}}{{{x['points']}}}" for x in same) + "}"


def content_files(folder="content"):
    return sorted(f for f in glob.glob(os.path.join(ROOT, folder, "*", "*.tex")) if os.path.basename(os.path.dirname(f)) != "review")


def sort_key(ident, order):
    m = ID.fullmatch(ident)
    return -order.get(m[1], -1), SUBJECTS.index(m[2]), int(m[3]), m[4]


def group(text, pos):
    """The brace group that starts at text[pos]; returns (content, position after it)."""
    depth, i = 0, pos
    while i < len(text):
        if text[i] == "\\":
            i += 2
            continue
        depth += (text[i] == "{") - (text[i] == "}")
        i += 1
        if depth == 0:
            return text[pos + 1:i - 1], i
    raise ValueError("unbalanced braces")


class Exercise:
    """One content file. .errors make it unusable, .warnings do not. Both are (line, text)."""

    def __init__(self, path, sections=None):
        self.path = os.path.abspath(path)
        self.rel = os.path.relpath(self.path, ROOT)
        self.id = os.path.splitext(os.path.basename(path))[0]
        self.exam = self.id.rsplit("-", 1)[0]
        self.errors, self.warnings, self.meta = [], [], {}
        self.section = self.subject = self.points = self.solution = ""
        self.broken = False  # unbalanced braces or environments: compiling it would only give noise
        try:
            self.text = open(self.path, encoding="utf8").read()
        except (OSError, UnicodeDecodeError) as e:
            self.text = ""
            self.errors.append((0, f"cannot read the file: {e}"))
            return
        self.lines = self.text.split("\n")
        self.check_meta(sections)
        self.check_body()

    def check_meta(self, sections):
        err = lambda t: self.errors.append((1, "META: " + t))
        m = re.match(r"% META (\{.*\})\s*$", self.lines[0])
        if not m:
            return err('the first line must be  % META {"id":...,"section":...,"answer":...,"key":...}')
        try:
            self.meta = json.loads(m[1])
        except json.JSONDecodeError as e:
            return err(f"invalid JSON: {e}")
        get = self.meta.get
        if not ID.fullmatch(self.id):
            err(f"'{self.id}' is not a valid id: <exam>-<D|E|MT|J|V|M><number>")
        elif self.exam not in exams():
            err(f"unknown exam key '{self.exam}'")
        if get("id") != self.id:
            err(f"id '{get('id')}' differs from the file name '{self.id}'")
        if os.path.basename(os.path.dirname(self.path)) != self.exam:
            err(f"the file must be in content/{self.exam}/")
        if get("key") not in KEYS:
            err(f"key '{get('key')}' must be one of {'/'.join(KEYS)}")
        if not isinstance(get("answer"), str) or not get("answer").strip():
            err("answer is missing or empty")
        self.section = get("section")
        if not self.section:
            err("section is missing")
        elif sections is not None:
            known = [k for _, _, s in sections for k, _ in s]
            if self.section not in known:
                err(f"section '{self.section}' is not in sections.json. Known: {' '.join(known)}")

    def check_body(self):
        err = lambda line, t: self.errors.append((line, t))
        # comments blanked, line structure kept
        code = "\n".join(re.sub(r"(?<!\\)((?:\\\\)*)%.*", r"\1", x) for x in self.lines)
        line = lambda pos: code.count("\n", 0, pos) + 1
        stack = []
        for m in re.finditer(r"\\(begin|end)\s*\{([^}]*)\}|\\.|[{}]", code, re.S):
            tok = m[2] and (m[1], m[2]) or m[0]
            if tok == "{" or tok[0] == "begin":
                stack.append((tok, line(m.start())))
            elif tok == "}" or tok[0] == "end":
                want = "{" if tok == "}" else ("begin", tok[1])
                if stack and stack[-1][0] == want:
                    stack.pop()
                    continue
                name = lambda t: t if isinstance(t, str) else f"\\{t[0]}{{{t[1]}}}"
                self.broken = True
                err(line(m.start()), f"{name(tok)} does not match " + (f"{name(stack[-1][0])} from line {stack[-1][1]}" if stack else "anything"))
                break
        else:
            for tok, n in stack[-1:]:
                self.broken = True
                err(n, f"{tok if isinstance(tok, str) else chr(92) + 'begin{' + tok[1] + '}'} is never closed")
        begins = [m.end() for m in re.finditer(r"\\begin\{feladat\}", code)]
        if len(begins) != 1:
            err(0, f"expected one feladat environment, found {len(begins)}")
        elif not self.errors:
            try:
                args, pos = [], begins[0]
                for _ in range(3):
                    a, pos = group(code, code.index("{", pos))
                    args.append(a)
                if args[0] != self.exam:
                    err(line(begins[0]), f"the first argument of feladat is '{args[0]}', expected '{self.exam}'")
                self.subject, self.points = args[1:]
                if "\\begin{megoldas}" in code:
                    self.solution = group(code, code.index("\\begin{megoldas}") + len("\\begin{megoldas}"))[0]
                else:
                    self.warnings.append((0, "no megoldas environment"))
            except ValueError:
                err(line(begins[0]), "feladat needs three arguments: {exam key}{printed subject and number}{points}")
        out = re.sub(r"\\begin\{feladat\}.*\\end\{feladat\}", "", code, flags=re.S).strip()
        if out:
            self.warnings.append((0, f"text outside the feladat environment: {out[:50]!r}"))
        for m in re.finditer(r"\\verb\b|\\begin\{(?:verbatim|lstlisting)\}|\\(?:input|include|documentclass|usepackage)\b", code):
            err(line(m.start()), f"{m[0]} is not allowed in an exercise")
        for m in re.finditer(r"\\includegraphics\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", code):
            if not os.path.exists(f"{ROOT}/tex/figs/{m[1]}"):
                err(line(m.start()), f"picture not found: tex/figs/{m[1]} (give the file name with its extension)")
        for m in re.finditer(r'(?<!\\)"', code):
            self.warnings.append((line(m.start()), 'straight quote ("): use „ ”'))
        for m in re.finditer(r"[\w.]+@[\w-]+\.\w+", code):
            err(line(m.start()), "looks like an e-mail address: personal data is not allowed")


def marked(ex, before=""):
    """Input lines for one exercise, with markers so that log messages can be attributed to it."""
    return f"\\typeout{{}}\\typeout{{@@BEGIN {ex.id}}}{before}\\input{{{ex.rel}}}\\typeout{{}}\\typeout{{@@END {ex.id}}}\n"


NOISE = re.compile(r"magyar\.ldf|Fontconfig|^note: |Invalid UTF-8|warnings were issued by the TeX engine")


def tectonic(tex, outdir, *extra, timeout=1800):
    """Compiles one file, returns (exit code, engine messages worth showing). The caller holds the tex lock."""
    cmd = ["tectonic", "-Z", "search-path=.", "-Z", "search-path=tex", "-Z", "search-path=tex/figs", "-Z", "continue-on-errors",
           "--keep-logs", "--outdir", outdir, *extra, tex]
    try:
        p = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, [f"tectonic did not finish in {timeout} s (endless loop?)"]
    out = p.stdout.decode("utf8", "replace").split("\n===")[0].split("\n")
    return p.returncode, [x for x in out if x.strip() and not NOISE.search(x)]


def compare_with_catalog(ex, catalog):
    """Differences between an exercise and its catalogue entry as (errors, warnings)."""
    if catalog is None or not ex.meta:
        return [], []
    x = catalog.get(ex.id)
    if x is None:
        return [f"{ex.id} is not in content/catalog.json"], []
    if x.get("duplicate_of"):
        return [f"{ex.id} is an exact duplicate of {x['duplicate_of']}: it gets no file, build.py adds it to the source line there"], []
    errors = [] if ex.section == x["section"] else [f"section '{ex.section}' differs from the catalogue: '{x['section']}'"]
    warnings = [] if ex.subject == x["label"] else [f"printed subject '{ex.subject}' differs from the catalogue: '{x['label']}'"]
    if ex.points != str(x["points"]):
        warnings.append(f"points '{ex.points}' differ from the catalogue: {x['points']}")
    return errors, warnings


class Message:
    def __init__(self, kind, ident, line, text, size=0.0):
        self.kind, self.id, self.line, self.text, self.size = kind, ident, line, text, size


def read_log(path):
    """Messages of a TeX log: kind error, overfull, glyph or stray. Also returns the @@NUM lines as {id: number}."""
    lines, raw = [], open(path, encoding="utf8", errors="replace").read().split("\n") if os.path.exists(path) else []
    joined = False
    for x in raw:  # TeX wraps its log at 79 characters
        if joined:
            lines[-1] += x
        else:
            lines.append(x)
        joined = len(x.encode()) == 79 or len(x) == 79
    now, found, numbers = "", [], {}
    for i, x in enumerate(lines):
        if x.startswith("@@BEGIN "):
            now = x[8:].strip()
        elif x.startswith("@@END "):
            now = ""
        elif x.startswith("@@NUM "):
            numbers[x.split()[1]] = x.split()[2]
        elif x.startswith("! "):
            rest = lines[i + 1:i + 25]
            n = next((int(m[1]) for y in rest if (m := re.match(r"l\.(\d+)", y))), 0)
            text = x[2:]
            if text.startswith("Undefined control sequence"):
                m = next((m for y in rest if (m := re.search(r"(\\[A-Za-z@]+)\s*$", y))), None)
                text = f"undefined command {m[1]}" if m else text
            elif "Error:" in text and rest and rest[0].startswith(" ") is False and rest[0].startswith("("):
                text += " " + rest[0]
            found.append(Message("error", now, n, text))
        elif m := re.match(r"Overfull \\[hv]box \(([\d.]+)pt too (wide|high)\)(.*)", x):
            n = re.search(r"lines? (\d+)", m[3])
            near = re.sub(r"\\\S+ |\[\]|\s+", " ", lines[i + 1] if i + 1 < len(lines) else "").strip()
            found.append(Message("overfull", now, int(n[1]) if n else 0, f"{m[1]} pt too {m[2]}" + (f", near: {near[-90:]}" if near and m[2] == "wide" else ""), float(m[1])))
        elif m := re.match(r"Missing character: There is no (.+?) in font (\S+)", x):
            kind = "stray" if m[2].startswith("nullfont") else "glyph"
            found.append(Message(kind, now, 0, f"{m[1]} in font {m[2].split('/')[0].strip('[]')}"))
    return found, numbers


def locate(ex, msg):
    """Line number for a message. Errors inside megoldas are reported at its end, so look for the command itself."""
    if m := re.fullmatch(r"undefined command (\\[A-Za-z@]+)", msg.text):
        hits = [str(n) for n, x in enumerate(ex.lines, 1) if re.search(re.escape(m[1]) + r"(?![A-Za-z@])", x)]
        if hits:
            return ",".join(hits[:6])
    end = [n for n, x in enumerate(ex.lines, 1) if "\\end{megoldas}" in x]
    if msg.line in end:
        start = next((n for n, x in enumerate(ex.lines, 1) if "\\begin{megoldas}" in x), msg.line)
        return f"{start}-{msg.line} (inside megoldas)"
    return str(msg.line or "")
