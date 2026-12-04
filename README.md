# OpenAI Codex for Software Developers

This is the companion repository for *OpenAI Codex for Software Developers*. You’ll use Codex to inspect, change, and verify the Team Task Triage Board, a small Flask and SQLite application.

## Chapters 1 and 2

Chapter 1 introduces the board and the task contract you’ll use to add a status. Chapter 2 shows how to guide an agent through that work. You can read both chapters and browse these examples on GitHub. Setup and hands-on changes begin in Chapter 3.

| Chapter 2 example | Where to look |
| --- | --- |
| Standing project guidance | [AGENTS.md](AGENTS.md) defines the activity boundaries and when Codex should pause for your approval. |
| Reusable verification skill | [verify-change](.agents/skills/verify-change/SKILL.md) gathers tests, lint, and Git evidence for a change you’ve already made. |
| Meeting-notes skill | [meeting-notes-summarizer](.agents/skills/meeting-notes-summarizer/SKILL.md) separates decisions, commitments, risks, and open questions. Try it with the [fictional meeting transcript](.agents/skills/meeting-notes-summarizer/examples/sample-client-onboarding-meeting-transcript.md). |
| Specialist reviewer | [change_reviewer.toml](.codex/agents/change_reviewer.toml) defines the `change_reviewer` role. After making a change, you can ask Codex to use it to review the diff in your active folder and report findings without editing files. |

To try Chapter 2’s investigation prompt in an existing Codex workspace, open the repository root and specify `Foundations-start` as the stage. Ask for the smallest proposed change to support `in_review`, the source and tests that justify it, and any open questions. Ask Codex to inspect only, to report a blocker after three focused attempts if it cannot find the relevant code, and to wait for your decision.

## Start Chapter 3

Follow [Setup](SETUP.md) to install the Python packages, open the task board, and check the starting tests. Keep the repository root open in your editor and Codex. Run exercise commands from the active folder in the same terminal. Each starter folder has its own copy of the application. Switch folders when the activity changes and keep your work in the previous folder. [Starter folder diagram](docs/figures/figure-3-1-companion-directory-structure.png)

| Activity | Starting folder | Checkpoint |
| --- | --- | --- |
| Establish a baseline and add a status | [Foundations-start](Foundations-start/) | The board saves `in_review` across a reload, the existing unknown-status test still passes, and the full tests and Ruff pass. |
| Map the application | [Repository-Orientation-start](Repository-Orientation-start/) | Your reviewed `REPOSITORY_MAP.md` traces a status update with source references. The five starting tests still pass. |
| Plan owner filtering | [Planning-Tests-start](Planning-Tests-start/) | Your reviewed `FEATURE_PLAN.md` maps the agreed behaviors to tests. The five starting tests still pass. |

### Establish a baseline and add a status

Setup leaves your terminal in `Foundations-start` with five passing tests. Use the chapter prompt or the [`$add-task-status` skill](.agents/skills/add-task-status/SKILL.md).

1. Review and approve the proposed change and checks before Codex edits any file.
2. Ask Codex to write a focused behavior test and stop when it fails because `in_review` is unsupported. Review the failure and approve implementation separately.
3. Check that the same test passes and the existing unknown-status test still passes. Run the full suite and Ruff, then review the diff.
4. Restart Flask using only the run command. Save `in_review` on a task and reload the page to confirm the status stays saved. [Board commands](SETUP.md#open-the-task-board)

### Map the application

From `Foundations-start`, switch folders.

```text
cd ../Repository-Orientation-start
```

Check that the five starting tests pass. Use [`$orient-repository-with-codex`](.agents/skills/orient-repository-with-codex/SKILL.md) or the full orientation prompt in the chapter. Review the draft in chat, then ask Codex to save it as `REPOSITORY_MAP.md` in this folder. Open the new file directly to review it.

### Plan owner filtering

From `Repository-Orientation-start`, switch folders.

```text
cd ../Planning-Tests-start
```

Check that the five starting tests pass. Use the [supplied repository map](Planning-Tests-start/REPOSITORY_MAP.md) for this activity. Use [`$turn-story-into-tested-plan`](.agents/skills/turn-story-into-tested-plan/SKILL.md) or the full planning prompt in the chapter. Decide how the owner is chosen and how missing, empty, and unmatched values should behave. Review the plan in chat, then ask Codex to save only `FEATURE_PLAN.md` in this folder. Keep that file and folder for Chapter 4, where you’ll write the owner-filter tests.

### Check your work

From the active folder, run these commands with the book’s virtual environment [active](SETUP.md#install-the-book-dependencies). If you’re using the Windows commands without activation, replace `python` with `..\.venv\Scripts\python.exe`.

```text
python -m pytest -q
python -m ruff check .
git status --short
git diff -- .
git diff --staged -- .
```

Run the focused test before the full suite when you change behavior. Compare Git status with the starting status to spot new files or unexpected changes elsewhere in the repository. Open untracked exercise files directly to review their contents. After Codex finishes the approved change, you can ask it to gather this evidence with `$verify-change`.

## Chapter 3 solutions

After completing the exercises, compare your work with the [runnable Chapter 3 solutions](solutions/chapter-03/).

## Chapter 4 — Design and implement owner filtering

Write the two service tests in `Planning-Tests-start`, then switch to the supplied `Implementation-start` checkpoint for the service change and the completed filter. [Chapter 4 activities](docs/chapter-04.md)

## Chapter 5 — Debug, extend, review, and refactor

Use `Debugging-Extension-start` for Labs 6 and 7, then switch to `Review-Refactor-start` for Labs 8 and 9. Each folder supplies the baseline for its pair of labs. [Chapter 5 activities and completed example](docs/chapter-05.md)
