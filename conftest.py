"""Test wiring: `pytest` checks the solutions, `pytest --mine` checks your attempt."""
import importlib.util

import pytest


def load(path):
    spec = importlib.util.spec_from_file_location(f"{path.parent.name}_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pytest_addoption(parser):
    parser.addoption(
        "--mine",
        action="store_true",
        help="test starter.py (your attempt) instead of solution.py",
    )


@pytest.fixture
def mine(request):
    name = "starter.py" if request.config.getoption("--mine") else "solution.py"
    return load(request.path.parent / name)


@pytest.fixture
def reference(request):
    return load(request.path.parent / "solution.py")
