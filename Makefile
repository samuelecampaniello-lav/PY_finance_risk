# defines default PROG variable
PROG ?= example

# ENVIRONMENT FUNCTIONS
# names of all "make" functions defined
.PHONY: install test run

# links the src directory to pip
install:
	python -m pip install -e ".[dev]"

# launches pytest for file named test_*.py
test:
	pytest

# runs example.py unless specified by PROG=*
run:
	python scripts/$(PROG).py