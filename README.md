# OpenAI Codex for Software Developers

This is the book companion for the Team Task Triage Board, a small Flask and SQLite application you’ll use to practice working with Codex.

## Start Chapter 3

Follow [Setup](SETUP.md) to install the Python packages, open the task board, and check the starting tests. Keep the repository root open in your editor and Codex. Run exercise commands from the active folder in the same terminal.

| Activity | Starting folder | Checkpoint |
| --- | --- | --- |
| Establish a baseline and add a status | [Foundations-start](Foundations-start/) | The board saves `in_review` across a reload, the existing unknown-status test still passes, and the full tests and Ruff pass. |
| Map the application | [Repository-Orientation-start](Repository-Orientation-start/) | Your reviewed `REPOSITORY_MAP.md` traces a status update with source references. The five starting tests still pass. |
| Plan owner filtering | [Planning-Tests-start](Planning-Tests-start/) | Your reviewed `FEATURE_PLAN.md` maps the agreed behaviors to tests. The five starting tests still pass. |

### Establish a baseline and add a status

Setup leaves your terminal in `Foundations-start` with five passing tests. Use the chapter prompt to review a bounded plan. Ask Codex to stop after showing the new behavior test fail because `in_review` is unsupported. After you approve implementation, review the same test passing and run the full suite and Ruff. Restart Flask, save `in_review` on a task, and reload the page to confirm the status stays saved. See [starting the board](SETUP.md#open-the-task-board) for commands.

### Map the application

From `Foundations-start`, switch folders.

```text
cd ../Repository-Orientation-start
```

Use `$orient-repository-with-codex` or the full orientation prompt in the chapter. Review the draft and then save it as `REPOSITORY_MAP.md` in this folder. Open the new file directly to review it.

### Plan owner filtering

From `Repository-Orientation-start`, switch folders.

```text
cd ../Planning-Tests-start
```

Use the [supplied repository map](Planning-Tests-start/REPOSITORY_MAP.md) for this activity. Use `$turn-story-into-tested-plan` or the full planning prompt in the chapter. After review, save only `FEATURE_PLAN.md` in this folder. Keep that file and folder for Chapter 4, where you’ll write the owner-filter tests.

### Check your work

From the active folder, run these commands with the book’s virtual environment [active](SETUP.md#install-the-book-dependencies). If you’re using the Windows commands without activation, replace `python` with `..\.venv\Scripts\python.exe`.

```text
python -m pytest -q
python -m ruff check .
git status --short -- .
git diff -- .
```

Run the focused test before the full suite when you change behavior. Git status lists new files. Open those files directly to review their contents.

## Chapter 3 solutions

After completing the exercises, compare your work with the [runnable Chapter 3 solutions](solutions/chapter-03/).
