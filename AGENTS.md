# ovos-skill-confucius-quotes

An OpenVoiceOS skill with three template intents: a Confucius saying, his dates and a description of him.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | `ConfuciusQuotesSkill`: one handler for each intent |
| `locale/<lang>/` | `who.intent`, `who.required`, `.dialog`, `.voc`, `skill.json` |
| `locale/<lang>/intents/` | The quote and lifespan `.intent` and `.required` files |
| `locale/<lang>/**/*.blacklist` | Phrases that stop an intent, in some locales |
| `gui/all/confucius.jpg` | The portrait that the handlers show |
| `test/unittests/` | Skill loading, plugin entry point, locale rules |
| `test/end2end/` | ovoscope tests and the golden and negative utterances |
| `docs/` | User pages. `docs/check_examples.py` compares them with the source |
| `version.py` | The release workflow writes the version block |

## Setup, test and lint

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test/unittests          # .github/workflows/build-tests.yml, coverage.yml
.venv/bin/pytest test/end2end            # .github/workflows/ovoscope.yml
ruff check . --exclude _gh_automations   # .github/workflows/lint.yml
python3 docs/check_examples.py           # after a change to the pages, the locales or __init__.py
```

## Rules that the tests and workflows enforce

- Each locale has each `.intent` file of `en-US` (`test_golden_utterances.py`).
- Each locale with intents has a `test/end2end/golden_utterances_<lang>.jsonl` file (`test_golden_utterances.py`).
- Each locale has a `.required` file for each of the three intents (`test_required_keywords.py`).
- Each template sentence contains one of the required words of its intent (`test_required_keywords.py`).
- Each golden file has rows for each intent, and each row contains a required word (`test_required_keywords.py`).
- A golden or negative row is not a sentence that a template spells out (`test_golden_rows_are_held_out.py`).
- In the locales of `TOPIC_SENTENCES`, a quote template spells out the question about a topic (same file).
- A wrong route skips its test and counts as a misroute (`test_golden_utterances.py`). A wrong route is a golden row that misses its intent, or a negative row that reaches the skill.
- The golden test uses the m2v prototype pipeline. The run fails when the routing rate is below the `ovoscope_min_routing_rate = 0.8` of `pyproject.toml`.
- `locale/en-US` must exist (`.github/workflows/skill-check.yml`).
