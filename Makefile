# defines default PROG variable
PROG ?= 00_example

# ENVIRONMENT FUNCTIONS
# names of all "make" functions defined
.PHONY: install test check run publish

# links the src directory to pip
install:
	python -m pip install -e ".[dev]"

# launches pytest for file named test_*.py
test:
	pytest

# looks for style errors (ruff) and type errors (mypy) in the code
check:
	ruff check .
	mypy

# runs 00_example.py unless specified by PROG=*
run:
	python scripts/$(PROG).py

# udates the commit journal and pushes to GitHub
publish:
	python scripts/commit_diary.py
	git add docs/commit_diary.md
	git diff --cached --quiet -- docs/commit_diary.md || git commit -m "Update commit diary" -- docs/commit_diary.md
	git push