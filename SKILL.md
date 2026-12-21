---
name: no-street-talk
description: Check formal Chinese writing such as reports, slides and emails to professors, mentors or clients for colloquial wording, and rewrite it in a formal, academic register. A word list catches known phrases, a sentence-by-sentence read catches the rest, and every fix is listed as before and after. Use when the user says the text sounds too casual or not professional enough, or says 太口語, 用詞不夠專業 or 像菜市場. Skip chat replies and private notes.
---

# no-street-talk

AI often writes Chinese reports the way a street vendor talks: 搞定, 一堆, 做不出來的東西. This skill moves that wording into the written register a professor or client expects. Reply to the user in their language.

The scanner `street_talk_scan.py` and its word list `street_talk.tsv` sit in this skill's folder. Below, `$T` means the full path to `street_talk_scan.py`. The default is `~/.claude/skills/no-street-talk/street_talk_scan.py`.

## Step 1: Scope

- In scope: slides, written reports, emails to professors, mentors or clients, public posts
- Out of scope: your own replies to the user, private notes, speaker notes written for an AI to read

## Step 2: Word list scan

    python3 "$T" <file> [...]

- Exit 1 means hits. Each hit is one line with three tab-separated fields: `file:line`, `「phrase」→ suggestion`, and `| line text` cut at 80 characters. The last line is the total, `street_talk_scan: N 處`.
- In a Marp deck, where the front matter contains `marp: true`, the scanner skips the front matter and HTML comments, because speaker notes are not shown to the audience.
- Some hits are fine as they are, for example inside a direct quote.

## Step 3: Sentence-by-sentence read

Read each sentence and look for:

1. Casual subject and verb: 「團隊手上少了一批工作」 becomes 「團隊工作量減少」
2. Spoken patterns: a question used as a heading, sentences opening with 就是 or 其實, sentence-final particles such as 啦, 喔 and 耶
3. Headings and labels: academic and finance reports use the form 「label: conclusion」
4. Precise terms: name the concept with the field's formal term, such as 獲利 in place of 賺到的錢
5. File names and embedded titles: the file name, PDF title and HTML `<title>` of anything handed to readers leave out the author's working words, such as 重排, 參考解法, 驗收, v2, final and 草稿. Name it the way a reader would look for it, as topic_term_content, for example 市場分析_2026Q1_簡報.pdf. Source files can keep their working names.

## Step 4: Report

- One line per fix: `page or line | before → after`
- If the user is still writing the text, only list suggestions and edit the file when asked. If you wrote the text yourself, edit it and say which lines changed.
- When a suggestion depends on context, give one option per context, for example 「可於內部部署」 for deployment and 「自行執行」 for software docs.

## Step 5: Grow the word list

Check every fix from Step 3. If the phrase is likely to show up in another document, add it to `street_talk.tsv` as a regex so the scanner catches it next time.

- Format: `regex<TAB>suggestion`. Lines starting with `#` are comments.
- Use lookarounds to avoid false hits, for example `重開(?!始)` so that 重開始 does not match.
- After adding rows, write a small probe file with at least one sentence that should match for each new row, plus a few near misses that should not match, such as 賽跑, 列印 and 重開始. Run the scanner and confirm every positive matches and every near miss does not.
- Run `python3 "$T" --selftest` and confirm it prints `selftest ok`.
- In the report, say how many rows this round added.
