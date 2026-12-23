# -*- coding: utf-8 -*-
"""List every copy of the framework below the given folders and how old it is.

    python tools/copies.py <folder> [<folder> ...]
    python tools/copies.py <folder> --markdown      the same as a Markdown table

A copy is a folder that holds stagekit.js; this repository itself is left out.
For each one the tool reports its version, whether the files are those of the
current stagekit, how many decks load it, and whether somebody edited it: a
file whose content never was in this repository's history would be lost with
the next tools/sync.py. Copies below generated folders (dist, _site, ...) are
marked as such, because their build step renews them, not sync.py.

The tool only reads. It exits with 1 when a copy that is not generated is
behind, otherwise with 0.
"""
import argparse
import os
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stagekit_version import REPO, RUNTIME, repo_version, version_of  # noqa: E402
from sync import REF, same  # noqa: E402

SKIP = {"node_modules", "__pycache__", "export", "export-preview"}   # and every hidden folder
GENERATED = ("dist", "_site", "build", "public")
CODE = [n for n in RUNTIME if n.endswith((".js", ".css"))]


def walk(roots):
    """(copies, html files) below the roots, links not followed."""
    copies, pages = set(), set()
    for root in roots:
        for folder, dirs, files in os.walk(root):
            here = pathlib.Path(folder)
            if here.resolve() == REPO:
                dirs[:] = []
                continue
            dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]
            if "stagekit.js" in files:
                copies.add(here)
            pages.update(here / f for f in files if f.endswith(".html"))
    return sorted(copies), sorted(pages)


def loaded_by(pages):
    """folder of the framework copy -> number of decks that load it."""
    count = {}
    for page in pages:
        text = page.read_text(encoding="utf-8", errors="ignore")
        for m in REF.finditer(text):
            if m.group(3) == "stagekit.js" and "://" not in m.group(2):
                copy = os.path.normcase(os.path.abspath(page.parent / m.group(2)))
                count[copy] = count.get(copy, 0) + 1
                break
    return count


def edited(copy):
    """Files whose content was never committed here: changed in the copy itself."""
    out = []
    for name in CODE:
        file = copy / name
        if not file.is_file() or same(REPO / name, file):
            continue
        content = file.read_bytes().replace(b"\r\n", b"\n")
        blob = subprocess.run(["git", "hash-object", "--stdin"], input=content, cwd=REPO, capture_output=True).stdout.decode().strip()
        if subprocess.run(["git", "cat-file", "-e", blob], cwd=REPO, capture_output=True).returncode:
            out.append(name)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("roots", nargs="+", metavar="folder", help="Ordner, unter denen Kopien gesucht werden")
    ap.add_argument("--markdown", action="store_true", help="als Markdown-Tabelle ausgeben")
    a = ap.parse_args()
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")   # paths with umlauts survive a redirect into a file
    roots = [pathlib.Path(r).resolve() for r in a.roots]
    for r in roots:
        if not r.is_dir():
            raise SystemExit(f"kein Ordner: {r}")

    copies, pages = walk(roots)
    decks = loaded_by(pages)
    rows, behind = [], 0
    for copy in copies:
        stale = [n for n in RUNTIME if not same(REPO / n, copy / n)]
        generated = any(part in GENERATED for root in roots if root in copy.parents for part in copy.relative_to(root).parts)
        state = "aktuell" if not stale else "erzeugt, veraltet" if generated else "veraltet"
        behind += bool(stale) and not generated
        own = edited(copy)
        rows.append((str(copy), version_of(copy) or "vor 0.1.0", state,
                     decks.get(os.path.normcase(str(copy)), 0), ", ".join(own) or "–"))

    print(f"stagekit {repo_version()}: {len(rows)} Kopien, {behind} veraltet (ohne erzeugte)")
    head = ("Kopie", "Version", "Stand", "Decks", "nicht aus dem Repository")
    if a.markdown:
        print("\n| " + " | ".join(head) + " |\n|---|---|---|---:|---|")
        for row in rows:
            print("| " + " | ".join(map(str, row)) + " |")
    else:
        for path, version, state, n, own in rows:
            print(f"  {version:<10} {state:<18} {n:>3} Decks  {path}" + (f"\n{'':33}verändert: {own}" if own != "–" else ""))
    return 1 if behind else 0


if __name__ == "__main__":
    sys.exit(main())
