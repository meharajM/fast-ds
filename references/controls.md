# Independent arithmetic and validation

The local helper uses Python 3.10+ standard library and reads CSV only. Use an approved local machine with history and logs protected. Commands below use synthetic aliases and amounts. Run from the skill root with files in a private directory. For sensitive inputs, use a private interpreter session and the functions in `scripts/reconcile.py` instead of putting actual amounts into shell history. Never paste identity documents or secrets into arguments.

## Freeze the population first

1. The identifier creates [population.csv](../assets/population.csv) from source coverage. Assign stable economic IDs to all items, including exclusions. Keep neutral IDs consistent across both blind passes. Reconcile to independent source counts. Reviewers add newly discovered items by reopening the population and freezing a new revision.
2. Two isolated people or authorized contexts each complete a separate copy of [ledger.csv](../assets/ledger.csv). Use uppercase aliases for case, revision, operator, item and evidence, beginning with a letter. Each evidence ID points to a private calculation note and source pages. Use `A_ASSET`, `A_INCOME`, `B_NR` for the qualifying non-residence route, `B_TAXED` for the taxed-income route, or `EXCLUDED`. For excluded items leave INR empty and document the reason. Leave unresolved items open. A missing value must never be filled with a guess to pass a check.
3. Use ungrouped positive INR decimals up to 12 fractional digits, with no symbols or exponents. Retain more precise originals. If a supported value is zero, negative or more precise, keep it outside automated clearance and refer for manual reconciliation. Never truncate to fit.
4. Freeze each ledger before revealing the other. Use local file hashes, for example `shasum -a 256 "$CASE"/population.csv "$CASE"/first.csv "$CASE"/second.csv` where available, and record in the private case register. Compare to the freeze before every run. Distinct aliases alone do not establish independence.

```sh
python3 scripts/reconcile.py ledger SIM1 R1 "$CASE/population.csv" "$CASE/first.csv" "$CASE/second.csv"
python3 scripts/reconcile.py quote 2.5 210 100 80 94.6543
```

The ledger requires identical case, revision, population, treatment and INR amount on both sides. It compares IDs even if rows are reordered. It tests inclusive ceilings and calculates a nominal pre-interest amount with no statutory rounding. The quote arguments are quantity, total cost, high, low and INR per currency unit. This checks only a supported quoted lot held at valuation. Verify the original quotes, dates, currency, eligibility, cost and allocation manually. An explicit zero cost requires documented legal support.

## Receipts and dates

Use [receipts.csv](../assets/receipts.csv) only after checking the relevant accepted order and actual payment history. Use one order alias and one credited row per unique receipt. Record `YES` for independently verified PAN match, `CREDITED` for confirmed credit and `289` for ITNS 289. Preserve zeroes in major head and BSR. The last three fields are principal covered, interest and total, based on Part B and supporting proof. Use ISO dates in India. Pass the taxpayer class `corporate` or `other`, issue date, receipt date, review date, ordered principal and receipts file in that order after case and order.

```sh
python3 scripts/reconcile.py payment SIM1 ORDER1 other 2026-09-30 2026-09-30 2026-12-20 100000 "$CASE/receipts.csv"
```

For that fictional order the normal deadline is 30 November and the outer deadline 31 January 2027. A single 1 December principal payment of ₹100,000 needs ₹1,000 interest. Reconcile to ₹101,000 total before treating the numbers as matched. Check the order and actual portal deadlines separately.

An exit code of 2 means hold and investigate. A successful run proves arithmetic agreement on supplied rows only. The tool blocks partial settlement, duplicate receipt keys and exact interest differences, including possible legitimate whole-rupee rounding. It does not infer a split, handle standalone interest corrections, reconcile differing issue/receipt months, recognize deadline changes, or decide late cases. For any of those use [the order procedure](orders.md), reconstruct the portal example month by month, preserve original precision, and require a documented independent decision. Never pay extra merely to clear a software warning.

A missing account on both sides, colluding operators, source authenticity, unsupported exclusions, duplicates with different IDs, signed authority, adjustments and legal conclusions require independent examination. Reconcile [events](../assets/events.csv) by statement and [years](../assets/years.csv) by filed return before considering any handoff. Verify the portal against the signed revision again after every edit.
