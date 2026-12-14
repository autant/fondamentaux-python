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