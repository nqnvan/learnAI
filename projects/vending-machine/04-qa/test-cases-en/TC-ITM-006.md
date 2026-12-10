# TC-ITM-006 — Inventory Image: upload a valid image and a wrong-format file
- **Story/AC**: US-15 AC-15-08
- **Type**: Positive / Negative
- **Priority**: P2
- **Automation candidate**: No (file chooser)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-A exists.
## Test data
Any PNG image ≤ 200 KB on the execution machine; `04-qa/test-data/files/invalid-image.txt`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Edit ITM-A, Inventory Image box: record the format/size the UI allows; upload a PNG; Save | Saved successfully; the image is displayed when reopened |
| 2 | Upload `invalid-image.txt` (choose "All files" if the dialog filters) | Format error reported; the old image is kept after Save/reload |
| 3 | Check Warehouse Stock of ITM-A | Unchanged compared with before step 1 |
