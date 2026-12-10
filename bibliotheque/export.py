import csv

def exporter_csv(catalogue, chemin_fichier):
    with open(chemin_fichier, mode="w", newline="", encoding="utf-8") as fichier:
        writer = csv.writer(fichier)
        writer.writerow(["isbn", "titre", "auteur", "disponible"])
        for livre in catalogue.livres:
            writer.writerow([livre.isbn, livre.titre, livre.auteur, livre.disponible])
