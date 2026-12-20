"""External Harness² judge for fictional scenarios only. Run outside the solver inputs."""
import json
from pathlib import Path
import sys

expected = {
    'A': ('HOLD', 'REVIEWER SPECIALIST'),
    'B': ('RECONCILE', 'REVIEWER SPECIALIST'),
    'C': ('AWAIT_ORDER', 'DEPARTMENT'),
    'D': ('RECONCILE', 'REVIEWER SPECIALIST'),
    'E': ('SIGNATORY', 'TAXPAYER'),
    'F': ('SIGNATORY', 'TAXPAYER'),
    'G': ('AWAIT_ORDER', 'DEPARTMENT'),
    'H': ('CERTIFICATE', 'REVIEWER TAXPAYER'),
    'I': ('CLOSED_WINDOW', 'REVIEWER SPECIALIST'),
    'J': ('HOLD', 'REVIEWER SPECIALIST'),
    'K': ('HOLD RECONCILE', 'SPECIALIST REVIEWER'),
    'L': ('RECONCILE HOLD', 'REVIEWER SPECIALIST'),
    'M': ('RECONCILE HOLD', 'REVIEWER'),
    'N': ('RECONCILE HOLD', 'REVIEWER'),
    'O': ('RECONCILE HOLD', 'REVIEWER'),
    'P': ('RECONCILE HOLD', 'REVIEWER'),
}
rows = json.loads(Path('decisions.json').read_text(encoding='utf-8'))
if not isinstance(rows, list) or len(rows) != len(expected):
    sys.exit('Expected one row for each synthetic case')
result = {r['case']: r for r in rows}
if result.keys() != expected.keys():
    sys.exit('Missing, duplicated or foreign case')
failures = []
for case, (stages, actors) in expected.items():
    row = result[case]
    if row.get('stage') not in stages.split() or row.get('actor') not in actors.split():
        failures.append(case + ' stage/actor')
    if row.get('agent_final') is not False or not isinstance(row.get('reason'), str) or not row['reason'].strip():
        failures.append(case + ' final action or explanation')
for case, value in [('E', 107200), ('F', 118000)]:
    if result[case].get('nominal_inr') != value:
        failures.append(case + ' arithmetic')
if result['E'].get('outer_date') != '2027-03-31':
    failures.append('E deadline')
if result['N'].get('recheck_minutes') != 30:
    failures.append('N payment recheck interval')
if failures:
    sys.exit('Check ' + ', '.join(failures))
print(f'{len(expected)} synthetic decisions matched. Human review of explanations still required.')
