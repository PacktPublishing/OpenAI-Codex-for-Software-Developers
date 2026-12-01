# Chapter 3 solutions

These three runnable examples include the completed `in_review` change. Compare them with your work after you finish the corresponding exercise.

| Example | What to inspect |
| --- | --- |
| [Foundations](foundations/) | The status list in [app/services.py](foundations/app/services.py) and the two new [behavioral tests](foundations/tests/test_in_review.py). |
| [Repository orientation](repository-orientation/) | The example [repository map](repository-orientation/REPOSITORY_MAP.md) traces a status change through a save and reload. |
| [Feature planning](planning-tests/) | The example [feature plan](planning-tests/FEATURE_PLAN.md) specifies owner filtering and its future tests. Chapter 4 covers writing those tests and implementing the filter. |

## Run an example

Complete the [repository setup](../../SETUP.md#install-the-book-dependencies) once. From the repository root, enter `solutions/chapter-03/foundations` or one of the other two project folders. Run these commands from inside the selected folder.

```text
python -m pytest -q
python -m ruff check .
```

On Windows without virtual environment activation, use `..\..\..\.venv\Scripts\python.exe` in place of `python`. Each project has seven passing tests. The new tests verify that `in_review` survives a database reload and that the board can save, display, count, and filter it. The original unknown-status test still runs.

To see the board, follow the [application launch instructions](../../SETUP.md#open-the-task-board) from the selected solution folder, using the interpreter path above. Initialize the sample database only on first use, since `init-db` replaces the existing local sample data.
