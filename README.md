# Confucius Quotes
<!-- agent-hint
covers: what the skill answers, how to install it, and where the other pages are
source: __init__.py, pyproject.toml, locale/
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill answers questions about the philosopher Confucius.
It speaks a saying that it attributes to him, his years of birth and death, or a short description of him.
On a device with a graphical interface, it also shows his portrait.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-confucius-quotes
```

Release 0.2.0 has a different set of intents, so the command permits prereleases.
Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

The skill needs an intent pipeline that matches `.intent` templates, for example Padatious or the m2v pipeline.
It needs no API key, and its code sends no network request.

## What to say

| You say | Result | It answers |
| :--- | :--- | :--- |
| "tell me a confucius quote" | A saying | One line of `quote.dialog`, for example "It does not matter how slowly you go, so long as you do not stop." |
| "who was confucius" | A description | "Confucius was a Chinese philosopher and politician of the Spring and Autumn period." or a line about Confucianism |
| "when was confucius born" | His dates | "Confucius was born on 551 BC and died on 479 BC" |
| "is confucius still alive" | His dates | "Confucius was born on 551 BC and died on 479 BC" |

Say the name of Confucius in each request.
Other languages: "citação de confúcio" (pt-PT), "cite confúcio" (pt-BR), "citation de confucius" (fr-FR).

## Settings

The skill has no settings.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | The intents, more sentences, the languages and the screen |
| [OVOS technical manual: fun and trivia skills](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | This skill next to the other skills of its group |

## Credits

JarbasAl

## License

Apache 2.0. See [LICENSE](LICENSE).
