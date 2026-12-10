# TC-SIN-004 — One receipt with 2 lines of the same item, different expiry dates (IN-02)
- **Story/AC**: US-03 AC-03-11, AC-03-02, AC-03-13; US-02 AC-02-11
- **Type**: Positive / Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-02

## Preconditions
SUP-N (TC-SUP-001) and ITM-S stock 0.
## Test data
DS IN-02: 2026-11-30 10:00, Supplier SUP-N, No. `QA-AUTO-INV-L001`, Desc `QA-AUTO-Receive snack with 2 different expiry dates`. Line 1: ITM-S 1.10, Carton 3, UPC 30, Loose 12, Exp 2026-12-04. Line 2: ITM-S 1.10, 2, 30, 0, Exp 2027-01-31.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add line 1 | Total **102** |
| 2 | Add line 2 (same ITM-S, different expiry) | Total **60**; the table has 2 separate lines, not merged (if merged/reported as duplicate → record it, Pending Q-27) |
| 3 | Submit | Completed |
| 4 | Item Management ITM-S | Warehouse Stock **162**; 2 batches with the same No. `QA-AUTO-INV-L001`: Rem **102** (Exp 2026-12-04), Rem **60** (Exp 2027-01-31) |
| 5 | Stock History ITM-S | 2 Purchase In rows **+102**, **+60**, Supplier SUP-N (if merged into 1 row +162 → record it) |

## Notes
Exp 2026-12-04 > Receipt Date 2026-11-30 so it is valid at stock-in time, but it is already expired at the run date 2026-12-06 (intentional, used for ST-19). If the form rejects it because Expiry < today → record it, change to 2026-12-07.
