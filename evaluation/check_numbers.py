"""Standalone synthetic checks. Run with python3 -B evaluation/check_numbers.py."""
from datetime import date
from decimal import Decimal
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from reconcile import payment, quote, reconcile


def held(operation, *args):
    try:
        operation(*args)
    except ValueError:
        return
    raise AssertionError("Unexpected success")


def fixture(template, entries):
    p = Path(folder) / str(len(list(Path(folder).iterdir())))
    header = (ROOT / 'assets' / (template + '.csv')).read_text().strip()
    p.write_text(header + '\n' + entries + '\n')
    return p


assert quote('2.5', '210', '100', '80', '94.6543')['inr'] == Decimal('21297.2175')
assert quote('2', '500', '100', '80', '1')['inr'] == 500
held(quote, '2', '500', '80', '100', '1')
held(quote, '2', 'NaN', '100', '80', '1')
with TemporaryDirectory() as folder:
    p = fixture('population', 'SIM,R1,X\nSIM,R1,Y\nSIM,R1,Z')
    lines = 'SIM,R1,M,X,A_INCOME,30000,EV1\nSIM,R1,M,Y,B_TAXED,9000000,EV2\nSIM,R1,M,Z,EXCLUDED,,EV3'

    def check(a, b):
        return reconcile('SIM', 'R1', p, fixture('ledger', a), fixture('ledger', b))

    other = lines.replace(',M,', ',V,')
    assert check(lines, '\n'.join(reversed(other.splitlines())))['nominal_inr'] == 118000
    split = lines.replace('EXCLUDED,,', 'B_NR,10000,')
    result = check(split, split.replace(',M,', ',V,'))
    assert result['B_total'] == 9010000 and result['fee'] == 100000
    held(check, lines, other.replace('B_TAXED', 'B_NR'))
    for bad in (lines, other.replace('SIM', 'OUT'), other.replace('R1', 'R2'),
                other.replace('30000', '30001'), other.replace('A_INCOME', 'A_ASSET'),
                other.replace('EXCLUDED', 'UNKNOWN'), other.split('\n')[0], other + '\n' + other.split('\n')[0]):
        held(check, lines, bad)
    caps = lines.replace('30000', '10000000').replace('9000000', '50000000')
    assert check(caps, caps.replace(',M,', ',V,'))['nominal_inr'] == 6100000
    for limit in ('10000000', '50000000'):
        over = caps.replace(limit, limit + '.01')
        held(check, over, over.replace(',M,', ',V,'))
    args = ('SIM', 'ORDER', 'other', '2026-09-30', '2026-09-30', '2026-12-20', '100000')
    row = 'SIM,ORDER,YES,CREDITED,289,0021,116,0000001,00123,2026-12-01,100000,1000,101000'
    result = payment(*args, fixture('receipts', row))
    assert result['normal_due'] == date(2026, 11, 30) and result['outer_limit'] == date(2027, 1, 31)
    assert result['interest'] == 1000
    for bad in (row.replace('YES', 'NO'), row.replace('CREDITED', 'PENDING'), row.replace('116', '115'),
                row.replace('1000,101000', '0,100000'), row.replace('289', '280'),
                row + '\n' + row.replace('00123', '123'), row.replace('100000,1000,101000', '50000,500,50500')):
        held(payment, *args, fixture('receipts', bad))
    held(payment, *args[:4], '2026-10-01', *args[5:], fixture('receipts', row))
    held(payment, *args[:5], '2027-02-01', args[6], fixture('receipts', row))
print('Synthetic arithmetic and rejection checks passed.')
