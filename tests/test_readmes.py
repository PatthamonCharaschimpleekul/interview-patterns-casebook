"""The lessons quote the code. These tests keep the quotes true and the links alive."""
import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = sorted(p for p in (ROOT / "chapters").iterdir() if (p / "solution.py").exists())
PAGES = [ROOT / "README.md", *(chapter / "README.md" for chapter in CHAPTERS)]


def definitions(path):
    source = path.read_text(encoding="utf-8")
    return {
        node.name: ast.get_source_segment(source, node)
        for node in ast.parse(source).body
        if isinstance(node, (ast.FunctionDef, ast.ClassDef))
    }


@pytest.mark.parametrize("chapter", CHAPTERS, ids=lambda p: p.name)
def test_every_solution_is_quoted_exactly(chapter):
    readme = (chapter / "README.md").read_text(encoding="utf-8")
    for name, source in definitions(chapter / "solution.py").items():
        assert f"```python\n{source}\n```" in readme, f"{name} is missing or out of date"


@pytest.mark.parametrize("chapter", CHAPTERS, ids=lambda p: p.name)
def test_starter_offers_the_same_exercises(chapter):
    helpers = {"brute_force"}
    assert set(definitions(chapter / "starter.py")) == set(definitions(chapter / "solution.py")) - helpers


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.parent.name)
def test_relative_links_resolve(page):
    for target in re.findall(r"\]\((?!https?://|#)([^)#]+)", page.read_text(encoding="utf-8")):
        assert (page.parent / target).exists(), target
