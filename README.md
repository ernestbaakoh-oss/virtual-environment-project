# Python Virtual Environment Project

Run:

```bat
python setup_venv.py
```

The script creates `.venv`, upgrades pip, installs dependencies from `requirements.txt`, and runs `main.py`.

## Install and run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python github_profile.py torvalds
```

Replace `torvalds` with a GitHub username. The profile and repository data are saved as JSON and CSV files.
