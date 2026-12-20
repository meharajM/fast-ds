# Screen-by-screen coaching

Use one screen per turn when guiding a person. Say what to look for, what record supplies each value, what must match and what action is safe next. Check live portal text against the [Form 1 manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form%201%20of%20fads-um), [payment FAQ](https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers) and [Form 3 manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um). Baseline checked 20 December 2026. Menus can change. Never guess hidden fields or click through an unknown warning.

For each live input, add a row to [fields.csv](../assets/fields.csv) with screen, annexure, exact label, item, source and locator, supported value or private pointer, actual preview value and comparison. Keep identifiers masked outside the private record. Map additional fields from the actual screen. An unrecognized required field blocks that section. Never answer No or enter zero merely to unlock Preview.

## Before an edit

Taxpayer signs in directly on the [official portal](https://www.incometax.gov.in/iec/foportal/). Confirm masked identity, capacity, stage, latest filed version and deadline. Check e-File → Income Tax Forms → View Filed Forms → Forms as per Other Acts. Read all filings and statuses first. A private intake site or a saved draft is not a filing. Require [independent checks](verify.md), [filing safeguards](file.md) and authority before edits, saves or uploads. No live practice.

## Form 1 · declaration

| Screen | What to do and compare |
|---|---|
| File Income Tax Forms | e-File → Income Tax Forms → File Income Tax Forms → Forms as per Other Acts → Form 1 of FADS 2026. Inspect the scheme year. If missing check the window, profile and tab, then support. |
| Landing screen | Confirm PAN, mode Online and filing type. If the portal warns that an earlier form will become non-actionable, stop. Review the filed version, status, replacement date and authorization. Never click Proceed for the taxpayer. An accepting Form 2 closes replacement. |
| Let's Get Started → Part A | Check first, middle and last names, address and PAN. Passport details are optional per step 6. The manual allows PDF or ZIP up to 5 MB for that attachment. Do not upload identity documents by default. Correct mismatched profile information before continuing. |
| Part B | Match all applicable selections to the [four routes](valuation.md). Read each choice back in ordinary words. Multiple selections can apply. Check which annexures the portal actually enables. |
| Applicable annexures | For each applicable A1–A6 or I1 section, use the verified population to answer the detail question. For Yes, use Add Details. Check the saved row, original dates, jurisdiction, ownership, currency and Rule 3 total. Use the table below. Reconcile counts across annexures. |
| Supporting files | Check exact row, permitted type and size, document contents, authority and version. After every attachment change reopen the other sections and verify each file still opens against the intended row. Repeat after the last save and preview. A green tag alone is insufficient. Missing or swapped file → stop, preserve redacted evidence and raise a technical issue. |
| Parts C and D | Compare 4(i)–(vi) and 5–7 individually with the [summary map](file.md). Resolve differences, including auto-calculation and rounding. Use a separately supported computation only as the manual permits. |
| Verification and Preview | Check name, PAN, place, capacity, declaration wording, completed tabs, downloads and all attachments against the frozen version. Review the [readiness report](readiness.md). Stop before Proceed To E-Verify. The taxpayer performs the final steps privately. |

| Detail | Workpaper information to have ready, subject to live fields |
|---|---|
| A1 | Bank name and address, account number, holders, opening or closing facts, deposit ledger, rule-specific exclusions and allocation. |
| A2–A4 | Property location or item description, cost, acquisition, disposal, rights and required valuation evidence. |
| A5 | Issuer, class, lot history, quoted status, exact fractional units, cost, proceeds or high/low evidence and valuation basis. Do not substitute a stock award grant for delivered units. |
| A6 | Legal nature of interest, entity or counterparty, ownership, basis, prescribed method and specialist calculation. |
| I1 | Income source, period, amount, applicable conversion, original return bridge and any funded asset. Reconcile each source application without duplicate charging. |

## Form 2 and ITNS 289 · order and payment

1. Verify the Form 1 acknowledgement, e-verification and actual filed copy. In View Filed Forms → Forms as per Other Acts → Form 1 of FADS 2026 → View All, inspect the matching row. Look for Download Form 2 if issued. This button location is a [practitioner observation](sources.md). Verify it live. Also check registered communications. An absent order means wait or escalate, never pay an estimate.
2. Confirm the signed order, reference, receipt date, status and row 6 amount. Independently calculate the payment deadline and any delay interest with [orders](orders.md). Check Payment History and pending debits first.
3. Under e-File → e-Pay Tax → Income Tax Act 1961 → New Payment, find Foreign Assets of Small Taxpayers Disclosure Scheme 2026, ITNS 289. Check same PAN and fixed AY 2026–27. Corporate PAN uses 0020/115. Other PAN uses 0021/116. Compare the amount and interest, source of funds and payment mode. A mismatch or wrong head is a stop.
4. Present the payment review separately. Stop before payment authorization or any debit. The signatory pays. Privately save the credited receipt, BSR code, deposit date, serial, amount and split. Never repeat an uncertain debit. If no successful challan is confirmed, use [bank and portal status checks](sources.md) before interpreting Part C.

## Form 3 · one-time intimation

| Screen | Check |
|---|---|
| File Income Tax Forms → Forms as per Other Acts → Form 3 of FADS 2026 | Confirm Rule 7, PAN, Online, Original and no earlier submission. If already filed, use View Filed Forms. Require actual full credited payment before the final handoff. |
| Let's Get Started → Part A | Match all names, address and PAN with Form 1 and the order. Stop for profile corrections. |
| Part B | 2(i) order receipt date, 2(ii) Form 2 row 6, 2(iii) initial deadline, 2(iv) paid on time, 2(v) difference. Rebuild row 3 month by month for late principal and interest. Check the late principal adds to the shortfall. |
| Part C | Row 4 must list every credited challan exactly once by BSR, effective date, serial and amount. Match total to 2(ii) plus row 3 interest. If a paid challan is missing, the manual says wait 30 minutes and recheck. Then contact support if absent. Do not pay again. Escalate immediately if time is short. |
| Declaration → Preview | Verify mandatory place and read the declaration. Compare all four sections, dates, interest and receipt count. Present a fresh report and stop before Proceed To E-Verify. Only the signatory completes filing and e-verification. |

## Form 4 · retrieve and check

Use View Filed Forms → Forms as per Other Acts → Form 3 of FADS 2026 → View All. Verify Successfully e-Verified, filing date, acknowledgement and capacity. Download Receipt and the filed form. Download Form 4 appears after issue per manual section 4. Confirm the authenticated order, validity, payment and covered items against Forms 1–3 with the verifier. A submission receipt is insufficient. Record any unresolved annual duties and provide a private copy. If the order is absent or inconsistent follow [support and deadlines](sources.md).
