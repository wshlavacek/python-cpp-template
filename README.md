# python-cpp-template

A Python-first project scaffold for reproducible development with optional C++ components.

When you create a new repo from this template, run the bootstrap step once so the project
metadata matches the new repo.

## Quick start

Create a new repo from this template, then initialize it from the repo root:

```bash
python3 scripts/init_template.py
```

The bootstrap script defaults to the current directory name. You can also override either name:

```bash
python3 scripts/init_template.py \
  --repo-name my-new-repo \
  --python-package my_new_repo
```

After initialization:

```bash
uv python install 3.12
uv python pin 3.12
direnv allow
uv sync --group dev
uv run pre-commit install --hook-type pre-commit --hook-type pre-push
```

## What the bootstrap script changes

`scripts/init_template.py` rewrites the template's default project names in:

- `pyproject.toml`
- `uv.lock`
- `CMakeLists.txt`
- `README.md`
- `.clinerules`

It also renames the package directory under `src/`.

## Repository structure

```text
python-cpp-template/
├── src/
│   └── python_cpp_template/
│       └── __init__.py
├── tests/
│   └── test_smoke.py
├── cpp/
│   └── example.cpp
├── scripts/
│   └── init_template.py
├── skills/
│   └── build_skill/
│       └── skill.md
├── .envrc
├── .pre-commit-config.yaml
├── .clang-format
├── .gitignore
├── pyproject.toml
├── CMakeLists.txt
├── CMakePresets.json
└── README.md
```

Python source follows the `src/` layout, which avoids accidental imports from the working
directory.

## Core tooling

| Tool | Purpose |
| ----- | ------- |
| `uv` | Python version management, dependency management, and virtual environments |
| `direnv` | Automatic project environment activation |
| `ruff` | Python linting and formatting |
| `mypy` | Optional static typing |
| `pytest` | Testing |
| `pre-commit` | Automated repo checks before commits |
| `CMake + Ninja` | C++ build system |
| `clang-format` | C++ formatting |
| `ccache` | Faster C++ rebuilds when installed |

## Installing system dependencies

### macOS

```bash
brew install git cmake ninja ccache direnv uv clang-format llvm
```

### Linux (Ubuntu example)

```bash
sudo apt update
sudo apt install -y git cmake ninja-build ccache direnv clang-format clang-tidy
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows

Use WSL2 and follow the Linux instructions.

## Dependency groups

Install runtime dependencies:

```bash
uv sync
```

Install development tools:

```bash
uv sync --group dev
```

Install notebook tools:

```bash
uv sync --group notebook
```

Install everything:

```bash
uv sync --group dev --group notebook
```

## Everyday commands

Run Ruff:

```bash
uv run ruff check .
uv run ruff format .
```

Run type checking:

```bash
uv run mypy src
```

Run tests:

```bash
uv run pytest
```

Configure and build the C++ example:

```bash
cmake --preset debug
cmake --build --preset debug
```

Run pre-commit manually:

```bash
uv run pre-commit run --all-files
```

Launch JupyterLab:

```bash
uv run jupyter lab
```

Register the repo environment as a kernel:

```bash
uv run python -m ipykernel install --user \
  --name python-cpp-template \
  --display-name "Python (python-cpp-template)"
```

## Skills

This template includes a lightweight `skills/` area for reusable workflows, procedures, and
project-specific playbooks. The bundled `skills/build_skill/skill.md` file is a starter example
for documenting new skills.

## Optional Python/C++ bindings

If you later decide to expose C++ code to Python, replace the build backend in `pyproject.toml`
with a binding-friendly setup such as `scikit-build-core` plus `pybind11`.

## Using this as a GitHub template

If you publish this repo to GitHub, mark it as a template repository and create new repos from
it. The bootstrap step still matters because GitHub copies files, but it does not rewrite your
package name or project metadata for you.
