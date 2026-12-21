# no-street-talk

A Claude Code skill that finds colloquial Chinese in your reports, slides and emails, and rewrites it in a formal, academic register.

I wrote a lot of reports this term, and AI kept making them sound like a street vendor shouting at a market: 搞定, 一堆, 做不出來的東西. Each time this skill finds a new casual phrase, it turns it into a rule, so the next document gets checked for it automatically.

[繁體中文](README.zh-TW.md) | [简体中文](README.zh-CN.md)

![Six before and after rewrites](docs/before-after.png)

*The left column is lines from my own slides and docs. The right column is the rewrite the skill suggests.*

**Install:** paste this into Claude Code.

> Clone https://github.com/yyu0310/no-street-talk into ~/.claude/skills/no-street-talk and check that this computer has Python 3.

Or clone it yourself, then restart Claude Code:

```bash
git clone https://github.com/yyu0310/no-street-talk ~/.claude/skills/no-street-talk
```

## How to use it

| You say | What happens |
| --- | --- |
| `/no-street-talk report.md` | Runs the word list scan, reads every sentence, and lists each problem as before → after |
| "This sounds too casual", 「太口語」 or 「用詞不夠專業」 | The same, on the text you are working on |
| "Apply the fixes" | Writes the suggestions into the file |

If you are still writing the text, the skill only lists suggestions. It edits the file only when you ask.

It is meant for slides, written reports, emails to professors, mentors or clients, and public posts. Chat with an AI, private notes and speaker notes are left alone.

## Two layers

1. **Word list scan.** `street_talk_scan.py` checks every line against the regex rules in `street_talk.tsv` and prints the line number, the phrase and a suggested rewrite. In Marp decks it skips the front matter and the HTML comments that hold speaker notes.
2. **Sentence-by-sentence read.** Claude then reads each sentence for a question used as a heading, a casual subject, or a missing technical term.

![Scanner output](docs/scan.png)

You can run the scanner by itself:

```bash
python3 street_talk_scan.py examples/sample.md   # exit 1 if anything matches
python3 street_talk_scan.py --selftest
```

## How new rules get added

If a phrase fixed in the sentence read is likely to show up in another document, the skill adds it to `street_talk.tsv` as a regex, and the scanner catches it from then on.

Every row in the list came from a real report, slide deck or README. To add your own, write one row per line: `regex<TAB>suggestion`.

## Requirements

- Python 3, standard library only
- Claude Code for the sentence-by-sentence read. Other agents that read SKILL.md files have not been tested.

## Limits

- Suggestions are written in Traditional Chinese as used in Taiwan. Most rules do not match Simplified Chinese.
- The scanner matches regex line by line and cannot judge tone. Some hits are fine in context, such as a direct quote.
- Most rules come from academic and finance writing, for example 獲利 in place of 賺到的錢.

## License

MIT
