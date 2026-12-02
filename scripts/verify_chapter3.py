"""Check the shipped Chapter 3 starters and solutions from a fresh checkout."""

import re
import subprocess

from bootstrap import ROOT, VENV_PYTHON

VENV_PYTEST = VENV_PYTHON.with_name("pytest" + VENV_PYTHON.suffix)
STAGES = ("Foundations-start", "Repository-Orientation-start", "Planning-Tests-start")
SOLUTIONS = (
    "solutions/chapter-03/foundations",
    "solutions/chapter-03/repository-orientation",
    "solutions/chapter-03/planning-tests",
)
REQUIRED = (
    "Planning-Tests-start/REPOSITORY_MAP.md",
    ".agents/skills/add-task-status/SKILL.md",
    ".agents/skills/orient-repository-with-codex/SKILL.md",
    ".agents/skills/turn-story-into-tested-plan/SKILL.md",
    ".agents/skills/verify-change/SKILL.md",
    ".codex/agents/change_reviewer.toml",
    "solutions/chapter-03/README.md",
    "solutions/chapter-03/repository-orientation/REPOSITORY_MAP.md",
    "solutions/chapter-03/planning-tests/FEATURE_PLAN.md",
)
READER_OUTPUTS = (
    "Repository-Orientation-start/REPOSITORY_MAP.md",
    "Planning-Tests-start/FEATURE_PLAN.md",
    "Planning-Tests-start/tests/test_owner_filter.py",
)


def check_project(project: str, expected_tests: int) -> None:
    print(f"\n{project}", flush=True)
    folder = ROOT / project
    if not folder.is_dir():
        raise SystemExit(f"Chapter 3 project folder is missing: {project}")
    tests = subprocess.run(
        [str(VENV_PYTEST), "-q", "--color=no"],
        cwd=folder,
        capture_output=True,
        text=True,
        check=False,
    )
    print(tests.stdout, end="", flush=True)
    if tests.stderr:
        print(tests.stderr, end="", flush=True)
    if tests.returncode or not re.search(rf"(?m)^{expected_tests} passed in ", tests.stdout):
        raise SystemExit(f"{project} must have exactly {expected_tests} passing tests.")
    lint = subprocess.run([str(VENV_PYTHON), "-m", "ruff", "check", "."], cwd=folder, check=False)
    if lint.returncode:
        raise SystemExit(f"Ruff reported a problem in {project}.")


def main() -> None:
    if not VENV_PYTHON.is_file() or not VENV_PYTEST.is_file():
        raise SystemExit("Run scripts/bootstrap.py with Python 3.12 before verifying.")
    for item in REQUIRED:
        if not (ROOT / item).is_file():
            raise SystemExit(f"Required Chapter 3 file is missing: {item}")
    for item in READER_OUTPUTS:
        if (ROOT / item).exists():
            raise SystemExit(f"Use a fresh checkout. This reader output already exists: {item}")

    for stage in STAGES:
        check_project(stage, expected_tests=5)
    for solution in SOLUTIONS:
        check_project(solution, expected_tests=7)

    print("\nChapter 3 verification passed.")


if __name__ == "__main__":
    main()
