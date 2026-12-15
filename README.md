# PY_finance_risk

WHAT AM I DOING HERE? \
I want to apply the things I have learned about risk managing and finance through Python programming. When starting this project, I'm more used to C programming, but the simplicity of Python should help me to reach complex subjects quickly. I still deeply value the efficiency of C, and I'm fascinated at the idea of grasping real-time high-speed trading algorithms; such projects will surely find their space among my projects in the future.

DIRECTORY TREE (GitHub):
- .vscode/      &emsp;&emsp;&emsp; indications for VScode, e.g. testing functions
- data/         &emsp;&emsp;&emsp;&emsp; input and output data of scripts
- docs/         &emsp;&emsp;&emsp;&emsp; notes and other documents, including a commit diary
- pictures/     &emsp;&emsp;&emsp; graphs and other graphic outputs
- scripts/      &emsp;&emsp;&emsp; useful scripts ready to be run
- src/mylib/    &emsp;&emsp; library of various functions divided by type. Has an internal hierarchy, see __init __.py 
- tests/        &emsp;&emsp;&emsp;&emsp; codes for testing (file test_*.py)
- .gitignore    &emsp;&emsp; files to be ignored when pushing to GitHub
- Makefile      &emsp;&emsp;&emsp; useful commands defined in the environment (see below)
- README        &emsp;&emsp;&emsp; this file, of course
- pyproject     &emsp;&emsp;&emsp;identifiers of environment and overall working space


IGNORED BY GitHub:
- .git/                 &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; contains the committment cronology for GitHub
- .venv/                &emsp;&emsp;&emsp;&emsp;&emsp;&emsp; contains the environment, created by pyproject.toml
- .mypy_cache           &emsp;&emsp;&emsp;&emsp; storage space for mypy
- .pytest_cache         &emsp;&emsp;&emsp; storage space for pytest
- .ruff_cahce           &emsp;&emsp;&emsp;&emsp; storage space for ruff
- tests/__pycache __    &emsp; storage space for pytest
- src/mylib.egg-info    &emsp; identifiers of mylib for pyproject


COMMANDS DEFINED (from root, when the environment is active): 
- make install            &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; installs mylib package in development mode
- make test               &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; launches all test programs in tests/
- make run PROG=example   &emsp; launches scripts/example.py
- make publish            &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; updates the commit diary and pushes to GitHub


WORK IN PROGRESS/TO DO LIST: 
- ARMA models generation
- GARCH models generation
- regressions for all of above?
- 3+ assets Markowitz portfolio

