"""Assemble the repository's documents into one Markdown file for release.

Usage: python tools/build_document.py [--sha SHA] [--tests N] [--out build/objectivity.md] [--images svg|pdf|url]

The chapters are the files of docs/, in reading order. Nothing is rewritten except links: a link to
another chapter becomes a link inside the document, and a link to a file or folder of the repository
becomes a link to it on GitHub at the commit the document was built from.
"""
import argparse
import datetime
import os
import posixpath
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_URL = "https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY"
CHAPTERS = [  # (file, anchor), in reading order; docs/README.md lists the same order for readers on GitHub
    ("docs/summary.md", "ch-summary"),
    ("docs/theory.md", "ch-theory"),
    ("docs/what-would-refute.md", "ch-refute"),
    ("docs/correspondence.md", "ch-correspondence"),
    ("docs/theory-space.md", "ch-theory-space"),
    ("docs/decision-o5.md", "ch-decision-o5"),
    ("docs/bridges.md", "ch-bridges"),
    ("docs/plan.md", "ch-plan"),
    ("docs/review.md", "ch-review"),
]
LINK = re.compile(r"(!?\[(?:[^\[\]]|\[[^\]]*\])*\])\(([^)\s]+)\)")   # [text](target) or ![alt](target)
IMAGES = ("svg", "pdf", "url")
SEPARATOR = re.compile(r"^\s*\|(\s*:?-+:?\s*\|)+\s*$")


def _cells(row):
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip())[1:-1]]


def weight_tables(text, total=100, floor=9):
    """Give each pipe table relative column widths from its content (pandoc reads them from the dashes of
    the separator row), so that a short Id column does not take as much room as a long statement."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if not SEPARATOR.match(line) or i == 0 or not lines[i - 1].lstrip().startswith("|"):
            continue
        rows = [lines[i - 1]]
        j = i + 1
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            rows.append(lines[j])
            j += 1
        n = len(_cells(line))
        lengths = [0.0] * n
        for r in rows:
            for k, c in enumerate(_cells(r)[:n]):
                lengths[k] += min(len(c), 400)
        s = sum(lengths) or 1.0
        widths = [max(floor, round(total * x / s)) for x in lengths]
        aligns = [(c.startswith(":"), c.endswith(":")) for c in _cells(line)]
        parts = [(":" if a[0] else "") + "-" * w + (":" if a[1] else "") for w, a in zip(widths, aligns)]
        indent = line[: len(line) - len(line.lstrip())]
        lines[i] = indent + "|" + "|".join(parts) + "|"
    return "\n".join(lines)


def _read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def _git_sha():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def resolve(name, target):
    """The repository path a relative link in the file `name` points to, as GitHub resolves it."""
    path = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))
    if path.startswith(".."):
        raise ValueError("%s links outside the repository: %s" % (name, target))
    return "" if path == "." else path


def image_target(path, sha, images):
    """Where a figure points in each build: a local SVG (HTML), a local PDF by absolute path (LaTeX runs in
    build/), or the committed SVG on GitHub at the build commit (the released Markdown)."""
    if images == "svg":
        return path
    if images == "pdf":
        return os.path.join(ROOT, posixpath.splitext(path)[0] + ".pdf").replace(os.sep, "/")
    return "https://raw.githubusercontent.com/%s/%s/%s" % (REPO_URL.split("github.com/")[1], sha, path)


def rewrite_links(text, sha, name="README.md", images="url"):
    anchors = {chapter_name: anchor for chapter_name, anchor in CHAPTERS}

    def fix(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            return m.group(0)                                   # external link or in-page anchor
        rel, _, frag = target.partition("#")
        path = resolve(name, rel)
        if label.startswith("!"):
            return "%s(%s)" % (label, image_target(path, sha, images))
        if path in anchors:
            return "%s(#%s)" % (label, frag or anchors[path])
        kind = "tree" if rel.endswith("/") or not posixpath.splitext(path)[1] else "blob"
        url = "%s/%s/%s/%s" % (REPO_URL, kind, sha, path)
        return "%s(%s%s)" % (label, url, "#" + frag if frag else "")

    return LINK.sub(fix, text)


def chapter(name, anchor, sha, images="url"):
    text = weight_tables(rewrite_links(_read(name), sha, name, images))
    lines = text.split("\n")
    for i, line in enumerate(lines):                            # give the first heading a stable anchor
        if line.startswith("# "):
            lines[i] = "%s {#%s}" % (line, anchor)
            break
    else:
        raise ValueError("%s has no top-level heading" % name)
    return "\n".join(lines).strip() + "\n"


def build(sha=None, tests=None, date=None, images="url"):
    assert images in IMAGES, images
    sha = sha or _git_sha()
    date = date or datetime.date.today().isoformat()
    subtitle = "Built from commit %s on %s" % (sha[:7], date)
    if tests:
        subtitle += "; %s tests pass" % tests
    head = "---\ntitle: \"Objectivity: the Special Theory of Objectivity\"\nsubtitle: \"%s\"\nauthor: \"Paweł Potępa (clickbytes)\"\ndate: \"%s\"\nlang: en\n---\n" % (subtitle, date)
    note = ("> This document is assembled automatically from the files of [the repository](%s/tree/%s). "
            "The proofs are the Python files linked in the text; they are run by the test suite before every release.\n"
            % (REPO_URL, sha))
    body = "\n\n".join(chapter(name, anchor, sha, images) for name, anchor in CHAPTERS)
    return head + "\n" + note + "\n" + body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sha")
    ap.add_argument("--tests")
    ap.add_argument("--out", default=os.path.join(ROOT, "build", "objectivity.md"))
    ap.add_argument("--images", choices=IMAGES, default="url",
                    help="figures as local SVG (for HTML), local PDF (for LaTeX) or GitHub URLs (released Markdown)")
    a = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    doc = build(a.sha, a.tests, images=a.images)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print("wrote %s (%d lines)" % (a.out, doc.count("\n")))


if __name__ == "__main__":
    main()
