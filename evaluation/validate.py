"""Run the review package checks without accounts, network calls or third-party packages."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def check(ok, message):
    if not ok:
        raise SystemExit("FAIL | " + message)


def check_package():
    lines = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    names = {line[2:] for line in lines if line.startswith("!/") and not line.endswith("/")}
    required = {"README.md", "SKILL.md", "agents/openai.yaml", "LICENSE", "SECURITY.md",
                "VALIDATION.md", "CONTRIBUTING.md", "scripts/reconcile.py", "scripts/evidence.py",
                "scripts/rehearse.py", "evaluation/check_numbers.py", "evaluation/check_evidence.py"}
    check(required <= names, "Required release files are missing from the allowlist")
    links = 0
    for name in sorted(names):
        path = ROOT / name
        check(path.resolve() == path and path.is_relative_to(ROOT) and path.is_file(),
              "Missing file or unsafe path in release manifest: " + name)
        source = path.read_text(encoding="utf-8")
        check(source.strip(), "Empty file: " + name)
        if path.suffix == ".py":
            compile(source, name, "exec")
        elif path.suffix == ".csv":
            check(len(source.splitlines()) == 1 and source.startswith("case_id,"),
                  "Expected a blank CSV with its header only: " + name)
        elif path.suffix == ".md":
            for href in re.findall(r"\]\(([^)]+)\)", source):
                if href.startswith(("https://", "#")):
                    continue
                target = (path.parent / href.split("#")[0]).resolve()
                check(target.is_relative_to(ROOT) and target.exists(),
                      "Broken or out-of-project link in " + name)
                links += 1
    print(f"Checked {len(names)} listed files and {links} local links.", flush=True)


if __name__ == "__main__":
    check(sys.version_info >= (3, 10), "Python 3.10 or newer is required")
    check(__debug__, "Use normal Python with assertions enabled")
    check_package()
    for script in ("evaluation/check_numbers.py", "evaluation/check_evidence.py", "scripts/rehearse.py"):
        result = subprocess.run([sys.executable, "-B", script], cwd=ROOT, check=False,
                                capture_output=True, text=True)
        if result.returncode:
            print(result.stderr, file=sys.stderr)
            sys.exit("FAIL | " + script)
        if script.endswith("rehearse.py"):
            check(result.stdout.count("HOLD |") >= 2 and "SIMULATION ONLY" in result.stdout,
                  "Expected both rehearsal stops and the simulation warning")
        print("PASS | " + script)
    print("PASS | offline checks completed")
