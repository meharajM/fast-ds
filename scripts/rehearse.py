"""Offline fictional practice only. Creates no live declarations, orders or approvals."""
from datetime import date
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from reconcile import ASSETS, month_end, payment, quote, reconcile, require


def exercise(root):
    def ledger_file(name, template, lines):
        path = root / name
        path.write_text((ASSETS / (template + ".csv")).read_text().strip() + "\n" + lines + "\n")
        return path

    print("SIMULATION ONLY | fictional individual, eligibility and funding stipulated.")
    print("A taxed-source shareholding was omitted. Separate taxable cash income was omitted.")
    print("Simulated operators below exercise arithmetic only. No independent sign-off.")
    lot = quote("2.5", "75000", "41000", "39000", "94.6543")["inr"]
    require(lot == Decimal("9465430"), "Lot check failed")
    print("31 March 2026 | USD 41,000 high and 39,000 low give USD 40,000 average.")
    print("2.5 shares x USD 40,000 = USD 100,000, above total cost USD 75,000.")
    print(f"Use USD 100,000 x INR 94.6543 per dollar = INR {lot:,.0f}.")
    pop = ledger_file("pop", "population", "SIM,R1,LOT\nSIM,R1,INCOME")
    maker = ledger_file("maker", "ledger", f"SIM,R1,ONE,LOT,B_TAXED,{lot},E1\nSIM,R1,ONE,INCOME,A_INCOME,20000,E2")
    blind = "SIM,R1,TWO,INCOME,A_INCOME,20000,F2\nSIM,R1,TWO,LOT,B_TAXED,9465430,F1"
    wrong = ledger_file("wrong", "ledger", blind.replace("9465430", "9465431"))
    try:
        reconcile("SIM", "R1", pop, maker, wrong)
    except ValueError as error:
        require("disagreement" in str(error), "Unexpected rejection")
        print("HOLD | INR 1 mismatch. Reconstruct from original evidence before continuing.")
    else:
        raise RuntimeError("Mismatch went undetected")
    totals = reconcile("SIM", "R1", pop, maker, ledger_file("second", "ledger", blind))
    require(totals["nominal_inr"] == 112000, "Form 1 mismatch")
    print("SIMULATED Form 1 | corrected comparison. C 4(i–vi) and D 5–7, INR")
    for field, label, key in [
        ("4(i)", "Unexplained assets", "A_ASSET"), ("4(ii)", "Missed income", "A_INCOME"),
        ("4(iii)", "Category A total", "A_total"), ("4(iv)", "Non-residence route", "B_NR"),
        ("4(v)", "Shares funded from taxed income", "B_TAXED"), ("4(vi)", "Category B total", "B_total"),
        ("5", "30% tax plus 30% additional amount", "A_charge"), ("6", "One Category B fee", "fee"),
        ("7", "Total before interest", "nominal_inr")]:
        print(f"{field} {label} | INR {totals[key]:,.0f}")
    print("Stop for taxpayer. Assume verified Form 1 on 24 August 2026 for practice only.")
    print("SIMULATED Form 2 | issued and received 30 September 2026, INR 112,000.")
    print("Taxpayer payment preview | ITNS 289, AY 2026-27, 0021/116. No real debit.")
    first = "SIM,ORDER,YES,CREDITED,289,0021,116,0000001,00101,2026-10-15,62000,0,62000"
    second = "SIM,ORDER,YES,CREDITED,289,0021,116,0000001,00102,2026-12-01,50000,500,50500"
    args = ("SIM", "ORDER", "other", "2026-09-30", "2026-09-30", "2026-12-02", "112000")
    try:
        payment(*args, ledger_file("bad", "receipts", first + "\n" + first))
    except ValueError as error:
        require("Duplicate" in str(error), "Unexpected rejection")
        print("HOLD | duplicate receipt detected. Check actual credits, never pay twice.")
    else:
        raise RuntimeError("Duplicate went undetected")
    result = payment(*args, ledger_file("good", "receipts", first + "\n" + second))
    require(result["normal_due"] == date(2026, 11, 30) and result["outer_limit"] == date(2027, 1, 31)
            and result["total"] == 112500, "Payment check failed")
    print("Normal deadline", result["normal_due"], "| outer deadline", result["outer_limit"])
    print("SIMULATED Form 3 | INR 62,000 on 15 October. Remaining INR 50,000 paid 1 December.")
    print("One day past 30 November counts as one month for interest. INR 50,000 x 1% = INR 500.")
    print(f"Credited receipts | INR 62,000 + 50,500 = INR {result['total']:,.0f}.")
    print("Taxpayer verifies once. Assume receipt 2 December 2026. No certificate yet.")
    print("Expected order by", month_end(date(2026, 12, 2), 1))
    print("SIMULATED Form 4 | assume matching signed order 18 December. Only covered items.")
    print("SIMULATION ONLY | no legal determination, filing, payment, clearance or immunity.")


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        exercise(Path(folder))
