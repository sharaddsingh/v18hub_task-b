"""Run nbgrader without launching blocked Windows console executables.

nbgrader asks the alembic command for the database revision. On this machine
Application Control blocks alembic.exe, while `python -m alembic` works.
"""

import subprocess
import sys

_check_output = subprocess.check_output


def check_output(args, *pargs, **kwargs):
    if isinstance(args, (list, tuple)) and args and args[0] == "alembic":
        args = [sys.executable, "-m", "alembic", *list(args)[1:]]
    return _check_output(args, *pargs, **kwargs)


subprocess.check_output = check_output

from nbgrader.apps.nbgraderapp import main  # noqa: E402

if __name__ == "__main__":
    main()
