"""Stage an approved public snapshot for a local Harness² adapter, offline."""
import json
from pathlib import Path
import shutil
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
public = ["SKILL.md"] + [
    "references/" + name + ".md" for name in
    "cases authority valuation prepare verify file orders identify controls start collect screens readiness rehearse sources".split()
]
if __name__ == "__main__":
    if sys.argv[1:] != ["--reviewed-public-copy"]:
        sys.exit("Review the public files first. Then pass --reviewed-public-copy.")
    external = Path(tempfile.mkdtemp(prefix="fast-ds-synthetic-")).resolve()
    if external.is_relative_to(root):
        sys.exit("Use a temporary directory outside the project.")
    folder = external / "tasks/tax/decision"
    sources = folder / "files"
    sources.mkdir(parents=True)
    files = {name: sources / name for name in public}
    files["evaluation/task.md"] = folder / "task.md"
    files["evaluation/grade.py"] = external / "grade.py"
    for name, target in files.items():
        actual = root / name
        if actual.resolve() != actual or not actual.is_file():
            sys.exit("Untrusted or missing file " + name)
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(actual, target)
    check = json.dumps([sys.executable, str(external / "grade.py")])
    (folder / "task.toml").write_text('outputs = ["decisions.json"]\ncheck = ' + check + '\ntimeout = 300\n')
    print(external)
