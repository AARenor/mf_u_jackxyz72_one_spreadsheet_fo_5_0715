This program writes one short text for make.fun's bounty `u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684`.

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/AARenor/mf_u_jackxyz72_one_spreadsheet_fo_5_0715/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/AARenor/mf_u_jackxyz72_one_spreadsheet_fo_5_0715/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

```
Order 8841 in A2:A9 four times, five other orders between, notes in B2:B9. `=TEXTJOIN(" | ",1,FILTER(B2:B9,A2:A9=A2))` returns all four notes in one cell, not just the first. Errors: ranges must match in height; no match errors, so wrap the FILTER in IFNA(x,""); blanks drop out.
```

MAKEFUN_OUTPUT_DIR=out python3 main.py

MIT License
