# Chapter 3 manuscript edits

Apply these edits to `B41594_03.docx` after the companion receives its final public URL. The companion contains the three Chapter 3 starters. Readers continue from their own approved plan when Chapter 4 is available.

## Technical requirements and setup

- In **Technical requirements**, replace the old repository URL with the new companion’s public URL. Update reference [1] to link directly to the new `SETUP.md` at the book edition’s release. The public URL and edition tag must be confirmed before publication.
- Replace the ten-activity and seven-directory description with this text.

  > Chapter 3 is your first hands-on use of the companion. You’ll start the task board in `Foundations-start`, map its structure in `Repository-Orientation-start`, and plan owner filtering in `Planning-Tests-start`. Keep the companion root open in your editor and Codex. Run Python and Git commands from the starter folder named by the current activity.

- In **Obtaining and opening the project**, replace the archive and local Git initialization instructions with a link to `SETUP.md` for cloning. Refer to `.agents/skills` for the two supplied workflows. Remove `.codex` from the required files for Chapter 3.
- In **Checking Python, Git, and Codex**, use `py -3.12 --version` for Windows and `python3.12 --version` for macOS and Linux. Point to `SETUP.md` for alternate interpreter names. Keep `codex login status`, `codex login`, and `codex` in the CLI path. Describe graphical sign-in separately.
- In **Bootstrapping the Python environment**, replace the separate bootstrap scripts with the shared `scripts/bootstrap.py`. From the root, run `py -3.12 scripts/bootstrap.py` on Windows or `python3.12 scripts/bootstrap.py` on macOS and Linux. Setup installs the packages in `.venv`, checks installed dependencies, and prints `Setup complete`. Tests run in the active starter folder after setup.
- Replace **Figure 3.1** with the [companion directory structure PNG](figures/figure-3-1-companion-directory-structure.png). Keep the caption “Companion project directory structure.” Mention the folder names in the surrounding text so readers can follow the exercise without the figure.

## Establishing a reliable baseline

- In **Initializing the database and launching the application**, place the warning immediately before `init-db`. It replaces the local sample tables and erases saved task changes. Run it only to initialize a fresh starter. Use only the run command when restarting. Use `python -m flask --app app run` with the virtual environment active and `--port 5001` if port 5000 is busy.
- For PowerShell readers following the default setup path, prefix calls from an active starter folder with `..\.venv\Scripts\python.exe` in place of `python`. Bash and zsh readers activate the virtual environment from the root before switching folders. Use the sample task **Draft the setup checklist**, assigned to Avery, to demonstrate `todo` changing to `doing` and counts updating.
- In **Recording the starting checks** and **Table 3.1**, show `python -m pytest -q`, `python -m ruff check .`, and `git status --short -- .` from `Foundations-start`. Expect five passing tests, clean Ruff output, and no Git changes in a fresh checkout.

## Making and verifying a bounded change

- In the status exercise, ask Codex to stop after presenting a plan. Then approve writing the behavior test and ask it to stop after showing the expected unsupported-status failure. After approving the smallest implementation, check the same test passing, the existing unknown-status test, the full suite, Ruff, and `git diff -- .`.
- Restart Flask without reseeding, save `in_review`, and reload the board to verify persistence. Refresh **Figure 3.2** using the new board and evidence. Crop out workspace, account, model, permission, and quota details. The post-change test count depends on the focused coverage added.

## Mapping and planning

- In **Mapping repository responsibilities and request flow**, name `$orient-repository-with-codex` and keep the full prompt as a fallback. Save the reviewed map to `Repository-Orientation-start/REPOSITORY_MAP.md`. Revise **Figure 3.3** to reflect the redirect. `change_status` handles the POST, `update_status` validates and commits, and a subsequent GET renders the board.
- In **Planning an owner-filtering feature**, say to switch to `Planning-Tests-start` and use that folder’s supplied map. Name `$turn-story-into-tested-plan` and keep the full prompt as a fallback. The approved output is `Planning-Tests-start/FEATURE_PLAN.md`.
- Update **Table 3.3** and the planning prompt to cover exact case-sensitive matches, missing or empty owner as All, intersection with status and priority, no results for an unmatched value, distinct sorted owner choices that retain the selection, and stable global counts and ordering. A whitespace-only query has no match in the supplied data. Associate each behavior with a future test.
- Replace **Figure 3.4** with a plan excerpt and five passing starting tests. Move the intentional owner-filter failures in the current figure to Chapter 4. End Chapter 3 by telling readers to keep `Planning-Tests-start` and their approved plan for the next chapter.
