# no-street-talk

Claude Code skill：找出报告、幻灯片与信件中的口语用词，改写为正式书面语。

这学期我做了多份报告，发现 AI 经常把报告写得像菜市场叫卖：「搞定」「一堆」「做不出来的东西」。每次发现新的口语写法，这支 skill 会写成一条规则，下一份文稿即可自动侦测。

[English](README.md) | [繁體中文](README.zh-TW.md)

![六组改写前后对照](docs/before-after.png)

*左栏是我自己幻灯片与说明文档里的原句，右栏是 skill 建议的改写。*

**安装：** 将以下文字贴给 Claude Code。

> 将 https://github.com/yyu0310/no-street-talk clone 至 ~/.claude/skills/no-street-talk ，并确认这台电脑已安装 Python 3。

亦可手动 clone，安装完成后重新启动 Claude Code：

```bash
git clone https://github.com/yyu0310/no-street-talk ~/.claude/skills/no-street-talk
```

## 使用方式

| 指令或说法 | 结果 |
| --- | --- |
| `/no-street-talk report.md` | 先运行词表扫描，再逐句判读，每处问题列为「改前 → 改后」 |
| 「这段太口语」「用词不够专业」 | 同上，对象为目前撰写中的文稿 |
| 「照建议改」 | 将建议写入文件 |

撰写中的文稿，skill 仅列出建议，经确认后才修改文件。

适用于幻灯片、书面报告、写给教授、业界导师或客户的信，以及对外帖子。与 AI 的对话、私人笔记、幻灯片讲者备注不在检查范围内。

## 两层检查

1. **词表扫描**：`street_talk_scan.py` 以 `street_talk.tsv` 的 regex 逐行比对，列出行号、命中的词与建议改法。Marp 幻灯片会略过 front matter 与存放讲者备注的 HTML 注解。
2. **逐句判读**：再由 Claude 逐句判读，处理问句作为标题、主词过于口语、未使用领域术语等问题。

![扫描器输出](docs/scan.png)

扫描器亦可单独运行：

```bash
python3 street_talk_scan.py examples/sample.md   # 有命中时 exit 1
python3 street_talk_scan.py --selftest
```

## 词表如何添加规则

逐句判读修正的写法，若可能于其他文稿再次出现，skill 会将其写成 regex 加入 `street_talk.tsv`，后续文稿即由扫描器直接侦测。

词表的每一条都来自真实的报告、幻灯片或 README。如需自行添加，格式为每行一条：`regex<TAB>建议改法`。

## 需求

- Python 3，仅使用标准库
- 逐句判读需要 Claude Code。其他能读取 SKILL.md 的 agent 未实测。

## 限制

- 建议改法以台湾繁体中文撰写，多数规则比对不到简体字。
- 扫描器逐行比对 regex，无法判断语气。部分命中在上下文中可以保留，例如直接引用的原文。
- 规则多半来自学术与金融写作，例如以「获利」取代「赚到的钱」。

## 授权

MIT
