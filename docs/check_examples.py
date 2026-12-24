#!/usr/bin/env python3
"""Compare the tables and sentences of README.md and docs/ with the source files."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
errors = []
checked = 0


def check(ok, what):
    global checked
    checked += 1
    if not ok:
        errors.append(what)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def lines(path):
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")]


def expand(template):
    group = re.search(r"\(([^()\[\]]*)\)|\[([^()\[\]]*)\]", template)
    if not group:
        return {" ".join(template.lower().split())}
    options = (group[1] if group[1] is not None else group[2]).split("|")
    if group[2] is not None:
        options.append("")
    return set().union(*(expand(template[:group.start()] + o + template[group.end():])
                         for o in options))


def sentences(lang, intent):
    name = f"{intent}.intent"
    path = next((LOCALE / lang).rglob(name))
    return set().union(*(expand(ln) for ln in lines(path)))


def table(text, first_header):
    rows, inside = [], False
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and cells[0] == first_header:
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not cells[0].startswith(":-"):
            rows.append(cells)
    check(rows, f"no table starts with {first_header!r}")
    return rows


def quoted(text):
    return re.findall(r'"([^"]+)"', text)


# intent -> (handler, dialog), from the decorators and render() calls
code = {}
for node in ast.walk(ast.parse(read("__init__.py"))):
    if isinstance(node, ast.FunctionDef):
        for deco in node.decorator_list:
            if isinstance(deco, ast.Call) and getattr(deco.func, "id", "") == "intent_handler":
                intent = deco.args[0].value.removesuffix(".intent")
                dialog = next(c.args[0].value for c in ast.walk(node)
                              if isinstance(c, ast.Call)
                              and getattr(c.func, "attr", "") == "render")
                code[intent] = (node.name, dialog)

readme = read("README.md")
index = read("docs/index.md")
page = read("docs/voice-commands.md")
project = tomllib.loads(read("pyproject.toml"))["project"]
locales = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())

# README: each sentence is a template sentence, each answer is a dialog line
for said, _, answer in table(readme, "You say"):
    said = quoted(said)[0]
    intents = [i for i in code if said in sentences("en-US", i)]
    check(len(intents) == 1, f"README: {said!r} is not a template sentence")
    if intents:
        dialog = lines(LOCALE / "en-US" / f"{code[intents[0]][1]}.dialog")
        for text in quoted(answer):
            check(text in dialog, f"README: {text!r} is not an answer to {said!r}")

others = re.findall(r'"([^"]+)" \(([a-zA-Z-]+)\)', readme)
check(others, "README: no sentence in another language")
for said, lang in others:
    check(said.lower() in sentences(lang, "confucius_quote"), f"README: {said!r} ({lang})")

check(f"--prerelease=allow {project['name']}\n" in readme, "README: install line")
check("The skill has no settings." in readme and "settings" not in read("__init__.py"),
      "README: settings")

# intents
rows = {r[0].strip("`"): r[1:] for r in table(page.split("## Intents")[1], "Intent")}
check(set(rows) == set(code), f"intent table {sorted(rows)} != code {sorted(code)}")
for intent, (handler, answer, template, words) in rows.items():
    check(code.get(intent) == (handler.strip("`"), answer.strip("`").removesuffix(".dialog")),
          f"intent table: handler or answer file of {intent}")
    path = LOCALE / "en-US" / template.strip("`")
    check(path.is_file() and path.stem == intent, f"intent table: template file of {intent}")
    check(words.split(", ") == lines(path.with_suffix(".required")),
          f"intent table: required words of {intent}")

# en-US sentences: the two-column table under "## Sentences"
for intent, said in table(page.split("## Sentences")[1], "Intent"):
    for text in quoted(said):
        check(text in sentences("en-US", intent.strip("`")), f"sentences: {text!r} {intent}")

# the example sentence in the opening of each page
for name, text in (("index", index), ("voice-commands", page.split("## Sentences")[0])):
    said = re.findall(r'[Ss]ay "([^"]+)"', text)
    check(said, f"{name}: no example sentence")
    for text in said:
        check(text in sentences("en-US", "confucius_quote"), f"{name}: {text!r} is not a quote template")

# languages
for name, lang, said in table(page, "Language"):
    if said == "not supported":
        check(lang not in locales, f"languages: {lang} has a locale folder")
    else:
        check(lang in locales and quoted(said)[0].lower() in sentences(lang, "confucius_quote"),
              f"languages: {said} is not a quote template of {lang}")

check(f"{len(code)} intents and {len(locales)} locales" in index, "index: counts")
skill_id = next(iter(project["entry-points"]["ovos.plugin.skill"]))
skill_json = json.loads(read("locale/en-US/skill.json"))
check(f"`{skill_id}`" in page and skill_json["skill_id"] == skill_id, "skill id")

for error in errors:
    print(error)
print(f"compared: {checked} facts, {len(code)} intents, {len(locales)} locales, "
      f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
