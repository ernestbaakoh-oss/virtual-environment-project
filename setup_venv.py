from pathlib import Path
import subprocess
import sys


PROJECT_DIR = Path(__file__).resolve().parent
VENV_DIR = PROJECT_DIR / ".venv"


def main() -> None:
    if not VENV_DIR.exists():
        subprocess.run(
            [sys.executable, "-m", "venv", str(VENV_DIR)],
            cwd=PROJECT_DIR,
            check=True,
        )

    python = VENV_DIR / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    subprocess.run(
        [str(python), "-m", "pip", "install", "--upgrade", "pip"],
        cwd=PROJECT_DIR,
        check=True,
    )
    subprocess.run(
        [str(python), "-m", "pip", "install", "-r", str(PROJECT_DIR / "requirements.txt")],
        cwd=PROJECT_DIR,
        check=True,
    )
    subprocess.run([str(python), "main.py"], cwd=PROJECT_DIR, check=True)


if __name__ == "__main__":
    main()
