"""Fictional file handling only. Use python3 -B evaluation/check_evidence.py."""
import csv
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from evidence import ASSETS, collect, digest


with TemporaryDirectory() as temp:
    private = Path(temp).resolve()
    incoming = private / "inbox"
    incoming.mkdir()
    raw = incoming / "mislabeled.csv"
    raw.write_text("units\n2.5\n")
    sha = digest(raw)
    reg = private / "requests.csv"
    dest = private / "evidence"
    accepted = ["SIM", "R1", "REQ1", "BROKER", "FY2025-26", "VERIFIED", raw.name, sha]
    missing = ["SIM", "R1", "REQ2", "ITR", "AY2026-27", "MISSING", "", ""]

    def run(*records, case="SIM"):
        with reg.open("w", newline="") as handle:
            handle.write((ASSETS / "requests.csv").read_text().strip() + "\n")
            csv.writer(handle).writerows(records)
        return collect(case, "R1", incoming, dest, reg)

    def reject(*records, **kwargs):
        try:
            run(*records, **kwargs)
        except ValueError:
            return
        raise AssertionError("Unsafe register accepted")

    assert run(accepted, missing) == (1, [("REQ2", "ITR", "AY2026-27", "MISSING")])
    assert run(accepted) == (1, [])
    assert len(list(dest.rglob("*.csv"))) == 1
    saved = next(dest.rglob("*.csv"))
    assert digest(saved) == sha and saved.stat().st_ino != raw.stat().st_ino
    reject(accepted, accepted)
    reject(accepted, ["OTHER", *missing[1:]])
    reject(["OTHER", *accepted[1:]], case="OTHER")
    reject([*accepted[:5], "LOCKED", raw.name, sha])
    (incoming / "link.csv").symlink_to(raw)
    for path in ["link.csv", str(raw), "../inbox/mislabeled.csv"]:
        reject([*accepted[:6], path, sha])
    raw.write_text("units\n0\n")
    reject(accepted)
    assert digest(saved) == sha
    raw.write_text("units\n2.5\n")
    saved.write_text("corrupt")
    reject(accepted)
print("Fictional inbox, case isolation, gap, duplicate, link and digest checks passed.")
