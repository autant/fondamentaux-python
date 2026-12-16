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
    for vente in ventes:
        groupe = vente[cle]
        if groupe in compteur:
            compteur[groupe] += 1
        else:
            compteur[groupe] = 1
    return compteur


def valeurs_distinctes(ventes, cle):
    valeurs = set()
    for vente in ventes:
        valeurs.add(vente[cle])
    return valeurs

print(compter_par(ventes, "magasin"))
print(valeurs_distinctes(ventes, "magasin"))

print(compter_par(ventes, "jour"))
print(valeurs_distinctes(ventes, "jour"))

print(compter_par(ventes, "produit"))
print(valeurs_distinctes(ventes, "produit"))

# une fois la fonction ecrite, une seul ligne permet de l'appeler.

# Activité de fin de guide : la boîte à outils d'analyse
print("Activité de fin de guide")

def calculer_montant(quantité, prix):
    """renvoie le montant d'une vente arrondi à 2 décimales"""
    montant = quantité * prix
    return round(montant, 2)

def ajouter_montants(ventes):
    """ajoute la clé montant à chaque vente et renvoie la liste"""
    for vente in ventes:
        vente["montant"] = calculer_montant(vente["quantite"], vente["prix"])
    return ventes

def ca_total(ventes):
    """Renvoie la somme des montants d'une liste de ventes."""
    total = 0
    for vente in ventes:
        total += vente["montant"]
    return round(total, 2)


def ca_par(ventes, cle):
    """Renvoie un dictionnaire {groupe: chiffre d'affaires} regroupé selon la colonne cle."""
    resultats = {}
    for vente in ventes:
        groupe = vente[cle]
        if groupe not in resultats:
            resultats[groupe] = 0
            resultats[groupe] += vente["montant"]
    for groupe in resultats:
        resultats[groupe] = round(resultats[groupe], 2)
    return resultats

def top(dictionnaire, n=3):
    classement = sorted(dictionnaire.items(), key=lambda couple: couple[1], reverse=True)
    return classement[:n]

# pour la fonction suivante on va utiliser la fonction statut_objectif(ca, objectif) defini plus haut

def afficher_rapport(ventes, objectif):
    """affiche le CA total, le CA par magasin avec le statut de chaque magasin, et le top 3 des produits."""
    print(f"le CA total est {ca_total(ventes)} €")

    print("CA par magasin")
    magasins = ca_par(ventes, "magasin")
    for magasin, ca in magasins.items():
        statut = statut_objectif(ca, objectif[magasin])
        print(f"{magasin} : {ca:.2f} € — objectif {statut}")

    print("Top produits")
    produits = ca_par(ventes, "produit")
    for produit, ca in top(produits):
        print(f"{produit} : {ca:.2f} €")

def main():
    """prépare la liste ventes et affiche le rapport"""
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

    objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}

    ventes = ajouter_montants(ventes)
    afficher_rapport(ventes, objectifs)


main()