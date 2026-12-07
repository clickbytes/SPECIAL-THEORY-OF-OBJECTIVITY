"""Assemble the repository's documents into one Markdown file for release.

Usage: python tools/build_document.py [--sha SHA] [--tests N] [--out build/objectivity.md]

The chapters are the repository's own files, in reading order. Nothing is rewritten except links:
a link to another chapter becomes a link inside the document, and a link to a file or folder of the
repository becomes a link to it on GitHub at the commit the document was built from.
"""
import argparse
import datetime
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_URL = "https://github.com/clickbytes/THEORY-OF-OBJECTIVITY"
CHAPTERS = [  # (file, anchor)
    ("README.md", "ch-readme"),
    ("TRANSLATION.md", "ch-translation"),
    ("DECISION-O5.md", "ch-decision-o5"),
    ("BRIDGES.md", "ch-bridges"),
    ("PLAN.md", "ch-plan"),
    ("REVIEW.md", "ch-review"),
]
LINK = re.compile(r"\]\(([^)\s]+)\)")


def _read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def _git_sha():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def rewrite_links(text, sha):
    anchors = {name: anchor for name, anchor in CHAPTERS}

    def fix(m):
        target = m.group(1)
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            return m.group(0)                                   # external link or in-page anchor
        path, _, frag = target.partition("#")
        if path in anchors:
            return "](#%s)" % (frag or anchors[path])
        kind = "tree" if path.endswith("/") else "blob"
        url = "%s/%s/%s/%s" % (REPO_URL, kind, sha, path.rstrip("/"))
        return "](%s%s)" % (url, "#" + frag if frag else "")

    return LINK.sub(fix, text)


def chapter(name, anchor, sha):
    text = rewrite_links(_read(name), sha)
    lines = text.split("\n")
    for i, line in enumerate(lines):                            # give the first heading a stable anchor
        if line.startswith("# "):
            lines[i] = "%s {#%s}" % (line, anchor)
            break
    else:
        raise ValueError("%s has no top-level heading" % name)
    return "\n".join(lines).strip() + "\n"


def build(sha=None, tests=None, date=None):
    sha = sha or _git_sha()
    date = date or datetime.date.today().isoformat()
    subtitle = "Built from commit %s on %s" % (sha[:7], date)
    if tests:
        subtitle += "; %s tests pass" % tests
    head = "---\ntitle: \"Objectivity: the General Theory of Objectivity\"\nsubtitle: \"%s\"\nauthor: \"Paweł Potępa (clickbytes)\"\ndate: \"%s\"\nlang: en\n---\n" % (subtitle, date)
    note = ("> This document is assembled automatically from the files of [the repository](%s/tree/%s). "
            "The proofs are the Python files linked in the text; they are run by the test suite before every release.\n"
            % (REPO_URL, sha))
    body = "\n\n".join(chapter(name, anchor, sha) for name, anchor in CHAPTERS)
    return head + "\n" + note + "\n" + body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sha")
    ap.add_argument("--tests")
    ap.add_argument("--out", default=os.path.join(ROOT, "build", "objectivity.md"))
    a = ap.parse_args()
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    doc = build(a.sha, a.tests)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print("wrote %s (%d lines)" % (a.out, doc.count("\n")))


if __name__ == "__main__":
    main()
