"""Copy only files already inspected and matched to a private request register."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import shutil
import tempfile

from reconcile import ASSETS, identifier, require

GAPS = {"MISSING", "LOCKED", "PARTIAL", "CONFLICT"}
TYPES = {".pdf", ".csv", ".xlsx", ".xls", ".json", ".txt", ".jpg", ".jpeg", ".png", ".zip"}


def digest(path):
    with path.open("rb") as source:
        h = hashlib.sha256()
        for part in iter(lambda: source.read(1024 * 1024), b""):
            h.update(part)
    return h.hexdigest()


def private_dir(path):
    require(path.resolve() == path.absolute(), "Use a direct private directory without symlinks")
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    require(path.is_dir() and path.stat().st_mode & 0o077 == 0, "Use an owner-only destination directory")


def collect(case, revision, inbox, destination, register, show_index=False):
    identifier(case)
    identifier(revision)
    inbox, destination, register = map(Path, (inbox, destination, register))
    require(inbox.is_dir() and inbox.resolve() == inbox.absolute(), "Invalid inbox")
    require(register.is_file() and not register.is_symlink(), "Invalid register")
    root = destination.resolve()
    require(not root.is_relative_to(ASSETS.parent) and not root.is_relative_to(inbox.resolve())
            and not inbox.resolve().is_relative_to(root), "Separate the private destination, inbox and skill")
    require(not any((p / ".git").exists() for p in (root, *root.parents)), "Keep case records outside repositories")
    header = (ASSETS / "requests.csv").read_text().strip().split(",")
    seen, copies, gaps = set(), [], []
    with register.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        require(reader.fieldnames == header, "Check register header")
        for row in reader:
            require(None not in row and None not in row.values(), "Malformed register row")
            require(row["case_id"] == case and row["revision"] == revision, "Case or revision mismatch")
            key, source, period = (identifier(row[name]) for name in ("request_id", "source", "period"))
            require(key not in seen, "Repeated request ID " + key)
            seen.add(key)
            name, expected, status = row["inbox_file"], row["sha256"], row["status"]
            if status in GAPS:
                require(not name and not expected, "Clear the file fields for an unresolved request")
                gaps.append((key, source, period, status))
                continue
            require(status == "VERIFIED" and re.fullmatch("[0-9a-f]{64}", expected),
                    "Inspection and SHA-256 required for " + key)
            rel = Path(name)
            item = inbox / rel
            require(not rel.is_absolute() and ".." not in rel.parts and item.absolute() == item.resolve()
                    and item.is_file() and item.stat().st_size and item.suffix.lower() in TYPES,
                    "Missing, empty, unsafe or unsupported file for " + key)
            require(digest(item) == expected, "Source changed for " + key)
            copies.append((key, source, period, item, expected))
    require(seen, "Empty request register")
    private_dir(destination)
    owner = destination / ".case"
    require(not owner.is_symlink(), "Invalid case marker")
    if not owner.exists():
        require(not any(destination.iterdir()), "Use a new, empty private evidence directory")
        with owner.open("x") as handle:
            handle.write(case)
    require(owner.read_text() == case, "Destination belongs to another case")
    for key, source, period, item, expected in copies:
        folder = destination / source / period
        private_dir(folder)
        target = folder / (expected + item.suffix.lower())
        require(not target.is_symlink(), "Unsafe destination")
        if not target.exists():
            with tempfile.NamedTemporaryFile(dir=folder) as snapshot:
                with item.open("rb") as handle:
                    shutil.copyfileobj(handle, snapshot)
                snapshot.flush()
                require(digest(Path(snapshot.name)) == expected, "Copy mismatch for " + key)
                # Link the verified temporary copy without replacing an existing original.
                target.hardlink_to(snapshot.name)
        require(target.is_file() and digest(target) == expected, "Destination changed for " + key)
        if show_index:
            print(key, target.relative_to(destination))
    return len(copies), gaps


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("case", "revision", "inbox", "destination", "register"):
        parser.add_argument(arg)
    try:
        matched, pending = collect(**vars(parser.parse_args()), show_index=True)
    except (OSError, UnicodeError, csv.Error, RuntimeError):
        parser.exit(2, "HOLD. Check local files, permissions, encoding and hard-link support. Recheck prior copies.\n")
    except ValueError as error:
        parser.exit(2, "HOLD. " + str(error) + "\n")
    print(matched, "inspected requests matched by digest.", len(pending), "open. Coverage requires review.")
    for gap in pending:
        print(*gap)
    if pending:
        parser.exit(1)
