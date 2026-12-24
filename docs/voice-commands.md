# Voice commands
<!-- agent-hint
covers: intents, example sentences, required words, languages and screen output
source: __init__.py, locale/, gui/all/confucius.jpg, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md, README.md
-->

This page tells you what to say to the skill and what it answers.

Say "what did confucius say".
The skill speaks one line of its quote list, selected at random.

## Sentences

These sentences are for the `en-US` locale.

| Intent | You can say |
| :--- | :--- |
| `confucius_quote` | "tell me a confucius quote", "quote confucius", "share a wise saying from confucius", "what did confucius say about wisdom" |
| `confucius_lifespan` | "when was confucius born", "when did confucius die", "how long did confucius live", "is confucius still alive" |
| `who` | "who is confucius", "tell me about confucius", "what is confucius known for", "tell me about the life of confucius" |

- The quote intent takes no topic. A question about wisdom gets a random line, which can be about a different subject.
- Each question of `confucius_lifespan` gets the same sentence, with the years of birth and death.
- The `who` intent speaks one of two lines, selected at random.

## Intents

| Intent | Handler | Answer file | Template file | Required words (`en-US`) |
| :--- | :--- | :--- | :--- | :--- |
| `confucius_quote` | `handle_quote` | `quote.dialog` | `intents/confucius_quote.intent` | confucius, confucious |
| `confucius_lifespan` | `handle_lifespan` | `lifespan.dialog` | `intents/confucius_lifespan.intent` | confucius, confucious |
| `who` | `handle_who` | `confucius.dialog` | `who.intent` | confucius, confucious |

The file paths are relative to the folder of a locale, for example `locale/en-US/`.
The skill id is `ovos-skill-confucius-quotes.openvoiceos`.

## The name in each request

Each intent has a `.required` file that lists spellings of the name.
An utterance with none of these words must not match the intent.
The check needs ovos-workshop 9.10.0a1 or later, which sends the words to the intent engine.
It also needs an engine that reads them, for example ovos-padatious 2.3.0a1 or ovos-m2v-pipeline 0.38.0a1, or a later release.

Some locales also have `.blacklist` files.
An utterance with one of the phrases of such a file must not match that intent.
ovos-workshop 9.1.0a1 or later sends these phrases to the intent engine.

## Languages

The skill takes its sentences and its answers from the folders in `locale/`.
It registers its intents for the `lang` and the `secondary_langs` of `mycroft.conf`.

| Language | Code | Quote request |
| :--- | :--- | :--- |
| Portuguese (Portugal) | pt-PT | "citação de confúcio" |
| Portuguese (Brazil) | pt-BR | "cite confúcio" |
| Spanish (Colombia) | es-CO | "cita de confucio" |
| French | fr-FR | "citation de confucius" |
| Italian | it-IT | "cita confucio" |
| German | de-DE | "zitiere konfuzius" |
| Dutch | nl-NL | "citeer confucius" |
| Danish | da-DK | "citer confucius" |
| Kabyle | kab | "awal n Confucius" |
| Hindi | hi-IN | not supported |
| Bengali | bn-IN | not supported |
| Marwari | mwr | not supported |

The skill has more locales than the table shows.
To print all of them, run this command in a clone of the repository:

```bash
ls locale
```

The quote lists do not have the same length in all locales.
This command prints the number of lines of each list:

```bash
grep -c . locale/*/quote.dialog
```

## Screen

On a device with a graphical interface, the skill shows a portrait of Confucius.
The spoken sentence is the caption.
The skill waits for the end of the speech for 15 seconds at most, and then releases the screen.
ovos-workshop sets this limit.
For a long quote, the speech can continue after the screen is released.

![Screenshot of a portrait of Confucius with a quote as the caption](../gui.png)

---
[Home](index.md)
