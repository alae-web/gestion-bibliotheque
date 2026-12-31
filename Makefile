# Makefile : automatisation du projet Gestion de bibliothèque
# Utilisation : make <cible> (make seul affiche l'aide)

# Dossier des exécutables de l'environnement virtuel
ifneq ($(wildcard .venv/Scripts),)
	BIN := .venv/Scripts
else
	BIN := .venv/bin
endif

PYTHON ?= python
SEUIL ?= 80

.DEFAULT_GOAL := help
.PHONY: help venv install test cov check run build dist-check clean all

help:
	@echo "Cibles disponibles :"
	@echo " make venv       crée l'environnement virtuel .venv"
	@echo " make install    installe les dépendances de développement"
	@echo " make test       lance les tests"
	@echo " make cov        tests + couverture (rapport texte et HTML)"
	@echo " make check      tests + seuil de couverture (SEUIL=$(SEUIL))"
	@echo " make run        lance le programme"
	@echo " make build      construit les paquets sdist et wheel dans dist/"
	@echo " make dist-check vérifie les métadonnées des paquets construits"
	@echo " make clean      supprime les fichiers générés"
	@echo " make all        install + check"

.venv:
	$(PYTHON) -m venv .venv

venv: .venv

# Fichier témoin : réinstalle seulement si pyproject.toml a changé
.venv/.installed: pyproject.toml | .venv
	$(BIN)/python -m pip install -e ".[dev]"
	$(BIN)/python -c "open('.venv/.installed', 'w').close()"

install: .venv/.installed

test: install
	$(BIN)/python -m pytest

cov: install
	$(BIN)/python -m pytest --cov=bibliotheque --cov-branch --cov-report=term-missing --cov-report=html

check: install
	$(BIN)/python -m pytest --cov=bibliotheque --cov-branch --cov-fail-under=$(SEUIL)

run: install
	$(BIN)/python -m bibliotheque.main

build: install
	$(BIN)/python -m build

dist-check: build
	$(BIN)/python -m twine check dist/*

all: install check

clean:
	rm -rf .pytest_cache htmlcov .coverage .tox .nox dist build *.egg-info
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
