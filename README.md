# PY_finance_risk

WHAT AM I DOING HERE? \
I want to apply the things I have learned about risk managing and finance through Python programming. When starting this project, I'm more used to C programming, but the simplicity of Python should help me to reach complex subjects quickly. I still deeply value the efficiency of C, and I'm fascinated at the idea of grasping real-time high-speed trading algorithms; such projects will surely find their space among my projects in the future.

DIRECTORY TREE (GitHub):
- src/mylib/    &emsp;&emsp; library of various functions divided by type
- scripts/      &emsp;&emsp;&emsp; useful scripts ready to be run
- tests/        &emsp;&emsp;&emsp;&emsp; codes for testing (file test_*.py)
- docs/         &emsp;&emsp;&emsp;&emsp; notes and other documents if needed
- data/         input and output data of scripts
- pictures/     graphs and other graphic outputs
- .vscode/      indications for VScode, e.g. testing functions
- .gitignore    files to be ignored when pushing to GitHub
- Makefile      useful commands defined in the environment (see below)
- pyproject     identifiers of environment and overall working space

IGNORED BY GitHub:
- .git/         contains the committment cronology for GitHub
- .venv/        contains the environment, created by pyproject.toml
- .pytest_cache storage space for pytest
- tests/__pycache__ storage space for pytest
- src/mylib.egg-info    identifiers of mylib for pyproject


COMMANDS DEFINED (from root, when the environment is active): 
- make install            &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; installs mylib package in development mode
- make test               &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; launches all test programs in tests/
- make run PROG=example   &emsp; launches scripts/example.py


WORK IN PROGRESS/TO DO LIST:
- 3+ assets Markowitz portfolio
- 
