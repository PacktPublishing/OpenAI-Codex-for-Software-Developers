# Set up the book companion

Use a computer with Windows, macOS, or Linux. You’ll need Python 3.12.x, Git, a web browser, and an internet connection for setup. Python.org provides Windows and macOS installers for 3.12.10. On Linux, use a 3.12 interpreter supported by your distribution. You can install the Python packages and run the task board before signing in to Codex. [Python installers](https://www.python.org/downloads/release/python-31210/) · [Git downloads](https://git-scm.com/downloads)

## Get the files

If you already have a local copy, open the folder that contains this guide and skip to the next step.

On the companion repository’s GitHub page, select **Code** and copy the **HTTPS** URL. Open a terminal in the parent folder where you want to keep the files. Replace `COPIED_URL` with the URL you copied.

```text
git clone COPIED_URL BookCompanion
cd BookCompanion
```

Open this folder in your editor. This is the repository root, where you’ll find `README.md` and `AGENTS.md`.

## Install the book dependencies

Run your system’s commands from the repository root. The first command should report Python 3.12.x. Setup creates a virtual environment named `.venv` inside the repository and installs the packages for all three activities. Continue when it prints `Setup complete`.

### Windows PowerShell

```powershell
py -3.12 --version
py -3.12 scripts/bootstrap.py
```

If `py` is unavailable and `python --version` reports 3.12.x, use `python scripts/bootstrap.py`. The Windows commands below use the environment’s Python directly. If you prefer to activate it, run `.\.venv\Scripts\Activate.ps1` from the root and use `python` in the remaining commands.

### macOS and Linux

```sh
python3.12 --version
python3.12 scripts/bootstrap.py
```

If `python3.12` is unavailable and `python3 --version` reports 3.12.x, use `python3 scripts/bootstrap.py`. After setup succeeds, activate the environment from the root.

```sh
. .venv/bin/activate
```

## Open the task board

From the repository root, enter `Foundations-start`. The `init-db` command replaces the local sample database, including any task changes in it. Run it once in a fresh folder. To reopen the board later, use only the Flask run command.

Windows PowerShell

```powershell
cd Foundations-start
..\.venv\Scripts\python.exe -m flask --app app init-db
..\.venv\Scripts\python.exe -m flask --app app run
```

macOS and Linux, with the environment active

```sh
cd Foundations-start
python -m flask --app app init-db
python -m flask --app app run
```

Open the local address printed by Flask, usually `http://127.0.0.1:5000/`. Change Avery’s task from `todo` to `doing`, select **Save**, and check that its status and the summary counts update. Press **Ctrl+C** in the terminal to stop the server before running the checks.

## Check the starting version

Stay in `Foundations-start`.

Windows PowerShell

```powershell
..\.venv\Scripts\python.exe -m pytest -q
..\.venv\Scripts\python.exe -m ruff check .
git status --short -- .
```

macOS and Linux

```sh
python -m pytest -q
python -m ruff check .
git status --short -- .
```

Expect `5 passed`, `All checks passed!`, and no output from Git in a clean checkout. The environment, test caches, and SQLite database are local to your machine.

## Connect Codex

- **Graphical client.** Open the repository root in your editor with the Codex extension or in the local Codex app. Choose the ChatGPT sign-in option and open a chat for the folder.
- **CLI.** With the Codex CLI installed, open a terminal at the repository root. Run `codex login status`. If you need to sign in, run `codex login` and finish the browser flow. Run `codex` from the root to begin. [Codex resources](https://developers.openai.com/learn/codex)

Check that Codex can see the right folder. Ask it to name the three Chapter 3 starter folders from `README.md` without editing anything. Then [start the Chapter 3 activities](README.md#start-chapter-3).

## Troubleshooting

- **The Python version is wrong.** Choose a 3.12.x interpreter using the commands above.
- **Python cannot create the environment because `ensurepip` is missing.** On Linux, install your distribution’s virtual environment package for Python 3.12. On Ubuntu with Python 3.12, that package is `python3.12-venv`. Move any leftover `.venv` outside the repository and rerun setup.
- **Setup reports an incomplete or incompatible `.venv`.** Move that folder outside the repository and rerun setup. If the error is a package download failure, check whether your network allows downloads from PyPI.
- **Flask reports that port 5000 is busy.** Add `--port 5001` to the Flask run command and open the new address it prints.
- **The terminal was closed.** Open a new terminal at the root. On macOS and Linux, activate the environment again before entering the active folder. On Windows, use the environment’s Python directly as shown above.
- **You need a fresh start.** Clone the same companion version into a different folder and run setup there. Your original work stays in its existing folder.
