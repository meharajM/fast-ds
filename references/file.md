# Filing guide · taxpayer at the controls

Read [sources](authority.md) and [case handling](cases.md). Operate only in the intended case and portal profile. Check the verified signatory and that the taxpayer wants this step. Direct navigation to the official portal is preferable to a link from a message. Never use credentials in scripts. Stop for the user to log in, complete MFA and handle protected inputs.

## Before preparing Form 1

- Read back masked identity, case, authority, India date, live filing window, prior filing and any order already issued. Check e-File → Income Tax Forms → View Filed Forms, notices and registered communications. A pending or uncertain action needs a status check, never an automatic retry.
- If a Form 2 accepting the declaration exists, do not propose another Form 1. For a rejection, inspect the order and filing window. For correction before acceptance check the current rules and whether a replacement supersedes the whole form. Revalidate all rows. No placeholder filing to reserve time.
- Require verified decision, source coverage, category calculations, no open material exceptions, specialist clearance if triggered, and the taxpayer's election before preparing a live filing preview. If any gate fails, keep working offline.

## Draft and compare

With scope for portal edits, use e-File → Income Tax Forms → File Income Tax Forms → Forms as per Other Acts → Form 1 of FADS 2026. Check the actual label against the current manual. Record every change. In Part A verify taxpayer, residence and contact details. In Part B choose all supported types. Use [the mapping](valuation.md) to fill annexures and attach supported evidence only after upload authorization. Verify format and size in the current interface. Review Parts C and D, declaration, place and legal capacity. Do not attest on the user's behalf.

Use [Form 1 manual, steps 9–17](https://www.incometax.gov.in/iec/foportal/newdownloads/form%201%20of%20fads-um) to check annexures and the preview. For I1 also review linked asset rows and Rule 3(3) adjustments. If the system aggregate differs, document the reason and any permitted separate computation. Never force a total to agree. Match the [offline output](controls.md) to each summary field before reading back the preview.

| Portal fields | Expected ledger output in order |
|---|---|
| C 4(i), 4(ii), 4(iii) | A_ASSET, A_INCOME, A_total |
| C 4(iv), 4(v), 4(vi) | B_NR, B_TAXED, B_total |
| D 5, 6, 7 | A_charge, fee, nominal_inr |

Download the preview privately or read it back field by field. Compare every entry, row count, dates, account, currency, acquisition and disposal history, values, source, file name and contents, totals and declarations against the verified freeze. Watch for defaults, dropped decimals and reset answers after saving or navigating. Obtain independent readback. Any difference or unverifiable preview blocks release. Stop before “Proceed To E-Verify” and hand control to the authorized signatory.

## At every final action

Use [the handoff card](../assets/handoff.md) for Form 1, payment and Form 3 separately. Show the exact action, version, official identity masked, amounts, deadlines, residual risks, attachments and correction limits. Stop **before** submission, e-verification, final payment initiation or any potentially binding click. The taxpayer or lawful signatory alone takes those actions. Do not ask for secrets. Approval cannot transfer these actions to the agent.

Resume only after evidence of what actually happened. Reconcile status, acknowledgement, taxpayer, verification and timestamp to the frozen preview. Save the filed copy and receipt privately. When there is no receipt or a timeout, record unknown status and check the portal before any repeat attempt. Continue with [orders](orders.md).
