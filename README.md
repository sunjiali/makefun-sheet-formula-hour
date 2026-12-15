# Your Reorder List From One Cell

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/sunjiali/makefun-sheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/sunjiali/makefun-sheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

An entry for the make.fun bounty "One Spreadsheet Formula That Saves an Hour": a single Google Sheets formula that turns a stock sheet (item, stock, minimum, daily use) into a sorted reorder list, with a worked example, a when-to-use line and an error checklist.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` assembles the guide from fragments, re-checks the example arithmetic against the formula's logic, and writes UTF-8 text (1–1000 characters) to `$OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. Set `OUTPUT_DIR` to write elsewhere:

```bash
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT
