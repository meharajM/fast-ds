"""Build the public Pages directory from explicitly listed guide files only."""
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://meharajm.github.io/fast-ds/"
STATIC = ("index.html", "style.css", "guide.js", "mark.svg")


def check(ok, detail):
    if not ok:
        raise SystemExit("Build failed: " + detail)


def build(out):
    check(not out.exists(), "choose a new output directory")
    out.mkdir(parents=True)
    allowed = {line[2:] for line in (ROOT / ".gitignore").read_text().splitlines()
               if line.startswith("!/") and not line.endswith("/")}
    files = {"LICENSE", "SKILL.md", "SECURITY.md", "agents/openai.yaml", "evaluation/example.md"}
    files.update(name for name in allowed if name.startswith(("assets/", "references/", "scripts/")))
    for name in sorted(files | {"llms.txt"} | {"site/" + item for item in STATIC}):
        src = ROOT / name
        check(name in allowed and src.resolve() == src and src.is_relative_to(ROOT) and src.is_file(), name)
        dest = out / (src.name if name.startswith("site/") else name)
        dest.parent.mkdir(exist_ok=True, parents=True)
        data = src.read_bytes()
        if name.endswith(".csv"):
            check(len(data.splitlines()) == 1, "filled CSV template")
        dest.write_bytes(data)
    # Keep the archive byte-for-byte reproducible regardless of checkout timestamps.
    archive = out / "fast-ds.zip"
    with zipfile.ZipFile(archive, "w") as package:
        for name in sorted(files):
            info = zipfile.ZipInfo(name)
            info.external_attr = 0o100644 << 16
            package.writestr(info, (out / name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    front = (out / "SKILL.md").read_text().split("---", 2)[1].splitlines()
    fields = dict(line.split(": ", 1) for line in front if ": " in line)
    check(fields.get("name") == "fast-ds" and 0 < len(fields["description"]) <= 1024, "skill metadata")
    digest = "sha256:" + hashlib.sha256(archive.read_bytes()).hexdigest()
    index = {"$schema": "https://schemas.agentskills.io/discovery/0.2.0/schema.json",
             "skills": [{"name": fields["name"], "description": fields["description"],
                         "type": "archive", "url": BASE + archive.name, "digest": digest}]}
    target = out / ".well-known/agent-skills/index.json"
    target.parent.mkdir(parents=True)
    target.write_text(json.dumps(index, indent=2) + "\n")
    sitemap = ElementTree.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    ElementTree.SubElement(ElementTree.SubElement(sitemap, "url"), "loc").text = BASE
    ElementTree.ElementTree(sitemap).write(out / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    with zipfile.ZipFile(archive) as package:
        check(set(package.namelist()) == files and package.testzip() is None, "skill archive")
    for name in [*files, "llms.txt"]:
        if not name.endswith((".md", ".txt")):
            continue
        for href in re.findall(r"\]\(([^)]+)\)", (out / name).read_text()):
            if href.startswith(BASE):
                check((out / href[len(BASE):]).exists(), "broken index link " + href)
            elif not href.startswith(("https://", "#")):
                resolved = (out / name).parent.joinpath(href).resolve()
                check(resolved.is_relative_to(out) and resolved.is_file(), "broken skill link " + href)
    html = (out / "index.html").read_text()
    for link in re.findall(r'(?:href|src)="([^"]+)"', html):
        if link.startswith("#"):
            check(f'id="{link[1:]}"' in html, link)
        elif not link.startswith("https://"):
            check((out / link).is_file(), "missing site file " + link)
    check(f'rel="canonical" href="{BASE}"' in html, "canonical URL")
    print(f"Built the guide and {len(files)} skill files. {digest}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 -B site/build.py NEW_OUTPUT_DIRECTORY")
    build(Path(sys.argv[1]).resolve())
