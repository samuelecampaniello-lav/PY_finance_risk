PROG ?= exemple

.PHONY: install test run lab

install:
	pip install -e .

test:
	pytest

run:
	python scripts/$(PROG).py

lab:
	jupyter lab