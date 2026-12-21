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

