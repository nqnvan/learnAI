# TC-SIN-022 — Stock In list filters (single and combined)
- **Story/AC**: US-05 AC-05-01, AC-05-02, AC-05-04, AC-05-05, AC-05-10
- **Type**: Positive / Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (run after ST-14)

## Preconditions
IN-01..IN-05, RT-01 (Completed), RT-02 (Cancelled) exist.
## Test data
M2; ITM-C, ITM-S; SUP-CC.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Merchant M2 + Batch No. `QA-AUTO-INV-C00` | Exactly **2** receipts: C001, C002 (no M1 receipts) |
| 2 | Add Supplier = `coca cola` | Still 2 receipts |
| 3 | Merchant M2 + Item ITM-C | **4** receipts: IN-01, IN-04, RT-01, RT-02 (plus any ITM-C receipt created by other TCs — there must be none) |
| 4 | Item ITM-C + Status Cancelled | Only RT-02; no Approve/Cancel buttons |
| 5 | Item ITM-C + Type Operator Return | RT-01, RT-02 (`RET-...` numbers) |
| 6 | Item ITM-S | Only IN-02 |
| 7 | Batch No. `QA-AUTO-KHONG-CO` | Empty state, no error |
| 8 | Clear filters | Full list, including both `SI-` and `RET-`; all columns Batch No., Receipt Date, Merchant, Merchant Group, Supplier, Performed By, Type, Items, Status, Action; 20 rows/page |
