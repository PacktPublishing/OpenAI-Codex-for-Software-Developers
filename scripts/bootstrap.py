"""Install this book companion's pinned Python environment."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENV = ROOT / ".venv"
VENV_PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
REQUIREMENTS = ROOT / "requirements.txt"


def main() -> None:
    if sys.version_info[:2] != (3, 12):
        raise SystemExit(
            f"Setup requires Python 3.12.x. This interpreter is {sys.version.split()[0]}. "
            "See SETUP.md for the command for your system."
        )
    if not REQUIREMENTS.is_file():
        raise SystemExit("requirements.txt is missing. Get a complete copy of the companion.")

    step = "checking the existing .venv"
    try:
        if not VENV.exists():
            step = "creating .venv"
            subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)

        step = "checking the existing .venv"
        if not VENV_PYTHON.is_file():
            raise SystemExit("Move the incomplete .venv outside the repository and run setup again.")
        env_version = subprocess.check_output(
            [str(VENV_PYTHON), "-c", "import sys; print(sys.version_info[:2])"], text=True
        ).strip()
        if env_version != "(3, 12)":
            raise SystemExit(
                "The .venv folder uses a different Python. Move it outside the repository "
                "and run setup again."
            )

        step = "installing packages"
        subprocess.run(
            [
                str(VENV_PYTHON), "-m", "pip", "install",
                "--disable-pip-version-check", "-r", str(REQUIREMENTS),
            ],
            check=True,
        )
        step = "checking installed packages"
        subprocess.run([str(VENV_PYTHON), "-m", "pip", "check"], check=True)
    except (OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(
            f"Setup stopped while {step}. See the error above and Troubleshooting in SETUP.md."
        ) from error

    print("Setup complete. Continue with Open the task board in SETUP.md.")


if __name__ == "__main__":
    main()
