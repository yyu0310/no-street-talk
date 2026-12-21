# no-street-talk

Claude Code skill：找出報告、簡報與信件中的口語用詞，改寫為正式書面語。

這學期我做了多份報告，發現 AI 經常把報告寫得像菜市場叫賣：「搞定」「一堆」「做不出來的東西」。每次發現新的口語寫法，這支 skill 會寫成一條規則，下一份文稿即可自動偵測。

[English](README.md) | [简体中文](README.zh-CN.md)

![六組改寫前後對照](docs/before-after.png)

*左欄是我自己簡報與說明文件裡的原句，右欄是 skill 建議的改寫。*

**安裝：** 將以下文字貼給 Claude Code。

> 將 https://github.com/yyu0310/no-street-talk clone 至 ~/.claude/skills/no-street-talk ，並確認這台電腦已安裝 Python 3。

亦可手動 clone，安裝完成後重新啟動 Claude Code：

```bash
git clone https://github.com/yyu0310/no-street-talk ~/.claude/skills/no-street-talk
```

