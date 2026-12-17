import csv
import statistics
import math
from datetime import date, datetime
import random
from datetime import datetime
import outils
# application 1


ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]

moyenne = statistics.mean(ca_journalier)
mediane = statistics.median(ca_journalier)
ecart_type = statistics.stdev(ca_journalier)

print(f"Moyenne : {moyenne:.2f} €")
print(f"Médiane : {mediane:.2f} €")
print(f"Écart-type : {ecart_type:.2f} €")


nombre_pots = 70
capacite_carton = 12

nombre_cartons = math.ceil(nombre_pots / capacite_carton)

print(f"Il faut {nombre_cartons} cartons.")



jours = ["lundi", "mardi", "mercredi", "jeudi",
         "vendredi", "samedi", "dimanche"]

date = datetime.strptime("2026-02-07", "%Y-%m-%d").date()

print(date.strftime("%d/%m/%Y"))
print(jours[date.weekday()])

magasins = ["Clermont", "Riom", "Issoire"]

random.seed(6)

magasin = random.choice(magasins)

print(f"Le magasin à auditer est : {magasin}")


# application 2


with open("donnees/catalogue_produits.csv", encoding="utf-8", newline="") as fichier:
    catalogue = list(csv.DictReader(fichier))

print(f"Nombre de produits : {len(catalogue)}")

prix = []
origines = set()

for ligne in catalogue:
    montant = float(ligne["prix_unitaire"])

    print(f"{ligne['produit']} : {montant:.2f} €")

    prix.append(montant)
    origines.add(ligne["origine"])


moyenne = statistics.mean(prix)
print(f"Prix moyen : {moyenne:.2f} €")

print(origines)

# Il faut se trouver à la racine du projet pour que le chemin relatif fonctionne.
# Si on exécute le script depuis le dossier exercices, il faudra utiliser
# ../ pour remonter d'un dossier et accéder aux ressources.
# Sinon, Python renverra une erreur FileNotFoundError.

for ligne in catalogue:
    print(outils.nettoyer_texte(ligne["produit"]))


# Lorsqu'on importe un module, Python exécute les instructions
# situées en dehors des fonctions dès le premier import.

print("=" * 30)
# Activité de fin de guide 

prix = []

for ligne in catalogue:
    ligne["prix_unitaire"] = float(ligne["prix_unitaire"])
    prix.append(ligne["prix_unitaire"])

nombre_produits = len(catalogue)
moyenne = statistics.mean(prix)
mediane = statistics.median(prix)

plus_cher = max(catalogue, key=lambda ligne: ligne["prix_unitaire"])
moins_cher = min(catalogue, key=lambda ligne: ligne["prix_unitaire"])

categories = {}

def compter_par(ventes, cle):
    compteur = {}
    for ligne in catalogue:
        categorie = ligne["categorie"]
        if categorie in categories:
            categories[categorie] += 1
        else:
            categories[categorie] = 1
    return compteur


auvergne = []

for ligne in catalogue:
    if ligne["origine"] == "Auvergne":
        auvergne.append(ligne["produit"])


aujourdhui = date.today().strftime("%d/%m/%Y")

lignes = [
    f"Synthèse du catalogue au {aujourdhui}",
    "",
    f"Nombre de produits : {nombre_produits}",
    f"Prix moyen : {moyenne:.2f} €",
    f"Prix médian : {mediane:.2f} €",
    f"Produit le plus cher : {plus_cher['produit']}",
    f"Produit le moins cher : {moins_cher['produit']}",
    "",
    "Nombre de produits par catégorie"
]

for categorie, nombre in categories.items():
    lignes.append(f"{categorie} : {nombre}")

lignes.append("")
lignes.append("Produits d'origine Auvergne")

for produit in auvergne:
    lignes.append(f"- {produit}")

with open("rapport_catalogue.txt", "w", encoding="utf-8") as fichier:
    fichier.write("\n".join(lignes))

print("Rapport généré avec succès.")