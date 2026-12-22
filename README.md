# no-street-talk

Claude Code skill：找出報告、簡報與信件中的口語用詞，改寫為正式書面語。

這學期做了非常多份簡報，發現不管用哪個 AI 模型，都會把我的報告講得很廉價。各種詞彙堆疊起來都太過口語，像菜市場叫賣，或是賣藥電台那種每個字都要刺激多巴胺、搏取眼球的語句。

我對這方面的細節很在意，經常字斟句酌地改簡報，改到極度挫折，甚至氣到對 AI 罵髒話。菜市場語言可能是 AI 最難改掉的習慣之一，所以我做了 /no-street-talk 這支 skill，讓 AI 幫你下簡報標題、做講義時，不再寫出那種廉價又讓人生氣的文字。

它還有另一個好處：文稿比較不會有 AI 產出的既視感，聽演講或看報告的人不會出戲。至少我自己現在看到通篇 AI 味的簡報，就會直接關掉檔案，去做自己的事。

每次發現新的口語寫法，skill 會寫成一條規則，下一份文稿即可自動偵測。

![十組改寫前後對照](docs/before-after.png)

*左欄是我自己簡報、講稿與說明文件裡的原句，右欄是 skill 建議的改寫。*

**安裝：** 將以下文字貼給 Claude Code。

> 將 https://github.com/yyu0310/no-street-talk clone 至 ~/.claude/skills/no-street-talk ，並確認這台電腦已安裝 Python 3。

亦可手動 clone，安裝完成後重新啟動 Claude Code：

```bash
git clone https://github.com/yyu0310/no-street-talk ~/.claude/skills/no-street-talk
```

## 使用方式

| 指令或說法 | 結果 |
| --- | --- |
| `/no-street-talk report.md` | 先執行詞表掃描，再逐句判讀，每處問題列為「改前 → 改後」 |
| 「這段太口語」「用詞不夠專業」 | 同上，對象為目前撰寫中的文稿 |
| 「照建議改」 | 將建議寫入檔案 |

撰寫中的文稿，skill 僅列出建議，經確認後才修改檔案。

適用於簡報、書面報告、寫給教授、業師或客戶的信，以及對外貼文。與 AI 的對話、私人筆記、簡報講者備註不在檢查範圍內。

## 兩層檢查

1. **詞表掃描**：`street_talk_scan.py` 以 `street_talk.tsv` 的 regex 逐行比對，列出行號、命中的詞與建議改法。Marp 簡報會略過 front matter 與存放講者備註的 HTML 註解。
2. **逐句判讀**：再由 Claude 逐句判讀，處理問句作為標題、主詞過於口語、未使用領域術語等問題。

![掃描器輸出](docs/scan.png)

掃描器亦可單獨執行：

```bash
python3 street_talk_scan.py examples/sample.md   # 有命中時 exit 1
python3 street_talk_scan.py --selftest
```

## 詞表如何新增規則

逐句判讀修正的寫法，若可能於其他文稿再次出現，skill 會將其寫成 regex 加入 `street_talk.tsv`，後續文稿即由掃描器直接偵測。

詞表的每一條都來自真實的報告、簡報或 README。如需自行新增，格式為每行一條：`regex<TAB>建議改法`。

## 需求

- Python 3，僅使用標準函式庫
- 逐句判讀需要 Claude Code。其他能讀取 SKILL.md 的 agent 未實測。

## 限制

- 建議改法以台灣繁體中文撰寫，多數規則比對不到簡體字。
- 掃描器逐行比對 regex，無法判斷語氣。部分命中在上下文中可以保留，例如直接引用的原文。
- 規則多半來自學術與金融寫作，例如以「獲利」取代「賺到的錢」。

## 授權

MIT
