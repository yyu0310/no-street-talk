# AGENTS.md

no-street-talk checks formal Chinese writing for colloquial wording and suggests a formal, academic rewrite. The readers are students and professionals who write reports, slides and emails in Chinese.

## Use it from another agent

The instructions are in `SKILL.md`. Replace `$T` there with the full path to `street_talk_scan.py` in your clone.

## Layout

| Path | Purpose |
| --- | --- |
| `SKILL.md` | The skill: scope, word list scan, sentence read, report format, how to grow the list |
| `street_talk_scan.py` | Regex scanner, standard library only |
| `street_talk.tsv` | Word list, one rule per line: `regex<TAB>suggestion` |
| `examples/sample.md` | Six real lines to try the scanner on |
| `docs/` | README images |

## Run the tests

```bash
python3 street_talk_scan.py --selftest          # prints: selftest ok
python3 street_talk_scan.py examples/sample.md  # must exit 1 with 6 hits
```

After adding rows to `street_talk.tsv`, run both again, plus a probe file with sentences that should match and near misses that should not.
