import csv
import statistics
import math
from datetime import date, datetime
import random
from datetime import datetime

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