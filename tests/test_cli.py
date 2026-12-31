"""Tests de la commande en ligne de commande `bibliotheque`."""

import pytest
from bibliotheque import __version__
from bibliotheque.cli import main


def test_version(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_lister_vide(tmp_path, capsys):
    f = str(tmp_path / "cat.json")
    assert main(["-f", f, "lister"]) == 0
    assert "Catalogue vide." in capsys.readouterr().out


def test_ajouter_et_lister(tmp_path, capsys):
    f = str(tmp_path / "cat.json")
    assert main(["-f", f, "ajouter", "978-1", "Dune", "Frank Herbert"]) == 0
    capsys.readouterr()

    assert main(["-f", f, "lister"]) == 0
    out = capsys.readouterr().out
    assert "Dune" in out
    assert "Frank Herbert" in out


def test_ajouter_doublon(tmp_path, capsys):
    f = str(tmp_path / "cat.json")
    main(["-f", f, "ajouter", "978-1", "Dune", "Frank Herbert"])
    capsys.readouterr()

    assert main(["-f", f, "ajouter", "978-1", "Dune", "Frank Herbert"]) == 1
    assert "ISBN déjà présent" in capsys.readouterr().err


def test_rechercher_titre_et_auteur(tmp_path, capsys):
    f = str(tmp_path / "cat.json")
    main(["-f", f, "ajouter", "978-1", "Dune", "Frank Herbert"])
    main(["-f", f, "ajouter", "978-2", "1984", "George Orwell"])
    capsys.readouterr()

    assert main(["-f", f, "rechercher", "--titre", "Dune"]) == 0
    out = capsys.readouterr().out
    assert "Dune" in out
    assert "1 résultat(s)" in out

    assert main(["-f", f, "rechercher", "--auteur", "George Orwell"]) == 0
    out = capsys.readouterr().out
    assert "1984" in out
    assert "1 résultat(s)" in out


def test_emprunter_et_rendre(tmp_path, capsys):
    f = str(tmp_path / "cat.json")
    main(["-f", f, "ajouter", "978-1", "Dune", "Frank Herbert"])

    assert main(["-f", f, "emprunter", "978-1"]) == 0
    assert main(["-f", f, "emprunter", "978-1"]) == 1  # déjà emprunté
    assert main(["-f", f, "rendre", "978-1"]) == 0
    assert main(["-f", f, "rendre", "978-1"]) == 0  # déjà rendu
    assert main(["-f", f, "emprunter", "999"]) == 1   # ISBN inconnu


def test_supprimer(tmp_path, capsys):
    f = str(tmp_path / "cat.json")
    main(["-f", f, "ajouter", "978-1", "Dune", "Frank Herbert"])

    assert main(["-f", f, "supprimer", "978-1"]) == 0
    assert main(["-f", f, "supprimer", "978-1"]) == 1  # déjà supprimé


def test_exporter(tmp_path, capsys):
    f = str(tmp_path / "cat.json")
    csv_f = str(tmp_path / "export.csv")
    main(["-f", f, "ajouter", "978-1", "Dune", "Frank Herbert"])
    capsys.readouterr()

    assert main(["-f", f, "exporter", csv_f]) == 0
    assert "1 livre(s) exporté(s)" in capsys.readouterr().out


def test_usage_invalide():
    with pytest.raises(SystemExit) as exc:
        main(["ajouter"])
    assert exc.value.code == 2
