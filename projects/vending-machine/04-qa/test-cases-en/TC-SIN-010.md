# TC-SIN-010 — Negative, decimal, letters, over 999999 in Carton / Unit Per Carton / Loose
- **Story/AC**: US-03 AC-03-06
- **Type**: Negative / Boundary
- **Priority**: P1
- **Automation candidate**: Yes (data-driven)
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Stock In Add, M2, Purchase In, Add Item dialog for ITM-X. **Do not Submit** in this TC (except step 7).
## Test data
`04-qa/test-data/long-strings.md` (boundary numbers section).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Loose = `-1` | Not accepted/error; no line added |
| 2 | Carton = `-1`, UPC 24, Loose 30 (mathematical Total 6) | Error on Carton; no line added |
| 3 | Loose = `1.5` | Error; no silent rounding |
| 4 | UPC = `-24`, Carton `-1`, Loose 0 (mathematical Total +24) | Error; no line added |
| 5 | Type `abc`, `1e3`, whitespace into Loose | Not accepted or error; Total does not show NaN |
| 6 | Loose `999999`; then `1000000` | [A-27, Pending Q-27] 999999 is accepted; 1000000 gives an error. Delete the line after checking |
| 7 | If an invalid line (steps 1-5) gets added: Submit once | The server must reject it. If a receipt gets created → High bug (negative number into stock); record the receipt number and ITM-X stock before/after |
