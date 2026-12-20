"""Read-only arithmetic checks. No network, tax determinations or portal actions."""
import argparse
import calendar
import csv
from datetime import date
from decimal import Decimal, getcontext
from pathlib import Path
import re

getcontext().prec = 96
ASSETS = Path(__file__).resolve().parents[1] / "assets"
INCLUDED = ("A_ASSET", "A_INCOME", "B_NR", "B_TAXED")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def identifier(value):
    require(re.fullmatch(r"[A-Z][A-Z0-9_-]{0,31}", value or ""), "Use uppercase case-local aliases")
    require(not re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", value), "Do not use a PAN as an alias")
    return value


def number(value, zero=False):
    require(re.fullmatch(r"[0-9]{1,16}(?:\.[0-9]{1,12})?", value or ""), "Use unsigned plain decimals, up to 12 places")
    result = Decimal(value)
    require(result > 0 or zero, "Positive amount required. Resolve zero entries manually")
    return result


def rows(path, template, case):
    header = (ASSETS / (template + ".csv")).read_text(encoding="utf-8").strip().split(",")
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(reader.fieldnames == header, "Unexpected " + template + " header")
        for row in reader:
            require(None not in row and None not in row.values(), "Malformed row in " + template)
            require(row["case_id"] == case, "Case mismatch in " + template)
            yield row


def reconcile(case, revision, population, first, second):
    identifier(case)
    identifier(revision)
    expected = set()
    for row in rows(population, "population", case):
        item = identifier(row["item_id"])
        require(row["revision"] == revision and item not in expected, "Stale or repeated population item " + item)
        expected.add(item)
    require(expected, "No population")
    ledgers = []
    operators = set()
    for path in (first, second):
        entries, authors = {}, set()
        for row in rows(path, "ledger", case):
            item = identifier(row["item_id"])
            require(row["revision"] == revision and item not in entries, "Stale or repeated ledger item " + item)
            authors.add(identifier(row["operator"]))
            identifier(row["evidence_id"])
            tag = row["treatment"]
            require(tag in INCLUDED or tag == "EXCLUDED", "Unresolved treatment " + item)
            if tag == "EXCLUDED":
                require(row["inr"] == "", "Excluded value must be blank " + item)
            entries[item] = (tag, None if tag == "EXCLUDED" else number(row["inr"]))
        require(len(authors) == 1 and not authors.intersection(operators), "Use one distinct operator per ledger")
        operators.update(authors)
        require(entries.keys() == expected, "Population mismatch " + ",".join(sorted(expected ^ entries.keys())[:8]))
        ledgers.append(entries)
    for item in sorted(expected):
        require(ledgers[0][item] == ledgers[1][item], "Reviewer disagreement on " + item)
    totals = {name: Decimal(0) for name in INCLUDED}
    for tag, amount in ledgers[0].values():
        if tag in totals:
            totals[tag] += amount
    a = totals["A_ASSET"] + totals["A_INCOME"]
    b = totals["B_NR"] + totals["B_TAXED"]
    require(a or b, "No included items")
    require(a <= 10000000 and b <= 50000000, "Category ceiling exceeded. Refer the entire declaration")
    tax = a * Decimal("0.30")
    fee = Decimal(100000 if b else 0)
    return dict(totals, A_total=a, B_total=b, tax=tax, additional=tax, A_charge=2 * tax, fee=fee, nominal_inr=2 * tax + fee)


def quote(quantity, total_cost, high, low, fx):
    units, price_high, price_low, rate = map(number, (quantity, high, low, fx))
    require(price_high >= price_low, "High below low")
    market = units * (price_high + price_low) / 2
    return dict(market=market, inr=max(market, number(total_cost, zero=True)) * rate)


def month_end(day, months):
    year, month = divmod(day.year * 12 + day.month - 1 + months, 12)
    return date(year, month + 1, calendar.monthrange(year, month + 1)[1])


def payment(case, order, taxpayer, issued, received, as_of, principal, receipts):
    identifier(case)
    identifier(order)
    heads = {"corporate": ("0020", "115"), "other": ("0021", "116")}
    require(taxpayer in heads, "Unknown taxpayer class")
    issued, received, as_of = map(date.fromisoformat, (issued, received, as_of))
    require(issued <= received <= as_of, "Conflicting order dates")
    normal, outer = month_end(received, 2), month_end(issued, 4)
    require(month_end(received, 0) == month_end(issued, 0), "Issue and receipt months differ. Review both deadlines")
    require(as_of <= outer, "Outer window passed. Check actual filing status and seek urgent review")
    balance = number(principal)
    seen = set()
    interest = Decimal(0)
    for row in rows(receipts, "receipts", case):
        require(row["order_id"] == order and row["pan_match"] == "YES" and row["status"] == "CREDITED",
                "Unconfirmed receipt, taxpayer or order")
        require(row["challan"] == "289" and (row["major"], row["minor"]) == heads[taxpayer],
                "Wrong challan or tax head")
        day = date.fromisoformat(row["deposit_date"])
        require(issued <= day <= as_of, "Deposit outside the verified interval")
        require(re.fullmatch("[0-9]{7}", row["bsr"]) and re.fullmatch("[0-9]{1,5}", row["serial"]),
                "Verify BSR and serial")
        key = (row["bsr"], day, int(row["serial"]))
        require(key not in seen, "Duplicate challan")
        seen.add(key)
        part = number(row["principal"])
        cost = number(row["interest"], zero=True)
        require(part + cost == number(row["total"]), "Payment split mismatch")
        delay = max(0, (day.year - normal.year) * 12 + day.month - normal.month)
        require(cost == part * delay / 100, "Late interest, rounding or allocation differs. Recheck Form 3 Part B")
        balance -= part
        interest += cost
        require(balance >= 0, "Excess principal")
    require(balance == 0, "Unsettled principal. Reconcile Part B and payment history")
    return dict(normal_due=normal, outer_limit=outer, principal=number(principal), interest=interest,
                total=number(principal) + interest, credited_rows=len(seen))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    for name, fn, fields in [
        ("ledger", reconcile, "case revision population first second"),
        ("quote", quote, "quantity total_cost high low fx"),
        ("payment", payment, "case order taxpayer issued received as_of principal receipts"),
    ]:
        command = commands.add_parser(name)
        for field in fields.split():
            command.add_argument(field)
        command.set_defaults(run=fn)
    args = vars(parser.parse_args())
    operation = args.pop("run")
    try:
        result = operation(**args)
    except (OSError, UnicodeError, csv.Error, OverflowError):
        parser.exit(2, "HOLD. Check file access, encoding, CSV structure and dates.\n")
    except ValueError as exc:
        parser.exit(2, "HOLD. " + str(exc) + "\n")
    print("Arithmetic only. No approval, filing or proof of credit.")
    for key, value in result.items():
        print(key, format(value, "f") if isinstance(value, Decimal) else value)


if __name__ == "__main__":
    main()
