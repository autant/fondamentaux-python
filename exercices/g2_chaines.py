# application 2.1
print("application 1")

produit = "Fromage de chèvre"

print(produit[0])
print(produit[-1])
print(produit[8])

# l'espace est un caractère comme les autres, il est compté dans l'indexation

## application 2.2
print("application 2")

reference = "CLE-2026-02-04-V021"
print(reference[0:3])
print(reference[4:14])
print(reference[::-1])

# le calcul de fin - début est égal à la longueur de la chaîne extraite.

# application 2.3
print("application 3")

libelle = "Jus de pomme bio 1L"
print(len(libelle))
print("bio" in libelle)
print("Bio" in libelle)
print("1L" in libelle)
print(libelle.endswith("1L"))
print(libelle.startswith("Jus"))

# application 2.4
print("application 4")

m1 = "ISSOIRE"
m2 = " issoire"
m3 = "Issoire"
print(m1 == m2)

m1_nettoye = m1.strip().capitalize()
m2_nettoye = m2.strip().capitalize()
m3_nettoye = m3.strip().capitalize()

print(m1_nettoye)
print(m2_nettoye)
print(m3_nettoye)

print(m1_nettoye == m2_nettoye == m3_nettoye)

# application 2.5
print("application 5")

prix_brut = "9,90"
# float(prix_brut)
# ValueError: could not convert string to float: '9,90'
prix = prix_brut.replace("," , ".")
prix_total =float(prix)
prix_total = prix_total * 3
print(f"Montant total : {prix_total:.2f}")

# la convention en france veut que les prix soient écris avec une ","

# application 6
print("application 6")

date_vente = "2026-02-04"
date_fr = date_vente.split("-")
annee = date_fr[0]
mois = date_fr[1]
jour = date_fr[2]
date_corrigee = jour + "/" + mois + "/" + annee
print(date_corrigee)

# application 7
print("Activité de fin de guide")

ligne = "V047;  riom ;  JUS DE POMME ;8;3,50"
ligne_split = ligne.split(";")
id_vente = ligne_split[0]
magasin = ligne_split[1]
produit = ligne_split[2]
quantite = ligne_split[3]
prix_unitaire = ligne_split[4]
prix_unitaire = prix_unitaire.replace(",", ".")

id_vente = id_vente.strip()
magasin = magasin.strip()
magasin = magasin.capitalize()
produit = produit.strip()
produit = produit.capitalize()
quantite = int(quantite.strip())
prix_unitaire = float(prix_unitaire.strip())
montant_vente = quantite * prix_unitaire
valide = "V" in id_vente[0]
print(valide)

print(f"Vente {id_vente} | {magasin} | {produit} | {quantite} * {prix_unitaire:.2f} € = {montant_vente:.2f} €")
print(f"identifiant valide : {valide}")