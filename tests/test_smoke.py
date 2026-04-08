from __future__ import annotations

import importlib
import tomllib
from pathlib import Path


def project_package_name() -> str:
    pyproject_path = Path(__file__).resolve().parents[1] / "pyproject.toml"
    pyproject = tomllib.loads(pyproject_path.read_text())
    return pyproject["project"]["name"].replace("-", "_")


def test_project_package_imports() -> None:
    importlib.import_module(project_package_name())
