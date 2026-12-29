"""Search the dictionary, pick a starting topic, and check a finished prompt.

  python dictionary.py topics                     list the topic guides
  python dictionary.py themes [category]          list the dictionary themes, for example of game-development
  python dictionary.py terms game-feel            all terms of one or more themes
  python dictionary.py search "undo" "offline"    ranked entries for each query, "@unreal save" limits the field,
                                                  and "@game-development" on its own limits all queries after it
  python dictionary.py pick [theme-filter]        three random sparks for an idea
  python dictionary.py check my-prompt.md         check a finished product prompt
  python dictionary.py check feature my.md        check a feature prompt
  python dictionary.py check fix my.md            check a fix prompt
  python dictionary.py update                     fetch the dictionary now instead of once a day
"""
import io
import math
import os
import random
import re
import sys
import time
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "https://codeload.github.com/wydvoy/dev-duden/zip/refs/heads/main"
BUNDLED = ROOT / "dictionary.zip"
FETCHED = Path.home() / ".cache" / "dict-dev" / "dictionary.zip"
ONE_DAY = 24 * 60 * 60
MAX_BYTES = 50_000_000
TOPICS = ROOT / "references" / "topics"
STOPWORDS = set(
    "a an and any are as at be been but by can do does for from has have how i if in into is it its me my no not of"
    " on one or out so some that the their them then there they this to too up was we what when where which who why"
    " will with without you your".split()
)

# Each section is a list of accepted headings. The first one is the name shown when it is missing.
SHORT = ["The game in short", "(The \\w+ )?in short"]
STEPS = ["Build it in steps", r"Build it in .*?steps?"]
SECTIONS = {
    "product": [
        SHORT, ["What matters most"], ["How it plays", "How it works"], ["How it should feel"],
        ["How it should look"], ["Use the engine well", r"Use .+ well"], ["Tools and who does what"], ["Rules to check"], STEPS, ["Leave out"],
    ],
    "feature": [
        ["In plain words"], ["What exists"], ["What matters most"], ["How it works"], ["Rules to check"], STEPS, ["Leave out"],
    ],
    "fix": [["In plain words"], ["What happens"], ["How to see it"], ["Suspects"], ["Rules for the fix"], ["Done when"]],
}
ENGINES = {"unreal", "unity", "godot"}
OLD_SKILLS = ("idea-to-prompt", "feature-idea", "fix-idea")
EMPTY = {"", "-", "none", "keine", "nichts"}
REDUCED_SCOPE = (
    r"\bMVPs?\b|minimum viable|proof of concept|(?-i:\bv[12]\b)|version 2|nice[- ]to[- ]have|stretch goal"
    r"|future work|if time (permits|allows)|for now\b|basic version|simple version|\bTBD\b|\bTODO\b"
    r"|(add|added|do|done|handle|handled|left|leave|build|built|come|comes) (it |this |that )?(for )?later\b"
    r"|later (version|release|phase|iteration)"
    r"|(Grund|Basis|Minimal|Erst)version|einfache Version|fürs Erste|vorerst|bei Gelegenheit"
    r"|später (ergänz|hinzu|nachgerüst|umgesetzt|eingebaut|kommen|folgen)\w*|(kommt|folgt|folgen|kommen) später"
)
VAGUE = (
    r"(?<!\bas )(?<!\bhow )(?<!\btoo )\b(fast(?! fall)|quick|smooth|seamless|intuitive|user-friendly|robust|scalable|polished|modern|beautiful"
    r"|engaging|immersive|responsive|high-quality|world-class|state-of-the-art|best practices?"
    r"|(schnell|nahtlos|intuitiv|robust|skalierbar|flüssig|reibungslos|benutzerfreundlich|modern|ansprechend"
    r"|hochwertig|schön|liebevoll)(e[mnrs]?)?)\b"
)

WORD = re.compile(r"[^\W_]+(?:[-.,'’][^\W_]+)*")
LINK_TARGET = r"https?://[^\s)]+"


def norm(text):
    text = re.sub(r"[^a-z0-9*+#]", " ", text.lower().replace("colour", "color").replace("'", ""))
    return " ".join(stem(w) for w in text.split())


def stem(word):
    if len(word) > 3 and word[-1] == "s" and word[-2] != "s":
        word = word[:-1]
    return re.sub(r"(ing|ed)$", "", word) if len(word) > 5 else word


def refresh(force=False):
    """Fetch the dictionary from its repo once a day. On any failure the copy at hand stays in use."""
    tried = FETCHED.with_suffix(".tried")
    try:
        if not force and time.time() - tried.stat().st_mtime < ONE_DAY:
            return
    except OSError:
        pass
    try:
        FETCHED.parent.mkdir(parents=True, exist_ok=True)
        tried.touch()
        with urllib.request.urlopen(SOURCE, timeout=15) as response:
            data = response.read(MAX_BYTES)
        new, old = len(parse(io.BytesIO(data))), len(parse(FETCHED if FETCHED.exists() else BUNDLED))
        if new < 0.8 * old:
            raise ValueError(f"the repo has {new} terms but the copy at hand has {old}")
        part = FETCHED.with_suffix(f".{os.getpid()}")
        part.write_bytes(data)
        part.replace(FETCHED)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(f"Dictionary not updated, using the copy at hand: {error}", file=sys.stderr)


def load():
    refresh()
    return parse(FETCHED if FETCHED.exists() else BUNDLED)


def parse(archive):
    entries = []
    with zipfile.ZipFile(archive) as files:
        pages = {m[1]: files.read(m[0]).decode("utf-8").replace("\r\n", "\n")
                 for m in (re.fullmatch(r"[^/]+/([\w-]+/[\w-]+)\.md", name) for name in files.namelist()) if m}
    for theme, page in sorted(pages.items()):
        for block in re.split(r"^### ", page, flags=re.M)[1:]:
            heading, _, body = block.partition("\n")
            fields = dict(re.findall(r"^\*\*(Meaning|Related):\*\* *(.+)$", body, flags=re.M))
            base = re.sub(r"\(.*?\)", "", heading)
            aliases = re.split(r"[,/]", base) + re.split(r"[,/]", ",".join(re.findall(r"\((.*?)\)", heading)))
            entries.append({
                "theme": theme,
                "heading": heading.strip(),
                "names": {norm(n) for n in [base, *aliases] if norm(n)},
                "meaning": fields.get("Meaning", ""),
                "related": fields.get("Related", ""),
            })
    return entries


def index(entries):
    """Attach the searchable words to each entry and return how informative each word is."""
    frequency = Counter()
    for entry in entries:
        entry["name_words"] = {w for n in entry["names"] for w in n.split()}
        entry["all_words"] = entry["name_words"] | set(norm(entry["meaning"] + " " + entry["related"]).split())
        frequency.update(entry["all_words"])
    return lambda word: math.log(len(entries) / (1 + frequency[word])) + 1


def score(entry, query, weight, least=0.6):
    """0 to 1 by how much of the query the entry covers, 2 for an exact name, 0 below the least share."""
    if norm(query) in entry["names"]:
        return 2
    words = {norm(w) for w in re.findall(r"[\w+#*'-]+", query) if w.lower() not in STOPWORDS}
    words = {part for w in words for part in w.split()}
    total = sum(map(weight, words))
    if not total or sum(map(weight, words & entry["all_words"])) < least * total:
        return 0
    return sum(weight(w) * (1 if w in entry["name_words"] else 0.3) for w in words & entry["all_words"]) / total


def show(entry):
    print(f"- {entry['heading']}  [{entry['theme']}]\n    {entry['meaning']}")


def in_field(entry, field):
    """An engine's terms are spread over many themes, so its name in a game entry counts too."""
    if field in entry["theme"]:
        return True
    return (field in ENGINES and entry["theme"].startswith("game-")
            and re.search(rf"\b{field}\b", entry["heading"] + " " + entry["meaning"], flags=re.I) is not None)


def search(entries, queries, limit=5):
    weight = index(entries)
    everywhere = pool = entries
    for query in queries:
        entries = pool
        if query.startswith("@"):
            theme, _, query = query[1:].partition(" ")
            entries = [e for e in everywhere if in_field(e, theme.lower())]
            if not entries:
                print(f"\nNo theme is called '{theme}', see 'themes'. Searching all of them.")
                entries = everywhere
            if not query:
                pool = entries
                continue
        print(f"\n## {query}")
        ranked = sorted(((score(e, query, weight), e) for e in entries), key=lambda x: -x[0])
        if not ranked[0][0]:
            print("  not in the dictionary, closest by single words:")
            ranked = sorted(((score(e, query, weight, 0.35), e) for e in entries), key=lambda x: -x[0])[:3]
        seen = {}
        for points, entry in ranked:
            name = norm(re.sub(r"\(.*?\)", "", entry["heading"]))
            category = entry["theme"].split("/")[0]
            if not points or len(seen) == limit:
                break
            # The same name twice within one category means two different things.
            if seen.setdefault(name, category) == category:
                show(entry)
        if not seen:
            print("  none, try one or two technical words or browse a theme with 'terms'")


def origin(entries):
    when = time.strftime("%Y-%m-%d", time.localtime(FETCHED.stat().st_mtime)) if FETCHED.exists() else None
    return f"Dictionary: {len(entries)} terms, " + (f"fetched from dev-duden on {when}" if when else "bundled copy")


def topics():
    for path in sorted(TOPICS.glob("*.md")):
        print(f"- {path.stem}: " + re.search(r"^\*\*Use when\*\* (.+)$", path.read_text(encoding="utf-8"), re.M)[1])


def themes(entries, wanted=""):
    grouped = {}
    for theme, count in Counter(e["theme"] for e in entries if e["theme"].startswith(wanted)).items():
        category, name = theme.split("/")
        grouped.setdefault(category, []).append(f"{name} ({count})")
    for category, names in grouped.items():
        print(f"- {category}: " + ", ".join(names))


def terms(entries, wanted):
    for name in wanted:
        found = [e for e in entries if name in (e["theme"], *e["theme"].split("/"))]
        if not found:
            sys.exit(f"No theme or category is called '{name}', see 'themes'")
        for theme in dict.fromkeys(e["theme"] for e in found):
            print(f"\n## {theme}\n" + "\n".join(e["heading"] for e in found if e["theme"] == theme))


def pick(entries, theme_filter=""):
    pool = sorted({e["theme"] for e in entries if theme_filter in e["theme"]})
    if not pool:
        sys.exit(f"No theme contains '{theme_filter}'")
    for topic in random.sample(sorted(TOPICS.glob("*.md")), 3):
        theme = random.choice(pool)
        found = [e for e in entries if e["theme"] == theme]
        print(f"\n# {topic.stem} + {theme}")
        for entry in random.sample(found, min(3, len(found))):
            show(entry)


def section(text, name):
    found = re.search(rf"^## +{name} *\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S | re.I)
    return found[1] if found else ""


def table(text, name):
    rows = [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in section(text, name).splitlines() if line.lstrip().startswith("|")]
    return [row for row in rows if not set("".join(row)) <= set("-: ")]


def check_table(text, heading, columns):
    """Return the rows of a table as dictionaries, and its faults."""
    rows = table(text, heading)
    head = [c.lower() for c in rows[0]] if rows else []
    missing = [c for c in columns if c not in head]
    if missing:
        return [], [f"'{heading}' has no table with the column(s): {', '.join(missing)}"]
    faults = [f"'{heading}': row '{r[0]}' has {len(r)} cells instead of {len(head)}" for r in rows[1:] if len(r) != len(head)]
    found = [dict(zip(head, r)) for r in rows[1:] if len(r) == len(head)]
    for row in found:
        empty = [c for c in columns if c not in ("depends on", "after") and row[c].lower() in EMPTY]
        faults += [f"'{heading}': row '{row[columns[0]] or '?'}' has nothing under '{c}'" for c in empty]
    return found, faults if found or faults else [f"the table under '{heading}' is empty"]


def check_rules(rows):
    problems, seen = [], set()
    names = {row["#"] for row in rows}
    for row in rows:
        if row["#"] in seen:
            problems.append(f"rule {row['#']}: number is used twice")
        seen.add(row["#"])
        for need in re.findall(r"[A-Z]+\d+", row["depends on"]):
            if need == row["#"] or need not in names:
                problems.append(f"rule {row['#']}: depends on {need}, which is " + ("itself" if need == row["#"] else "not in the table"))
    return problems


def check(path, kind="product"):
    text = Path(path).read_text(encoding="utf-8")
    headings = {h.strip().lower() for h in re.findall(r"^## +(.+)$", text, flags=re.M)}
    problems = [f"missing section: ## {names[0]}" for names in SECTIONS[kind]
                if not any(re.fullmatch(n, h, flags=re.I) for n in names for h in headings)]

    counts = []
    if kind != "fix":
        rules, faults = check_table(text, "Rules to check", ["#", "rule", "depends on", "how to see it"])
        problems += faults + check_rules(rules)
        steps, faults = check_table(text, r"Build it in .*?steps?", ["step", "build", "done when"])
        problems += [f.replace(r"Build it in .*?steps?", "Build it in steps") for f in faults]
        counts = [f"{len(steps)} steps", f"{len(rules)} rules"]
        if kind == "product":
            parts, faults = check_table(text, "Tools and who does what", ["part", "tool", "effort", "made by", "after", "proof"])
            problems += faults
            if len(parts) > 2 and len({row["effort"].lower() for row in parts}) == 1:
                problems.append("'Tools and who does what': every part has the same effort, so nothing was decided")
            top = sum(bool(re.match(r"xhigh|max|ultra|highest", row["effort"], flags=re.I)) for row in parts)
            if len(parts) > 5 and top > len(parts) / 2:
                problems.append(f"'Tools and who does what': {top} of {len(parts)} parts have the highest effort, a third is plenty")
            counts.append(f"{len(parts)} parts")
    else:
        suspects, faults = check_table(text, "Suspects", ["suspect", "true if", "ruled out if"])
        problems += faults
        counts = [f"{len(suspects)} suspects"]

    compared = section(text, r"Compared with .+?")
    if compared and "original" not in compared.lower():
        problems.append("'Compared with' does not ask for original art, names and characters")

    current = ""
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            current = line[3:].strip().lower()
        if line.startswith("# ") or current == "leave out" or current.startswith("compared with"):
            continue
        for found in re.finditer(REDUCED_SCOPE, line, flags=re.I):
            problems.append(f"line {number}: '{found[0]}' leaves something open, decide it or move it to 'Leave out'")
        for found in re.finditer(VAGUE, line, flags=re.I):
            problems.append(f"line {number}: '{found[0]}' needs a number or something a person can see")

    print("\n".join(problems) or "No problems found")
    prose = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("|"))
    total, outside = (len(WORD.findall(re.sub(LINK_TARGET, "", part))) for part in (text, prose))
    print(", ".join(counts + [f"{outside} words outside tables", f"{total} in all"]))
    return len(problems)


def mention_old_skills():
    """The three older skills answer to the same requests. Say so once, and leave the decision to the person."""
    told = FETCHED.with_name("old-skills-mentioned")
    old = [name for name in OLD_SKILLS if (ROOT.parent / name / "SKILL.md").exists()]
    if not old or told.exists():
        return
    print(f"Note: this skill replaces {', '.join(old)}, which are still installed in {ROOT.parent}. Tell the person once,"
          " and offer to remove them. Remove nothing without a yes.\n")
    try:
        told.parent.mkdir(parents=True, exist_ok=True)
        told.touch()
    except OSError:
        pass


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    mention_old_skills()
    command, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    entries = load()
    if command == "topics":
        print(origin(entries))
        topics()
    elif command == "update":
        refresh(force=True)
        print(origin(load()))
    elif command == "themes":
        themes(entries, *args[:1])
    elif command == "pick":
        pick(entries, *args[:1])
    elif command == "search" and args:
        search(entries, args)
    elif command == "terms" and args:
        terms(entries, args)
    elif command == "check" and len(args) == 1:
        sys.exit(1 if check(args[0]) else 0)
    elif command == "check" and len(args) == 2 and args[0] in ("feature", "fix"):
        sys.exit(1 if check(args[1], args[0]) else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
