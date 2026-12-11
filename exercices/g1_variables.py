
# application 1.1

produit = "miel de montagne"
quantité = 3
prix_unitaire = 9.90

print(produit)
print(quantité)
print(prix_unitaire)

stock = 5
stock = stock + 12

print(stock)

# python n'affiche pas les 0 s'il n'y  a pas de décimales, donc on peut forcer l'affichage avec le formatage de chaîne
print("Le prix unitaire est de : %.2f" % prix_unitaire)
# python fait le calcul à droite avant de ranger sa valeur dans la variable.

# application 1.2

ville = "Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postal = "63500"
print(type(ville))
print(type(nb_clients))
print(type(panier_moyen))
print(type(objectif_atteint))
print(type(code_postal))

# il est préférable de ranger un code postal dans une variable de type chaîne de caractères, car on ne fait pas de calcul avec un code postal.

# pour un numero de téléphone, on peut aussi le ranger dans une variable de type chaîne de caractères, car on ne fait pas de calcul avec un numéro de téléphone. De plus, un numéro de téléphone peut contenir des espaces ou des tirets, ce qui n'est pas possible avec un entier.

# application 1.3


prix_unitaire = 5.80
quantite = 4
total = prix_unitaire * quantite
print("Le total est de : %.2f" % total)

prix_unitaire = 12
tva = 5.5
prix_ttc = prix_unitaire * (1 + tva / 100)
print("Le prix TTC est de : " + str(prix_ttc) + "€")


nbre_bouteilles = 50
nbre_cartons = nbre_bouteilles // 6
nbre_bouteilles_restant = nbre_bouteilles % 6
print("il y a " + str(nbre_cartons) + " cartons et " + str(nbre_bouteilles_restant) + " bouteilles restantes.")

ca1 = 377.50
ca2 = 279.10
ca3 = 276.50
moyenne = (ca1 + ca2 + ca3) / 3
moyenne_fausse = ca1 + ca2 + ca3 / 3
print(f"{moyenne:.2f} €")
print(moyenne_fausse)


# on utilise le modulo pour calculer le nombre de bouteilles restantes après avoir rempli les cartons.
#pour savoir si un chiffre est pair ou impair on regarde le modulo de ce chiffre // 2. Si le resultat est 1 le chiffre est impair
# comme en mathématique, on peut utiliser les parenthèses pour forcer l'ordre des opérations.


# application 1.4

ca_riom = 279.10
objectif_riom = 300

print(ca_riom >= objectif_riom)
print(ca_riom == 0)

nbre_bouteilles = 12
print(nbre_bouteilles % 2 == 0)

# application 1.5

quantite = 8
prix_unitaire = 5.80
categorie = "cremerie"

if total  >= 40 and categorie == "cremerie":
    print("c'est une grosse vente et de catégorie " + categorie) 

if quantite < 0 or quantite > 100  :
    print("quantité anormale")

if not (categorie == "boisson") :
    print("ce n'est pas une boisson")

# pour le calcul des qquantités anormales, on utilise or car on ne veut qu'une des deux conditions soit vraie pour que le message s'affiche. un nombre ne peut pas être < 0 et > 100

print(8 % 2 == 0)
print(45 % 7)
print(3 ** 5)
print((2 + 15 + 7) > 30)
print((25 // 5) >= 6)
print((4 * 5) == 20)
print((6 + 9) < (20 - 10))
print(10 > 5 and 2 < 3)
print(2 * 3 > 5 or 20 // 4 < 6)
print(4 ** 2 != 8 * 2)

# application 1.6

magasin = "Issoire"
ca = 276.5
nb_ventes = 16
print(f"magasin : {magasin}")
print(f"chiffre d'affaires : {ca:.2f} €")
print(f"Montant moyen par vente : {ca / nb_ventes:.2f} €")

# un rapport professionnel doit être clair et lisible pour faciliter la compréhension.

# application 1.7

prix_ht = float(input("Entrez le prix HT : "))
tva = 5.5 / 100
prix_ttc = prix_ht * (1 + tva)
print(f"Prix TTC : {prix_ttc:.2f} €")

# int("3.5") cette ligne provoque une erreur car on ne peut pas convertir une chaîne de caractères contenant un nombre à virgule en entier

# input renvoie toujours du texte qui peut être converti en nombre avec int() ou float() si nécessaire.

# --- Activité de fin de guide ---

produit = input("Entrez le nom du produit : ")
quantité = int(input("Entrez la quantité : "))
prix_unitaire = float(input("Entrez le prix unitaire : "))
montant = quantité * prix_unitaire
remise = (montant >= 50)
if remise == True:
    montant_final = montant * 0.9
else:
    montant_final = montant
ca_journee = float(input("Entrez le chiffre d'affaires de la journée : "))

print( "=" * 20)
print(f"Produit : {produit}")
print(f"Quantité : {quantité}")
print(f"Prix unitaire : {prix_unitaire:.2f} €")
print(f"Montant : {montant:.2f} €")
print(f"Remise appliquée : {remise}")
print(f"a payer : {montant_final:.2f} €")
print(f"CA de la jouornée : {ca_journee + montant_final:.2f} €")
print("=" * 20)

# les entrées sont les input convertis. Le traitement est le calcul du montant, de la remise et du montant final. La sortie est l'affichage des informations.
# le if else est la partie qui demande le plus de reflexion.
# les quantités négatives sont accéptées par le programme ce qui est illogique.

