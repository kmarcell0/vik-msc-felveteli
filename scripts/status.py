"""Compares content/ with content/catalog.json: what is missing, what is extra, counts per subject, exam and key.
usage: python3 scripts/status.py [--all] [exam or subject ...]   --all lists every missing id; a filter lists only matching ones."""
import collections, sys
from common import KEYS, SUBJECTS, Exercise, compare_with_catalog, content_files, exams, load_catalog, load_sections

args = sys.argv[1:]
wanted = [a for a in args if not a.startswith("--")]
catalog, sections = load_catalog(), load_sections()
if catalog is None:
    sys.exit("content/catalog.json is missing")
catalog = {i: x for i, x in catalog.items() if x["subject"] != "M"}  # maths is out of scope
files, notes = {}, []
for f in content_files():
    e = Exercise(f, sections)
    files[e.id] = e
    notes += [f"ERROR  {e.rel}: {t}" for _, t in e.errors]
    errors, warnings = compare_with_catalog(e, catalog)
    notes += [f"ERROR  {e.rel}: {t}" for t in errors] + [f"warn   {e.rel}: {t}" for t in warnings]

original = lambda i: catalog[i].get("duplicate_of") or i
done = {i for i in catalog if original(i) in files}
missing = [i for i in catalog if i not in done]
own = [i for i in missing if original(i) == i]  # a missing duplicate needs no file of its own


def table(title, groups, key):
    print(f"\n{title:<12}{'done':>6}{'all':>6}{'left':>6}")
    for g in groups:
        ids = [i for i in catalog if catalog[i][key] == g]
        if ids:
            d = sum(i in done for i in ids)
            print(f"{g:<12}{d:>6}{len(ids):>6}{len(ids) - d:>6}")


print("\n".join(notes))
print(f"catalogue {len(catalog)} questions, {sum(bool(x.get('duplicate_of')) for x in catalog.values())} of them duplicates; "
      f"covered {len(done)}, missing {len(missing)} ({len(own)} files to write); files {len(files)}")
table("subject", SUBJECTS, "subject")
table("exam", exams(), "exam")
keys = collections.Counter(e.meta.get("key") for e in files.values())
print("\nkey: " + ", ".join(f"{k} {keys[k]}" for k in KEYS))
for k in ("wrong", "unsure"):
    if keys[k]:
        print(f"  {k}: " + " ".join(i for i, e in files.items() if e.meta.get("key") == k))
extra = [i for i in files if i not in catalog]
if extra:
    print("\nEXTRA (not in the catalogue): " + " ".join(extra))
if wanted:
    own = [i for i in own if catalog[i]["exam"] in wanted or catalog[i]["subject"] in wanted or catalog[i]["section"] in wanted]
if own:
    shown = own if wanted or "--all" in args else own[:40]
    print(f"\nto write ({len(own)}): " + " ".join(shown) + (" ... (--all shows every one)" if len(shown) < len(own) else ""))
