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

