# a^pplication 1
prix= {"Pommes": 3.20, "Carottes": 2.10, "Lentilles vertes": 4.20, "Miel de montagne": 9.90}
print(len(prix))
# Le dictionnaire permet d'associer directement chaque produit à son prix grâce à une clé. Il facilite la recherche et la manipulation des données

# application 2

print(prix["Miel de montagne"])
# print(prix["Kiwi"]) |  KeyError: 'Kiwi'

prix_kiwi = prix.get("Kiwi", "prix inconnu")
print(prix_kiwi)
vente = prix["Pommes"] * 4
print(vente)

# application 3

stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}
stock["Jus de pommes"] = 30
print(stock)
stock["Pommes"] = stock["Pommes"] - 6
retrait_miel = stock.pop("Miel de montagne")
print(retrait_miel)
print(stock)
stock["Jus de pommes"] = 30
print(stock)

# non le dictionnaire ne contient pas deux fois l'ensemble clé/valeur

# application 4

ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}
print(list(ca_categories.keys()))
print(list(ca_categories.values()))
print(sum(ca_categories.values()))
print(max(ca_categories, key=ca_categories.get))
print(min(ca_categories, key=ca_categories.get))
part_cremerie = ca_categories["Crèmerie"] / sum(ca_categories.values())
print(f"la part de cremerie est {part_cremerie:.1%}")

# application 5

ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]
ventes.append(["V013", "Clermont", "Miel de montagne", "quantité 7", "prix 9.90"])
print(ventes)
print(ventes[-1])
ventes[0]["montant"] = ventes[0]["quantite"] * ventes[0]["prix"]
print(ventes[0])

# je pense que pour automatiser ce script il faut une boucle.

# application 6

clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05"]
nombre_passages = len(clients)
clients_distincts = set(clients)
nombre_clients = len(clients_distincts)

print(f"Nombre de passages : {nombre_passages}")
print(f"Nombre de clients différents : {nombre_clients}")
print(f"Clients distincts : {clients_distincts}")

clients_distincts.add("C50")
clients_distincts.add("C12")

print(clients_distincts)
print(f"Nombre de clients : {len(clients_distincts)}")

clients_distincts.discard("C99")
print("Après discard :", clients_distincts)

# clients_distincts.remove("C99")
# print("Après remove :", clients_distincts)
# Le nombre de lignes représente le nombre total d'enregistrements, tandis que le nombre de valeurs distinctes représente le nombre d'éléments uniques.
# Ces indicateurs sont souvent confondus parce qu'une même valeur peut apparaître plusieurs fois.

# application 7

clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}

clients_fideles = sorted(clients_janvier & clients_fevrier)
print(f"Les clients fidèles sont : {clients_fideles}")

clients_perdus = sorted(clients_janvier - clients_fevrier)
print(f"Les clients perdus sont : {clients_perdus}")

clients_gagnes = sorted(clients_fevrier - clients_janvier)
print(f"Les nouveaux clients sont : {clients_gagnes}")

tous_clients = sorted(clients_janvier | clients_fevrier)
print(f"la liste de tous les clients est {tous_clients}")

taux_fidelisation = len(clients_fideles) / len(clients_janvier)
print(f"le Taux de fidélisation est de {taux_fidelisation:.1%}")

# Activité de fin de guide

stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature", "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]

stock_riom["Miel de montagne"] = 10
print(stock_riom)
stock_riom["Yaourt nature"] = stock_riom["Yaourt nature"] - 5
stock_riom["Jus de pomme"] = stock_riom["Jus de pomme"] - 8
print(stock_riom)

valeur_pommes = stock_riom["Pommes"] * prix["Pommes"]
valeur_miel = stock_riom["Miel de montagne"] * prix["Miel de montagne"]
print(f"Pommes : {valeur_pommes:.2f} €")
print(f"Miel : {valeur_miel:.2f} €")
nbre_ventes = len(produits_vendus_riom)
produits_distincts = set(produits_vendus_riom)
print(f"le nombre de ventes est de {nbre_ventes}")
print(f"il y a {produits_distincts} produits differents")
catalogue = set(prix.keys())
produits_jamais_vendus = catalogue - produits_distincts
produits_en_stock_et_vendus = set(stock_riom.keys()) & produits_distincts
print("Jamais vendus :", sorted(produits_jamais_vendus))
print("En stock et vendus :", sorted(produits_en_stock_et_vendus))

print("\n--- STOCK FINAL ---")

for produit, quantite in stock_riom.items():
    print(f"{produit} : {quantite}")

produit_max = max(stock_riom, key=stock_riom.get)

print(f"\nProduit le plus stocké : {produit_max}")
print(f"Quantité : {stock_riom[produit_max]}")