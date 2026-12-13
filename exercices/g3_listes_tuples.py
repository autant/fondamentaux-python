# application 1

produit = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
quantite = [6, 2, 3, 8]
print(produit, len(produit), type(produit))
print(quantite, len(quantite), type(quantite))

# si on enlève un élément de la liste les données ne correspondront plus

# application 2

ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]

print(f"le chiffre d'affaire du {jours[2]} est de {ca_journalier[2]}")
print(f"les chiffres d'affaire des trois derniers jours sont {ca_journalier[-3:]}")
print(f"le {jours[-1]} : {ca_journalier[-1]} € ont été encaissés")

# application 3

rayon = ["Pommes", "Carottes", "Lentilles vertes"]

rayon.append("Miel de montagne")
rayon.insert(1, "Fromage de chèvre")
print(rayon)
rayon[2] = "Carottes bio"
print(rayon)
rayon.remove("Lentilles vertes")
print(rayon)
rayon.pop()
print(rayon)

print(rayon.index("Carottes bio"))
if "Kiwi" in rayon:
    rayon.remove("Kiwi")
else:
    print("Kiwi n'est pas dans le rayon.")