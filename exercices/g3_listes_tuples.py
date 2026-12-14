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


# application 4

montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]
montants_trié = sorted(montants)
print(montants_trié)
print(montants)
montants.sort(reverse=True)
print(montants)
print(f"les 3 plus gros montants sont {montants[-3:]}")
if 23.2 in montants:
    print(montants.index(23.2))
else:
    print("il n'y à pas cette valeur")


# application 5

quantites = [4, 2, 5, 2, 6, 2, 8, 1]

nombre_ventes = len(quantites)
quantite_totale = sum(quantite)
moyenne = quantite_totale / nombre_ventes
quantite_min = min(quantite)
quantite_max = max(quantite)

print(f"il y a eu {nombre_ventes} ventes soit un total de {quantite_totale:.2f} articles, le minimum etant {quantite_min} et le maximum {quantite_max}")
quantites.sort()
print(quantites)
quantites.index(2)
mediane = (quantites[3] + quantites[4]) /2
print(f"la mediane est {mediane}")
moyenne = sum(quantites) / len(quantites)
print(f"la moyenne est de {moyenne}")
quantites.append(60)

mediane = (quantites[3] + quantites[4]) /2
print(f"la mediane avec 60 est {mediane}")
moyenne = sum(quantites) / len(quantites)
print(f"la moyenne avec 60 est de {moyenne}")

# la mediane est plus parlante puisqu'elle sera moins impacté par les ventes atypiques.

# application 6

arrivage_lundi = ["Pommes", "Carottes"]
arrivage_mardi = ["Miel de montagne", "Pommes"]
arrivages = arrivage_lundi + arrivage_mardi
print(arrivages)
print(", ".join(arrivages))

# il y a 2 fois la catégorie pommes

# application 7

magasin = ("Issoire", "63500", 2019)

nom, code_postal, annee_d_ouverture = magasin
print(f"le magasin {nom} {code_postal} a été ouvert en {annee_d_ouverture}.")
# magasin[2] = 2020

scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)

occurance_4 = scores_satisfaction.count(4)
print(occurance_4)
index_5 = scores_satisfaction.index(5)
note_moyenne = sum(scores_satisfaction) / len(scores_satisfaction)
print(f"la moyenne est {note_moyenne:.2f}")

# Elle est particulièrement utile lorsqu'on veut protéger des données qui ne doivent pas changer accidentellement.