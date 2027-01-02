#!/usr/bin/env python3
"""Check a project's docs against convention.md. Exits 1 if there are errors; never writes."""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

SKELETON = ["README.md", "CONTRIBUTING.md", "docs/README.md", "docs/usage/README.md", "docs/reference/README.md",
            "docs/internals/README.md", "docs/internals/adrs/README.md", "docs/assets"]
IN_DOCS = {"README.md", "usage", "reference", "internals", "assets", "html"}
ADRS = "docs/internals/adrs/"
LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+[\"'][^)]*)?\)|<(?:img|a)\s[^>]*?(?:src|href)=[\"']([^\"']+)")
LOADS = re.compile(r"<(?:script|img|iframe|video|audio|source|embed)\b[^>]*?\ssrc=[\"']?(?!data:)([^\"'\s>]+)"
                   r"|<link\b(?=[^>]*stylesheet)[^>]*?\shref=[\"']?(?!data:)([^\"'\s>]+)"
                   r"|url\(\s*[\"']?(?!data:|#)([^\"')\s]+)|@import\s+[\"']([^\"']+)", re.I)

errors, warnings = [], []


def without_fences(text):
    return re.sub(r"^( *)(`{3,}|~{3,}).*?^ *\2[`~]*[ \t]*$", "", text, flags=re.M | re.S)


def prose_words(text):
    text = re.sub(r"<!--.*?-->", "", without_fences(text), flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    lines = [l for l in text.splitlines() if not l.lstrip().startswith("|")]
    return sum(1 for word in " ".join(lines).split() if re.search(r"\w", word))


def limit(path, text):
    if path == "CONTRIBUTING.md":
        return 500
    if path == "README.md":
        return 300
    if path == "docs/README.md" or path == ADRS + "README.md":
        return None
    if path.endswith("/README.md"):
        return 100
    if path.startswith(ADRS):
        return None if "Superseded" in text else 500
    return 300 if path.startswith("docs/reference/") else 1000


def anchors(text):
    found = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", without_fences(text), re.M):
        heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        slug = base = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        n = 0
        while slug in found:
            n += 1
            slug = f"{base}-{n}"
        found.add(slug)
    return found | set(re.findall(r"<a\s+(?:id|name)=[\"']([^\"']+)", text))


def committed_at(root, path):
    run = subprocess.run(["git", "-C", root, "log", "-1", "--format=%ct", "--", path], capture_output=True, text=True)
    return int(run.stdout) if run.stdout.strip() else 0


def main(root):
    docs = root / "docs"
    for path in SKELETON:
        if not (root / path).exists():
            errors.append(f"{path}: missing from the skeleton")
    if not docs.is_dir():
        return
    for entry in sorted(docs.iterdir()):
        if entry.name not in IN_DOCS and not entry.name.startswith("."):
            errors.append(f"docs/{entry.name}: does not belong directly in docs/")

    files = [root / "README.md", root / "CONTRIBUTING.md", *sorted(docs.rglob("*.md"))]
    pages = {f.relative_to(root).as_posix(): f.read_text(encoding="utf-8") for f in files if f.is_file()}
    html_pages = {f.relative_to(root).as_posix(): f.read_text(encoding="utf-8") for f in sorted(docs.glob("html/**/*.html"))}
    links = {}

    for path, text in pages.items():
        words, most = prose_words(text), limit(path, text)
        if most and words > most:
            warnings.append(f"{path}: {words} words of prose, limit {most}")
        links[path] = []
        body = re.sub(r"(`+).+?\1", "", without_fences(text))
        for target in (a or b for a, b in LINK.findall(body)):
            if re.match(r"[a-z][a-z0-9+.-]*:|//", target, re.I):
                continue
            name, _, anchor = unquote(target).partition("#")
            file = ((root / path).parent / name).resolve() if name else (root / path).resolve()
            if not file.exists():
                errors.append(f"{path}: broken link {target}")
                continue
            if file.is_relative_to(root):
                links[path].append(file.relative_to(root).as_posix())
            if anchor and file.suffix == ".md" and anchor not in anchors(file.read_text(encoding="utf-8")):
                errors.append(f"{path}: no heading for {target}")

    mapped = links.get("docs/README.md", [])
    for path in [*pages, *html_pages]:
        if path.startswith("docs/") and not path.endswith("README.md") and not path.startswith(ADRS):
            rows = mapped.count(path)
            if rows != 1:
                problem = f"has {rows} rows in" if rows else "missing from"
                errors.append(f"{path}: {problem} the coverage map, docs/README.md")
        twin = path.replace("docs/internals/", "docs/usage/", 1)
        if twin != path and twin in pages and not path.endswith("README.md"):
            errors.append(f"{path}: same subject as {twin}; merge them into one page")

    everything = "\n".join([*pages.values(), *html_pages.values()])
    assets = [f for f in sorted(docs.glob("assets/**/*")) if f.is_file() and not f.name.startswith(".")]
    used = {f.stem for f in assets if f.name in everything}
    # A site generator's own files (logo, CSS) are referenced from its config instead of a page.
    config = "\n".join(f.read_text(encoding="utf-8") for f in root.glob("*.y*ml")) + "\n".join(
        f.read_text(encoding="utf-8") for f in root.glob("*.toml"))
    for file in assets:
        if file.stem not in used and file.name not in config:
            errors.append(f"{file.relative_to(root).as_posix()}: unused by any page")

    listed = links.get(ADRS + "README.md", [])
    records = [p for p in pages if p.startswith(ADRS) and not p.endswith("README.md")]
    for number, path in enumerate(records, 1):
        if not path.startswith(f"{ADRS}{number:04d}-"):
            errors.append(f"{path}: expected {number:04d}; numbers must run without gaps or repeats")
        if path not in listed:
            errors.append(f"{path}: not listed in adrs/README.md")
        if "**Status**" not in pages[path]:
            errors.append(f"{path}: no Status line")

    for path, html in html_pages.items():
        for match in LOADS.finditer(html):
            errors.append(f"{path}: loads {next(filter(None, match.groups()))}; put it inside the file")
        for left in re.findall(r"\{\{.*?\}\}", html):
            errors.append(f"{path}: template text left in: {left}")
        ids = set(re.findall(r"\bid=[\"']([^\"']+)", html))
        for anchor in re.findall(r"href=[\"']#([^\"']+)", html):
            if anchor not in ids:
                errors.append(f"{path}: no element with id {anchor}")
        meta = re.search(r"<meta\s+name=[\"']docs-sources[\"']\s+content=[\"']([^\"']+)", html)
        if not meta:
            errors.append(f"{path}: no docs-sources meta tag naming the files it was made from")
            continue
        for source in meta[1].split():
            if not (root / source).is_file():
                errors.append(f"{path}: source {source} does not exist")
            elif committed_at(root, source) > committed_at(root, path) > 0:
                warnings.append(f"{path}: {source} changed after it; check it is still true")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve())
    for line in errors:
        print(f"ERROR {line}")
    for line in warnings:
        print(f"WARN  {line}")
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    sys.exit(bool(errors))
