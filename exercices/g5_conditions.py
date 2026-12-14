# application 1
# stock = 4
# seuil_alerte = 5
# 
# if stock <= seuil_alerte:
#     print("alerte : réapprovisionner")
#     print(stock)
# 
# stock = 12
# 
# if stock <= seuil_alerte:
#     print("alerte : réapprovisionner")
#     print(stock)
# quand le deuxième print est indenté il entre alors dans la condition.

#application 2
# nbre_produits = int(input("quel est le nombre de produits : "))
# if nbre_produits % 2 == 0:
#     print("le nombre fourni est pair")
# else:
#     print("le nombre fourni est impair")

# application 3

# montant_vente = float(input("quel est le montant de la vente ?"))
# if montant_vente < 10:
#     print("c'est une petite vente")
# elif montant_vente < 30:
#     print("c'est une moyenne vente")
# elif montant_vente < 60:
#     print("c'est une grosse vente")
# else:
#     print("c'est une vente exceptionnelle")

# 9.99 = c'est une petite vente
# 10 = c'est une moyenne vente
# 29.99 = c'est une moyenne vente
# 30 = c'est une grosse vente
# 60 = c'est une vente exceptionnelle

# if montant_vente >= 10:
#     categorie = "moyenne"
# elif montant_vente >= 30:
#     categorie = "grosse"
# elif montant_vente >= 60:
#     categorie = "exceptionnelle"
# else:
#     categorie = "petite"

# Une vente de 75 € est classée « moyenne »

# application 4

# montant_facture = float(input("quel est le montant de la facture ?"))
# ville = (input("quelle est le nom de la ville ?")).capitalize()
# ville = ville.strip().lower()
# if montant_facture >= 60:
#     livraison = 0
# elif ville == "clermont":
#     livraison = 3
# else:
#     livraison = 6.50
# 
# montant_total = montant_facture + livraison
# print(f"le montant total est de {montant_total}")

# application 5

prix_saisi = "   "

if prix_saisi.strip():
    print(f"le prix saisi est {prix_saisi}")
else:
    print(f"champs vide")
