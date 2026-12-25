"""Every row of a Markdown table has as many cells as its header: a bare | in |K_q| cuts the row in the built document."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")


def cells(line):
    return len(re.split(r"(?<!\\)\|", line.strip().removeprefix("|").removesuffix("|")))


def broken_rows(text):
    lines, bad, i, fence = text.split("\n"), [], 1, False
    while i < len(lines):
        if lines[i].lstrip().startswith("```"):
            fence = not fence
        if not fence and "|" in lines[i] and "|" in lines[i - 1] and RULE.match(lines[i]):
            n = cells(lines[i - 1])
            while i < len(lines) and lines[i].strip().startswith("|"):
                if cells(lines[i]) != n:
                    bad.append(i + 1)
                i += 1
        i += 1
    return bad


def test_a_bare_bar_is_found():
    assert broken_rows("| a | b |\n|---|---|\n| 1 | of |K_q| |") == [3]
    assert broken_rows("| a | b |\n|---|---|\n| 1 | of \\|K_q\\| |") == []


def test_no_table_row_is_cut():
    files = [ROOT / "README.md", ROOT / "CONTRIBUTORS.md", *sorted((ROOT / "docs").glob("*.md"))]
    bad = {f.name: rows for f in files if (rows := broken_rows(f.read_text(encoding="utf-8")))}
    assert not bad, bad
