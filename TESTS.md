# Tests

Run with vanilla `python3` (pure stdlib, no network, deterministic).

```sh
python3 main.py /tmp/emoji-vacation-test/entry.txt
python3 main.py /tmp/emoji-vacation-test/entry2.txt
python3 /tmp/emoji-vacation-test_validate.py
```

Results (2026-11-28, build run — v1, gate-only `validate()`):

- Both runs exit 0.
- Run 1 and run 2 byte-identical (determinism check).
- File content byte-identical to `EMOJI` ("🗻" Mount Fuji, U+1F5FB).
- Length: **1 character / 4 bytes** — inside the 1–8 gate, and optimal
  for the byte-size tie-break.
- No trailing newline; single emoji; not blank; valid UTF-8.
- `validate()` + `_validate_text()` enforce: non-blank, no control /
  non-printable characters, 1–8 characters, ≤8 bytes.
- Negative checks verified: `''`, `'   '`, `>8 chars`, `'a\x01b'`,
  `'a\tb'`, `'a\nb'` all rejected with `ValueError`; `'🗻'` accepted.
- Single-emoji strictness NOT yet enforced in v1: `'🗻🌋'`,
  `'🏖️'` (emoji + variation selector), `'A'`, `'Fuji'` were wrongly
  accepted — fixed by the improvement edit below.

Results (2026-11-28, improvement run — single-emoji validation added to
`validate()`):

- Genuine improvement (not churn): `validate()` now also requires
  exactly one emoji — a single Unicode codepoint in category `So`
  (Symbol, other). A lone letter, a word, two emojis, or an emoji plus
  a variation selector / ZWJ / modifier are all rejected, because the
  gate allows up to 8 characters but the entry's strategy is one glyph:
  one codepoint is what the judge reads, and 4 bytes is optimal for the
  tie-break. `EMOJI` stays exactly `"🗻"`, output stays
  `/output/entry.txt`, pure stdlib, deterministic.
- Both runs exit 0, byte-identical, content exactly `🗻`
  (1 char / 4 bytes), no trailing newline — unchanged.
- New negative checks verified: `'🗻🌋'` (two emojis), `'🏖️'`
  (emoji + variation selector), a ZWJ sequence, `'A'` (plain letter),
  `'Fuji'` (word) are all rejected with `ValueError`.
- Old negatives re-verified in the same run: `''`, `'   '`, a 9-char
  string, `'a\x01b'`, `'a\tb'`, `'a\nb'` all still rejected with
  `ValueError`; `'🗻'` still accepted.
- Full suite (`/tmp/emoji-vacation-test_validate.py`, vanilla `python3`,
  pure stdlib): **ALL TESTS PASSED**.
