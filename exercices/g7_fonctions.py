# application 1
def appliquer_remise(montant, taux=10):
    """cette fonction calcul le prix après la remise"""
    return round(montant - montant * taux / 100)
print(appliquer_remise(59.40,))
print(appliquer_remise(59.40, 25))

def nettoyer_texte(texte):
    texte.strip().capitalize()
    return texte
print(nettoyer_texte("   riom"))
print(nettoyer_texte("MIEL DE MONTAGNE"))

def evolution(avant, apres):
    taux_evolution = (apres - avant) / avant * 100
    return taux_evolution
print(f"{evolution(377.5, 412.0):.2f} %")

# application 2

def statut_objectif(ca, objectif):
    if ca >= objectif:
        statut = "atteint"
    elif ca >= objectif * 90 / 100:
        statut = "presque atteint"
    else:
        statut = "non atteint"
    return statut

clermont = statut_objectif(377.50, 350)
riom = statut_objectif(279.10, 300)
issoire = statut_objectif(276.50, 320)

print(f"Clermont : objectif {clermont}")
print(f"Riom : objectif {riom}")
print(f"Issoire : objectif {issoire}")

compteur = 0
if clermont == "atteint":
    compteur += 1
if riom == "atteint":
    compteur += 1
if issoire == "atteint":
    compteur += 1
print(f"le nombre de magasin ayant atteint leur objectif est de {compteur}")

# si dans la fonction on remplace return par un print alors on perd la valeur de statut.
# la fonction qui renvoie un resultat est plus interessante car on peut le réutiliser dans le code.

# application 3

#TVA = 5.5
#
#def prix_ttc(prix_ht):
#    montant_tva = prix_ht * TVA / 100
#    return prix_ht + montant_tva
#
#print(prix_ttc(20))
#print(TVA)
#print(montant_tva)

# l'erreur renvoyée est : NameError: name 'montant_tva' is not defined

total = 0
def modifier_total():
    total = 100

modifier_total()
print(total)

# total garde la valeur 0

# La portée locale protège les variables du reste du programme
# contre les modifications accidentelles.
# Elle permet d'utiliser le même nom de variable dans plusieurs
# fonctions sans créer de conflit et limite les risques d'erreurs.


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

def compter_par(ventes, cle):
    compteur = {}