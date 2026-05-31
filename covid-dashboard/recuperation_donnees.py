import os
import urllib.request

URL_DONNEES = "https://www.data.gouv.fr/fr/datasets/r/63352e38-d353-4b54-bfd1-f1b3ee1cabd7"
DOSSIER_DONNEES = "data"
FICHIER_LOCAL = os.path.join(DOSSIER_DONNEES, "donnees_hospitalieres.csv")


def telecharger_donnees():
    if not os.path.isdir(DOSSIER_DONNEES):
        os.makedirs(DOSSIER_DONNEES)

    print("Telechargement des donnees hospitalieres depuis data.gouv.fr...")
    urllib.request.urlretrieve(URL_DONNEES, FICHIER_LOCAL)
    print("Fichier enregistre :", FICHIER_LOCAL)


if __name__ == "__main__":
    telecharger_donnees()
