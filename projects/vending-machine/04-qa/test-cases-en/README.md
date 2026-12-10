# Test cases — Warehouse management (Warehouse), UAT CMS Pacific v1.12.0.153

- **Author**: qa-test-designer — **Date**: 2026-12-06 — **Review status**: P1 Ready: `Approved (lead)` 2026-12-06 — awaiting qa-manager round 2; P2/P3: In Review
- **Data**: `04-qa/test-data/realistic-dataset.md` (abbreviated DS), `long-strings.md`, `unicode-strings.md`, `files/invalid-image.txt`
- **Traceability**: `04-qa/test-cases-en/_traceability.md`

## Result conventions
- `[A-xx]` = expectation based on the assumption for a **non-blocking** question: run and compare; if it differs → record "suspected, pending Q-xx".
- `Pending Q-xx` = a step that **does not count for pass/fail** (collect data only) until Q-xx is settled; the value in brackets is the proposal.
- "Pass/fail immediately" = an invariant that does not depend on open questions (e.g. Warehouse Stock = Σ Remaining, no negative stock).
- Q-01 (proposal) not yet available: business bugs are recorded as "Suspected — pending proposal".
- Constraints: do not turn Inventory Support on/off, do not edit Access Level/User, do not Reset All Sold Count, do not edit slot/Notification (Q-06).

## Summary
| Priority | Total | Ready | Blocked |
|---|---|---|---|
| P1 | 75 | 67 | 8 |
| P2 | 27 | 24 | 3 |
| P3 | 6 | 6 | 0 |
| **Total** | **108** | **97** | **11** |

> qa-lead 2026-12-06: TC-TYP-005 changed to `Blocked (Q-03)` (XSS payload stored permanently on the shared UAT). The XSS steps of SUP-005 (step 5), SIN-017 (step 3) and steps 4, 7 of TYP-004 are also not run. Review round 1: `04-qa/reviews/2026-12-06-lead-review.md` (includes the **smoke execution set**).

## Proposed execution order
The backbone is the ST-xx chain in DS section 5. Fill the actual receipt numbers into DS section 6 as soon as they are created.

| Phase | Milestone | TCs (in order) |
|---|---|---|
| 0. Read-only | before creating data | MER-001, SIN-001, SIN-002, SOUT-001, TYP-001, STK-008 |
| A. Preparation (ST-00) | | SUP-001 → SUP-002 → SUP-004 → SUP-003 → ITM-001 → SOUT-025 (creates IN-X) → TYP-002 → TYP-003 → STK-001 → SOUT-003 |
| B1. Stock In | ST-01..05 | SIN-003 → SIN-013 → SIN-004 → SIN-005 → SIN-006 → SIN-007 → **STK-002 (CP1)** |
| B2. At CP1 (do not Submit) | | STK-009, SOUT-012, SOUT-013, SIN-023, SLOT-001 (step 1), SCOPE-002 (ST-05b, also creates OUT-M1) |
| B3. Withdraw / Cancel | ST-06..10 | SOUT-005 → SOUT-006 (+ PERM-005, SLOT-001 step 2) → SOUT-007 (+ STK-007 step 1) → SOUT-008 (+ STK-007 step 2) → SOUT-014 |
| B4. Operator Return | ST-11..14 | RET-001 (+ STK-007 step 3) → RET-003 (+ STK-007 step 4) → RET-002 → **STK-003 (CP2)** → SIN-022 → RET-004 |
| B5. Write Off / Withdraw | ST-15..20 | SOUT-009 → SOUT-020 → SOUT-011 (before ST-17) → SOUT-016 → SOUT-010 → SOUT-015 (steps 1-3) |
| B6. Boundaries & custom type | ST-21..28 | SOUT-017 → SOUT-018 → TYP-006 → SOUT-019 → SOUT-015 (steps 4-6) |
| B7. **Final reconciliation (CP3)** | after ST-28 | **STK-004 → STK-005** → STK-006 → SIN-021 → SOUT-023 → SIN-024 → ITM-003 → SCOPE-001 |
| C. P1 negatives on sandbox (can be interleaved while waiting, after IN-X) | | SIN-008, 009, 010, 011, 012, 014; SOUT-002, 004, 027; TYP-004; ITM-002 |
| D. Other roles (switch account) | after B7 | SCOPE-003, SCOPE-004 |
| E. P2/P3 | time permitting | SIN-015..020; SOUT-021, 022, 024, 026; RET-005, 006; TYP-005, 007; SUP-005, 006, 007; ITM-005, 006, 007; STK-010, 011; PERM-001; SLOT-003 |
| F. End of session | | ITM-004 (risk of deleting ITM-X) → Cancel all Pending receipts created by QA (DS section 8) |

If short of time: A → B (all) → C → D.

## TC list
| ID | Title | Story / AC | Priority | Execution |
|---|---|---|---|---|
| TC-SUP-001 | Create a valid supplier | AC-01-01, 01-03 | P1 | Ready |
| TC-SUP-002 | Code/Name left empty | AC-01-04 | P1 | Ready |
| TC-SUP-003 | Duplicate Code/Name; duplicates across merchants | AC-01-05 | P1 | Ready |
| TC-SUP-004 | Merchant left empty (O-24) | AC-01-03, 01-04 | P1 | Ready |
| TC-SUP-005 | Length, Unicode, XSS | AC-01-06 | P2 | Ready |
| TC-SUP-006 | Update, Merchant locked, Active | AC-01-07, 01-08, 02-15 | P2 | Ready |
| TC-SUP-007 | Filter, empty, no delete button | AC-01-01, 01-02, 01-09 | P2 | Ready |
| TC-ITM-001 | Create new item, stock 0 | AC-15-01, 10-01, 03-01 | P1 | Ready |
| TC-ITM-002 | Description "undefined" (O-11) | AC-15-03 | P1 | Ready |
| TC-ITM-003 | Change price of an item with stock | AC-15-02 | P1 | Ready |
| TC-ITM-004 | Delete item with remaining stock; change merchant | AC-15-04, 15-07 | P1 | Ready |
| TC-ITM-005 | Delete item with 0 stock with Pending / history | AC-15-05, 15-06 | P2 | Ready |
| TC-ITM-006 | Inventory Image | AC-15-08 | P2 | Ready |
| TC-ITM-007 | Filter/sort/paginate items | AC-15-09 | P3 | Ready |
| TC-TYP-001 | System types by direction | AC-04-01, 02-04, 07-03 | P1 | Ready |
| TC-TYP-002 | Create IN type | AC-04-02, 04-03 | P1 | Ready |
| TC-TYP-003 | Create OUT type with the same name | AC-04-02, 04-03 | P1 | Ready |
| TC-TYP-004 | Invalid type name | AC-04-04..06 | P1 | Ready |
| TC-TYP-005 | XSS in type name | AC-04-07 | P2 | Blocked (Q-03) |
| TC-TYP-006 | Ledger records custom type | AC-04-10, 11-02, 09-07 | P1 | Ready |
| TC-TYP-007 | Edit/delete type | AC-04-09, 04-11 | P3 | Ready |
| TC-SIN-001 | Form, Merchant lookup | AC-02-01, 02-02, 12-04 | P1 | Ready |
| TC-SIN-002 | Type requires Merchant | AC-02-03, 02-04 | P1 | Ready |
| TC-SIN-003 | IN-01 carton + loose, manually entered number | AC-02-11, 03-02, 03-13, 10-03 | P1 | Ready |
| TC-SIN-004 | IN-02 two lines with different expiry dates | AC-03-11 | P1 | Ready |
| TC-SIN-005 | IN-03 auto-generated number | AC-02-06 | P1 | Ready |
| TC-SIN-006 | IN-04 near-expiry batch | AC-03-10, 03-13 | P1 | Ready |
| TC-SIN-007 | IN-05 custom type, loose only | AC-03-03, 04-10 | P1 | Ready |
| TC-SIN-008 | Carton without Unit Per Carton | AC-03-04 | P1 | Ready |
| TC-SIN-009 | Total = 0 | AC-03-05 | P1 | Ready |
| TC-SIN-010 | Negative/decimal/letters/out of bounds | AC-03-06 | P1 | Ready |
| TC-SIN-011 | Expiry ≤ stock-in date (O-14) | AC-03-08..10 | P1 | Ready |
| TC-SIN-012 | No item | AC-02-10, 03-12 | P1 | Ready |
| TC-SIN-013 | Duplicate receipt number | AC-02-07 | P1 | Ready |
| TC-SIN-014 | Future / empty date | AC-02-12, 02-13 | P1 | Ready |
| TC-SIN-015 | Merchant mandatory (O-02) | AC-02-05 | P2 | Ready |
| TC-SIN-016 | Batch No. format | AC-02-09 | P2 | Ready |
| TC-SIN-017 | Long Description / XSS | AC-02-17 | P2 | Ready |
| TC-SIN-018 | Double submit | AC-02-16 | P2 | Ready |
| TC-SIN-019 | Unit Price | AC-03-07 | P2 | Ready |
| TC-SIN-020 | Edit/delete line, change Merchant | AC-03-12, 02-14 | P2 | Ready |
| TC-SIN-021 | Remaining vs Received (O-04) | AC-05-06, 05-07, 05-09 | P1 | Ready |
| TC-SIN-022 | Stock In filters | AC-05-01, 02, 04, 05, 10 | P1 | Ready |
| TC-SIN-023 | Date range filter | AC-05-03 | P2 | Ready |
| TC-SIN-024 | Time, sorting, pagination (O-06) | AC-05-08, 05-12 | P3 | Ready |
| TC-RET-001 | Create Pending RET | AC-06-01, 06-02 | P1 | Ready |
| TC-RET-002 | Approve RET with Write Off | AC-06-03, 06-10 | P1 | Ready (Pending Q-10) |
| TC-RET-003 | Cancel RET | AC-06-04 | P1 | Ready |
| TC-RET-004 | Final status | AC-06-05 | P1 | Ready |
| TC-RET-005 | W > R, negative W | AC-06-07 | P2 | Ready (Pending Q-10) |
| TC-RET-006 | Double approve RET | AC-06-06 | P2 | Ready |
| TC-SOUT-001 | Stock Out form | AC-07-01..03 | P1 | Ready |
| TC-SOUT-002 | Operator None (O-15) | AC-07-04 | P1 | Ready |
| TC-SOUT-003 | Operator list | AC-07-05, 14-06 | P1 | Ready |
| TC-SOUT-004 | No item | AC-07-06 | P1 | Ready |
| TC-SOUT-005 | OUT-01 create Pending | AC-07-07, 07-08, 10-04 | P1 | Ready |
| TC-SOUT-006 | Approve OUT-01 | AC-09-04 | P1 | Ready |
| TC-SOUT-007 | Reservation of avail | AC-08-10 | P1 | Ready |
| TC-SOUT-008 | Cancel OUT-02 | AC-09-05, 08-11 | P1 | Ready |
| TC-SOUT-009 | Write Off damaged goods | AC-09-06 | P1 | Ready |
| TC-SOUT-010 | Write Off expired batch | AC-07-09, 08-06 | P1 | Ready |
| TC-SOUT-011 | Withdraw expired batch (O-13) | AC-08-05 | P1 | Ready (Pending Q-11) |
| TC-SOUT-012 | FEFO order | AC-08-02, 08-03 | P1 | Ready (Pending Q-11) |
| TC-SOUT-013 | Auto allocation | AC-08-04 | P1 | Ready (Pending Q-11) |
| TC-SOUT-014 | Exceeding item stock (O-12) | AC-08-07 | P1 | Ready |
| TC-SOUT-015 | Stock boundary of one batch; issue the remainder | AC-08-08 | P1 | Ready |
| TC-SOUT-016 | OUT-04 Withdraw snack | AC-09-04 | P1 | Ready |
| TC-SOUT-017 | Issue exactly the batch Rem | AC-08-08, 08-14, 10-06 | P1 | Ready |
| TC-SOUT-018 | OUT-07 custom type | AC-09-07 | P1 | Ready |
| TC-SOUT-019 | No double approval | AC-09-09 | P1 | Ready |
| TC-SOUT-020 | Completed/Cancelled immutable | AC-09-10, 09-11 | P1 | Ready |
| TC-SOUT-021 | Invalid Required Quantity | AC-08-09 | P2 | Ready |
| TC-SOUT-022 | Repeated item on a receipt | AC-08-12 | P2 | Ready |
| TC-SOUT-023 | SO list, filter, detail | AC-09-01..03 | P2 | Ready |
| TC-SOUT-024 | Future date, double submit | AC-07-11, 07-12 | P2 | Ready |
| TC-SOUT-025 | Item with avail 0 + create IN-X | AC-08-14 | P2 | Ready |
| TC-SOUT-026 | Change Merchant, fuzzy search | AC-07-10, 08-01 | P3 | Ready |
| TC-SOUT-027 | Stock changes midway | AC-08-13, 09-08 | P1 | Ready |
| TC-STK-001 | Baseline stock 0 | AC-10-01, 11-01 | P1 | Ready |
| TC-STK-002 | CP1 after stock in | AC-10-01, 10-03 | P1 | Ready |
| TC-STK-003 | CP2 after RET | AC-11-07, 10-09 | P1 | Ready (Pending Q-10) |
| TC-STK-004 | Final reconciliation AQUA, SNACK | AC-11-07 | P1 | Ready |
| TC-STK-005 | Final reconciliation COCA (O-03) | AC-11-07, 11-08 | P1 | Ready (Pending Q-10) |
| TC-STK-006 | Columns, signs, Date, Collected By | AC-11-01, 03..05 | P1 | Ready |
| TC-STK-007 | Pending/Cancelled in the ledger | AC-11-06 | P1 | Ready (Pending Q-10) |
| TC-STK-008 | Existing coca 1 (O-03) | AC-11-08, 06-09, 10-02 | P1 | Ready (Pending Q-10) |
| TC-STK-009 | Expired / Expiring soon labels | AC-10-05 | P2 | Ready |
| TC-STK-010 | Merchant Group; merchant with warehouse off | AC-10-07, 10-10, 14-08 | P2 | Ready |
| TC-STK-011 | Many batches, history pagination | AC-10-08, 11-09, 11-10 | P3 | Ready |
| TC-SCOPE-001 | Admin sees all merchants | AC-14-01 | P1 | Ready |
| TC-SCOPE-002 | M1/M2 isolation, duplicate numbers (O-07) | AC-02-07, 14-06 | P1 | Ready |
| TC-SCOPE-003 | Group access via URL (O-21) | AC-14-02, 14-04, 13-03 | P1 | Ready (Pending Q-21/Q-22) |
| TC-SCOPE-004 | Merchant without warehouse enabled is blocked | AC-14-03, 14-04 | P1 | Ready |
| TC-SCOPE-005 | Group with warehouse-enabled merchants | AC-14-02, 04..07 | P1 | Blocked (Q-06, Q-08) |
| TC-SCOPE-006 | merchant-demo-2 account | AC-14-03, 05, 06 | P1 | Blocked (Q-06, Q-08) |
| TC-MER-001 | Inventory Support column matches lookup | AC-12-01, 12-04 | P1 | Ready |
| TC-MER-002 | Enable flag, default | AC-12-02, 12-03 | P1 | Blocked (Q-06) |
| TC-MER-003 | Turn off with Pending/remaining stock; turn back on | AC-12-05..08 | P1 | Blocked (Q-06) |
| TC-MER-004 | Submit after being turned off | AC-12-10 | P2 | Blocked (Q-06) |
| TC-PERM-001 | View permission groups | AC-13-01, 13-10 | P2 | Ready |
| TC-PERM-002 | Permission matrix | AC-13-02..05 | P1 | Blocked (Q-06, Q-21) |
| TC-PERM-003 | Supplier / Types permissions | AC-01-10, 04-08, 13-06 | P1 | Blocked (Q-06, Q-21) |
| TC-PERM-004 | Approval permissions | AC-06-08, 09-12, 13-07 | P1 | Blocked (Q-06, Q-21) |
| TC-PERM-005 | Self-approval of receipts (record behaviour) | AC-13-08, 09-13 | P2 | Ready (Pending Q-23) |
| TC-PERM-006 | Permission revocation | AC-13-09 | P2 | Blocked (Q-06, Q-21) |
| TC-SLOT-001 | Withdraw does not change slot (view only) | AC-16-02 | P2 | Ready |
| TC-SLOT-002 | Slot, Reset, Notification | AC-16-01, 03, 04, 06 | P1 | Blocked (Q-06) |
| TC-SLOT-003 | Smoke of related modules | AC-16-05, 07..09, 15-11 | P3 | Ready |

## Notes for qa-lead
- Supplier TCs are written against the real UI (`00-exploration/inventory-observations.md` section 6: Merchant, Supplier Code, Supplier Name, Active; no delete button), **not against A-26**. AC-01-03/06/08/09 in US-01 need to be updated by the BA (O-23, O-24).
- Not yet covered: AC-02-08 (concurrent number generation), AC-03-14 (item of another merchant via API), AC-15-10 (only noted in SLOT-002, Blocked), all of US-17 (Draft, Q-02).
- The Operator Return form has not been observed yet: RET-001 must record the actual fields before the expected figures are finalised.
