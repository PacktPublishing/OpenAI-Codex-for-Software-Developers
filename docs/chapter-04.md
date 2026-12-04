# Chapter 4 — Designing tests and implementing the feature

Complete the [repository setup](../SETUP.md#install-the-book-dependencies) and run commands from the named stage with the root `.venv` active. On Windows without activation, replace `python` with `..\.venv\Scripts\python.exe`.

## Lab 4 — Design intentional red tests

Continue in [Planning-Tests-start](../Planning-Tests-start/) with the approved `FEATURE_PLAN.md` from Chapter 3. If you are starting at this lab, use the [example plan](../solutions/chapter-03/planning-tests/FEATURE_PLAN.md) as your approved reference. Check the five baseline tests and Ruff before using [$design-intentional-red-tests](../.agents/skills/design-intentional-red-tests/SKILL.md).

After you have added the two approved owner tests, run these commands from `Planning-Tests-start`.

```text
python -m pytest -q tests/test_tasks.py
python -m pytest -q tests/test_owner_filter.py
python -m ruff check .
git status --short -- .
```

The existing tests should pass. Both new tests should fail because `list_tasks()` does not accept the `owner` argument. Check the test-only diff and stop at that result.

## Lab 5 — Implement owner filtering

From the repository root, enter [Implementation-start](../Implementation-start/). The stage contains the approved plan, map, and two failing owner tests. Repeat the baseline commands before requesting an implementation. Use [$implement-focused-slice](../.agents/skills/implement-focused-slice/SKILL.md) with the service-only prompt from the chapter. Expect the two focused tests and the five existing tests to pass after the service change.

Review `git diff -- app/services.py` before authorizing the route, filter form, owner choices, and remaining tests. When those changes are complete, run the focused tests, full suite, Ruff, and scoped diff.

```text
python -m pytest -q tests/test_owner_filter.py
python -m pytest -q
python -m ruff check .
git diff --check -- .
git diff -- .
```

For the browser check, [launch this stage](../SETUP.md#open-the-task-board) with a fresh sample database. Choose **Avery**, leave Status and Priority on **All**, and select **Apply**. Check the retained selection, the returned task cards, and the board-wide counts. Change Avery’s only `todo` task to `doing`, then apply **Avery** with **todo** to see the empty state and retained selections.

The [Chapter 5 starting checkpoint](../Debugging-Extension-start/) is the completed Chapter 4 example. Its [six feature tests](../Debugging-Extension-start/tests/test_owner_filter.py) cover B-01 through B-06 and run alongside the five original tests.
