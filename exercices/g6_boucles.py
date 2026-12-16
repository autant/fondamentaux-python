# application 1

produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]

for produit in produits:
    print(produit.upper())
print("fin de liste")

chaine = "VOLCANS"

for lettre in chaine:
    print(lettre)

prix = [3.20, 2.10, 9.90, 3.50, 17.50]

for p in prix:
    prix_ttc = p * 1.055
    print(f"le prix ttc est {prix_ttc:.2f} €")

# on ne change pas le code quelque soit la longueur de la liste

# application 2

pot_de_miel = 9.90
for i in range(1, 11):
    prix_pot_de_miel = i * pot_de_miel
    print(f"le prix  de {i} pots de miel est de {prix_pot_de_miel:.2f} €")

top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]

for rang, produit in enumerate(top_produits, start=1):
    print(f"{rang}. {produit}")

# application 3

quantites = [6, 2, 8, 3, 8, 1]
prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]

quantite_totale = 0

for q in quantites:
    quantite_totale = quantite_totale + q
print(quantite_totale)

verification = sum(quantites)
print(verification)

ca_total = 0

for i in range(len(quantites)):
    ca_total += quantites[i] * prix[i]

print(f"Chiffre d'affaires total : {ca_total:.2f} €")

plus_petite_quantite = quantites[0]

for quantite in quantites:
    if quantite < plus_petite_quantite:
        plus_petite_quantite = quantite

print(f"Plus petite quantité : {plus_petite_quantite}")

# application 4

quantites = ["6", "", "8", "deux", "3", "-5", "4"]

nb_vides = 0

for texte in quantites:
    if texte.strip() == "":
        nb_vides += 1

print(f"Nombre de valeurs vides : {nb_vides}")

quantites_valides = []

for texte in quantites:
    texte = texte.strip()

    if texte.isdigit():
        if int(texte) > 0:
            quantites_valides.append(int(texte))

print(f"Quantités valides : {quantites_valides}")

nb_rejets = len(quantites) - len(quantites_valides)

taux_rejet = nb_rejets / len(quantites) * 100

print(f"Nombre de valeurs rejetées : {nb_rejets}")
print(f"Taux de rejet : {taux_rejet:.2f} %")


# application 5

stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4}

for produit in stock:
    quantite = stock[produit]

    if quantite == 0:
        print(f"{produit} est en rupture")
    elif quantite < 5:
        print(f"{produit} à commander")
    else:
        print(f"stock {produit}: {quantite}")


# application 6

ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
]

vente_par_categorie = {}

for vente in ventes:
    categorie = vente["categorie"]
    if categorie not in vente_par_categorie:
        vente_par_categorie[categorie] = 0
    vente_par_categorie[categorie] += 1
print(vente_par_categorie)

quantite_par_produit = {}

for vente in ventes:
    produit = vente["produit"]

    if produit not in quantite_par_produit:
        quantite_par_produit[produit] = 0

    quantite_par_produit[produit] += vente["quantite"]

print(quantite_par_produit)

# en sql ce motif correspond à la commande GROUP BY

# application 7

epargne = 0
semaine = 0

while epargne <= 480:
    epargne += 35
    semaine += 1
print(f"à la {semaine}ème semaine l'epargne sera suffisante")

nombre_demande = input("entrez un nombre entier: ").strip()
while not nombre_demande.isdigit():
    nombre_demande = input("entrez un nombre entier: ").strip()
print(int(nombre_demande))

# un for impliquerai que l'on sait déjà au bout de quelle tentative l'entrée demandée sera juste.

montants = [19.2, 4.2, 59.4, 33.6, 73.2, 7.5]

for i in range(len(montants)):
    if montants[i] > 50:
        print(f"position = {i + 1}")
        print(f"le montant est de {montants[i]}")
        break
else:
    print("il n'y a pass de montant supérieur à 50")

# en utilisant le break on évite de parcourir toute la liste 

ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
]

for vente in ventes:
    vente["montant"] = round(vente["quantite"] * vente["prix"], 2)
print(ventes)

ca_total = 0

for vente in ventes:
    ca_total += vente["montant"]

montant_moyen = ca_total / len(ventes)

print(f"CA total : {ca_total:.2f} €")
print(f"Montant moyen : {montant_moyen:.2f} €")


ca_par_magasin = {}

for vente in ventes:
    magasin = vente["magasin"]

    if magasin not in ca_par_magasin:
        ca_par_magasin[magasin] = 0

    ca_par_magasin[magasin] += vente["montant"]

for magasin in ca_par_magasin:
    print(f"{magasin} : {ca_par_magasin[magasin]:.2f} €")



ca_par_jour = {}

for vente in ventes:
    jour = vente["jour"]

    if jour not in ca_par_jour:
        ca_par_jour[jour] = 0

    ca_par_jour[jour] += vente["montant"]

for jour in ca_par_jour:
    print(f"{jour} : {ca_par_jour[jour]:.2f} €")


produit_clermont = set()
produit_issoire = set()

for vente in ventes:
    if vente["magasin"] == "Clermont":
        produit_clermont.add(vente["produit"])
    elif vente["magasin"] == "Issoire":
        produit_issoire.add(vente["produit"])

produits_communs = produit_clermont & produit_issoire

print(f"les produits de clermont sont: {produit_clermont}")
print(f"les produits de issoire sont: {produit_issoire}")
print(f"les produits communs sont: {produits_communs}")


super_vente = vente

for vente in ventes:
    if vente["montant"] > super_vente["montant"]:
        super_vente = vente
print(f"La commande {super_vente['id']} d'un montant de {super_vente['montant']:.2f} € est la super vente.")

classement = sorted(ca_par_magasin.items(), key=lambda magasin: magasin[1], reverse=True)
print(classement)

# Oui, mon programme fonctionnerait avec 10 000 ventes sans modification, à condition que les données conservent la même structure et soient valides.
