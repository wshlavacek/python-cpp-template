#!/usr/bin/env python3
"""Initialize a fresh copy of the repository template."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TEMPLATE_REPO_NAME = "python-cpp-template"
TEMPLATE_PACKAGE_NAME = "python_cpp_template"
FILES_TO_REWRITE = (
    Path("README.md"),
    Path("pyproject.toml"),
    Path("CMakeLists.txt"),
    Path(".clinerules"),
    Path("uv.lock"),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=("Rewrite the template's default repo and package names for a new project.")
    )
    parser.add_argument(
        "--repo-name",
        help="Distribution/repository name to use. Defaults to the current directory name.",
    )
    parser.add_argument(
        "--python-package",
        help="Python package name to use. Defaults to a sanitized form of --repo-name.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show the planned changes without writing them.",
    )
    return parser.parse_args()


def derive_package_name(repo_name: str) -> str:
    normalized = repo_name.strip().lower()
    normalized = normalized.replace("-", "_").replace(" ", "_")
    normalized = re.sub(r"[^0-9a-zA-Z_]", "_", normalized)
    normalized = re.sub(r"_+", "_", normalized).strip("_")

    if not normalized:
        raise ValueError("could not derive a valid package name from the repo name")
    if not normalized.isidentifier():
        raise ValueError(f"derived package name {normalized!r} is not a valid Python identifier")
    return normalized


def initialize_template(root: Path, repo_name: str, package_name: str, dry_run: bool) -> list[str]:
    if not repo_name.strip():
        raise ValueError("repo name must not be empty")
    if "/" in repo_name or "\\" in repo_name:
        raise ValueError("repo name must not contain path separators")
    if not package_name.isidentifier():
        raise ValueError(f"python package name {package_name!r} is not a valid Python identifier")

    template_package_dir = root / "src" / TEMPLATE_PACKAGE_NAME
    target_package_dir = root / "src" / package_name

    if package_name != TEMPLATE_PACKAGE_NAME and not template_package_dir.exists():
        if target_package_dir.exists():
            raise FileExistsError(
                f"this repo already appears to be initialized for package {package_name!r}"
            )
        raise FileNotFoundError(f"expected template package directory at {template_package_dir}")
    if package_name != TEMPLATE_PACKAGE_NAME and target_package_dir.exists():
        raise FileExistsError(f"target package directory already exists: {target_package_dir}")

    changed_items: list[str] = []

    for relative_path in FILES_TO_REWRITE:
        path = root / relative_path
        if not path.exists():
            continue

        original_text = path.read_text()
        updated_text = original_text.replace(TEMPLATE_PACKAGE_NAME, package_name)
        updated_text = updated_text.replace(TEMPLATE_REPO_NAME, repo_name)

        if updated_text == original_text:
            continue

        changed_items.append(str(relative_path))
        if not dry_run:
            path.write_text(updated_text)

    if package_name != TEMPLATE_PACKAGE_NAME:
        changed_items.append(f"src/{TEMPLATE_PACKAGE_NAME} -> src/{package_name}")
        if not dry_run:
            template_package_dir.rename(target_package_dir)

    return changed_items


def main() -> int:
    args = parse_args()
    root = Path.cwd()
    repo_name = args.repo_name or root.name

    try:
        package_name = args.python_package or derive_package_name(repo_name)
        changed_items = initialize_template(root, repo_name, package_name, dry_run=args.dry_run)
    except (FileExistsError, FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    action = "Would update" if args.dry_run else "Updated"
    if changed_items:
        print(f"{action} the template for repo {repo_name!r} and package {package_name!r}:")
        for item in changed_items:
            print(f"- {item}")
    else:
        print("No template placeholders needed updating.")

    if args.dry_run:
        print("Dry run complete.")
        return 0

    print()
    print("Next steps:")
    print("- Run `uv sync --group dev` to refresh the environment.")
    print("- Run `uv run pytest` and `uv run pre-commit run --all-files`.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
