"""Check local documentation links and the Phase 0 requirement register."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)
STATUSES = {"completed", "verified", "proposed", "blocked", "owner_approval_pending"}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def anchors(path):
    found = set()
    for heading in HEADING.findall(path.read_text()):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        anchor = slug
        suffix = 1
        while anchor in found:
            anchor = f"{slug}-{suffix}"
            suffix += 1
        found.add(anchor)
    return found


def tracked_markdown():
    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
    ).decode().split("\0")
    return sorted({ROOT / name for name in files if name.endswith(".md") and (ROOT / name).is_file()})


def check_links(paths):
    link_count = 0
    for path in paths:
        content = re.sub(r"^```.*?^```[^\n]*", "", path.read_text(), flags=re.MULTILINE | re.DOTALL)
        for href in LINK.findall(content):
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            require(target.is_relative_to(ROOT) and target.exists(), f"{path.relative_to(ROOT)}: broken {href}")
            if url.fragment and target.suffix == ".md":
                require(unquote(url.fragment) in anchors(target), f"{path.relative_to(ROOT)}: missing anchor {href}")
            link_count += 1
    return link_count


def check_matrix():
    matrix = json.loads((ROOT / "docs/phase-0/matrix.json").read_text())
    require(re.fullmatch(r"[0-9a-f]{40}", matrix["starting_commit"]), "Invalid starting commit")
    rows = matrix["requirements"]
    require([row["id"] for row in rows] == list(range(1, 25)), "Expected requirements 1–24 once each")
    gates = matrix["gates"]
    names = [row["gate"] for row in gates]
    require(names and len(set(names)) == len(names), "Missing or duplicate acceptance gate")
    for row in rows + gates:
        label = row.get("title") or row.get("gate")
        require(row["status"] in STATUSES and label and row["evidence"], f"Incomplete matrix row: {label}")
        for name in row["evidence"]:
            path = (ROOT / name).resolve()
            require(path.is_relative_to(ROOT) and path.is_file(), f"Missing evidence: {name}")
    return len(rows), len(gates)


if __name__ == "__main__":
    paths = tracked_markdown()
    print(f"Local references: {check_links(paths)} links across {len(paths)} Markdown files")
    requirements, gates = check_matrix()
    print(f"Acceptance matrix: {requirements} numbered requirements and {gates} acceptance gates")
