"""Self-check for the dictionary, the topic files and the prompt check. Run: python test_dictionary.py"""
import contextlib
import io
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

import dictionary as d

folder = Path(tempfile.mkdtemp())
repo = folder / "repo.zip"
d.FETCHED = folder / "cache" / "dictionary.zip"
d.SOURCE = repo.as_uri()


def publish(text, pages=1):
    with zipfile.ZipFile(repo, "w") as z:
        for n in range(pages):
            z.writestr(f"dev-duden-main/global/page{n}.md", text)
        z.writestr("dev-duden-main/README.md", "### not a term\n")
        z.writestr("dev-duden-main/../../evil.md", "### outside\n")


TERM = "### new term{}\n**Meaning:** m\n**Usage:** \"u\"\n**Related:** r\n\n"
bundled = len(d.parse(d.BUNDLED))
with contextlib.redirect_stderr(io.StringIO()) as said:
    assert len(d.load()) == bundled, "no repo, so the bundled copy is used"
    assert "not updated" in said.getvalue()
    publish(TERM.format(""))
    d.refresh(force=True)
    assert len(d.load()) == bundled, "a nearly empty repo must not replace the dictionary"
    repo.write_text("not a zip")
    d.refresh(force=True)
    assert len(d.load()) == bundled, "a broken download must not replace the dictionary"
    publish("".join(TERM.format(i) for i in range(bundled)), pages=2)
    assert len(d.load()) == bundled, "a second fetch on the same day is skipped"
    d.refresh(force=True)
    assert len(d.load()) == 2 * bundled, "a good download is used"
shutil.rmtree(folder)

entries = d.parse(d.BUNDLED)
themes = {e["theme"] for e in entries}

for entry in entries:
    assert entry["names"], entry

for topic in d.TOPICS.glob("*.md"):
    text = topic.read_text(encoding="utf-8")
    assert re.search(r"^\*\*Use when\*\* ", text, flags=re.M), topic.name
    used = re.search(r"^\*\*Dictionary:\*\* (.+)$", text, flags=re.M)[1].split(", ")
    assert set(used) <= themes, (topic.name, set(used) - themes)

guide = (d.ROOT / "references" / "games.md").read_text(encoding="utf-8")
guides = guide + "".join(p.read_text(encoding="utf-8") for p in (d.ROOT / "references").rglob("*.md"))
named = set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", guide))
games = {t.split("/")[1] for t in themes if t.startswith("game-development/")}
assert named <= games | {"game-development"}, named - games
assert not [t for t in games if t not in guides], [t for t in games if t not in guides]

weight = d.index(entries)


def best(query):
    return max(entries, key=lambda e: d.score(e, query, weight))["heading"]


assert best("game juice").startswith("juice")
assert best("GI").startswith("global illumination")
assert best("eye adaptation").startswith("exposure adaptation")
assert best("buffer a jump").startswith("jump buffering")
assert not any(d.score(e, "wizard of oz", weight) for e in entries)


def found(*queries):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        d.search(entries, queries)
    return out.getvalue()


assert "kinematics" in found("@robotics redundancy") and "autonomy" in found("@robotics redundancy")
assert "[robotics/" not in found("@robotics", "redundancy", "@databases undo").split("## undo")[1]
assert "Nanite" in found("@unreal nanite") and "Niagara" in found("@unreal niagara"), "engine terms live in many themes"
assert "[databases" not in found("@unity unity"), "an engine name outside games is something else"
assert "[game-development/gameplay-systems]" in found("@game-development", "inventory system")
assert "undo log" in found("@nosuch undo"), "a wrong filter must not stop the other queries"


def problems(text, kind="product"):
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()) as out:
        path = Path(folder, "prompt.md")
        path.write_text(text, encoding="utf-8")
        d.check(path, kind)
    return out.getvalue()


RULES = """
| # | Rule | Depends on | How to see it |
|---|---|---|---|
| R1 | A dry crop pauses | - | skip a day without water |
| R2 | Ripe crops sell | R1 | sell one |
"""
STEPS = """
| Step | Build | Done when |
|---|---|---|
| 1. Touch | one field | harvesting works ten times in a row |
"""
PLAN = """
| Part | Tool | Effort | Made by | After | Proof |
|---|---|---|---|---|---|
| Farmer | Blender by script | xhigh, 8 rounds | Modeler | - | model sheet |
| Prices | plain code | high | Rules | - | 1,000 seasons |
| Sounds | ffmpeg | medium | Sound | Prices | loudness |
"""


def page(kind):
    text = "\n".join(f"## {names[0]}\ntext" for names in d.SECTIONS[kind])
    return text.replace("## Rules to check\ntext", "## Rules to check\n" + RULES).replace(
        "## Tools and who does what\ntext", "## Tools and who does what\n" + PLAN).replace(
        "## Build it in steps\ntext", "## Build it in six steps\n" + STEPS)


good = page("product")
assert "No problems found" in problems(good), problems(good)
assert "1 steps, 2 rules, 3 parts" in problems(good)
assert "'Tools and who does what' has no table" in problems(good.replace(PLAN, "text"))
assert "nothing under 'proof'" in problems(good.replace("| loudness |", "| - |"))
MORE = "".join(f"| Prop {n} | Blender | xhigh | Modeler | - | sheet |\n" for n in range(4))
assert "5 of 7 parts have the highest effort" in problems(good.replace(PLAN, PLAN + MORE))
assert "every part has the same effort" in problems(good.replace("xhigh, 8 rounds", "high").replace("| medium |", "| high |"))
assert "No problems found" in problems(good.replace("The game in short", "In short").replace("How it plays", "How it works"))
assert "No problems found" in problems(good.replace("Use the engine well", "Use the browser well"))
assert "missing section: ## What matters most" in problems(good.replace("## What matters most", "## Aims"))
assert "'MVP'" in problems(good.replace("## How it plays\ntext", "## How it plays\nan MVP"))
assert "No problems found" in problems(good.replace("## Leave out\ntext", "## Leave out\nno MVP"))
assert "'smooth'" in problems(good.replace("## How it plays\ntext", "## How it plays\na smooth game"))
assert "'nahtlose'" in problems(good.replace("## How it plays\ntext", "## How it plays\neine nahtlose Welt"))
assert "depends on R9, which is not in" in problems(good.replace("sell | R1", "sell | R9"))
assert "depends on R2, which is itself" in problems(good.replace("sell | R1", "sell | R2"))
assert "R1: number is used twice" in problems(good.replace("| R2 |", "| R1 |"))
assert "row 'R2' has nothing under 'how to see it'" in problems(good.replace("sell one", "-"))
assert "'Build it in steps' has no table" in problems(good.replace(STEPS, "1. first this"))
assert "nothing under 'done when'" in problems(good.replace("harvesting works ten times in a row", ""))
assert "'Rules to check' has no table" in problems(good.replace(RULES, "text"))
LIKE = "## Compared with Some Game\nMake original art.\n"
assert "No problems found" in problems(LIKE + good)
assert "does not ask for original art" in problems(LIKE.replace("original", "nice") + good)
feature = page("feature")
assert "No problems found" in problems(feature, "feature"), problems(feature, "feature")
assert "missing section: ## What exists" in problems(good, "feature")
fix = page("fix").replace("## Suspects\ntext", "## Suspects\n| Suspect | True if | Ruled out if |\n|---|---|---|\n| stale save | a | b |")
assert "No problems found" in problems(fix, "fix"), problems(fix, "fix")
assert "1 suspects" in problems(fix, "fix")
assert "'TODO'" in problems(fix.replace("## Rules for the fix\ntext", "## Rules for the fix\nTODO"), "fix")
assert "missing section: ## Suspects" in problems(fix.replace("## Suspects", "## Ideas"), "fix")
assert len(d.WORD.findall("| A ship's light, 1,500 m | well-known |")) == 6

with tempfile.TemporaryDirectory() as folder:
    root, d.FETCHED = d.ROOT, Path(folder, "cache", "dictionary.zip")
    d.ROOT = Path(folder, "skills", "dict-dev")
    old = Path(folder, "skills", "fix-idea")
    old.mkdir(parents=True)
    (old / "SKILL.md").touch()
    with contextlib.redirect_stdout(io.StringIO()) as out:
        d.mention_old_skills()
        d.mention_old_skills()
    assert out.getvalue().count("replaces fix-idea") == 1, "the old skills are mentioned once"
    d.ROOT = root
print("ok")
