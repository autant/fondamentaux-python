# application 1

#print(chiffre_affaires)
#Traceback (most recent call last):
#  File "C:\Users\formation\projets\fondamentaux-python\exercices\g8_erreurs.py", line 3, in <module>
#    print(chiffre_affaires)
#          ^^^^^^^^^^^^^^^^
#NameError: name 'chiffre_affaires' is not defined
#c'est un problème de donnée


#int("deux")
#Traceback (most recent call last):
#  File "C:\Users\formation\projets\fondamentaux-python\exercices\g8_erreurs.py", line 12, in <module>
#    int("deux")
#    ~~~^^^^^^^^
#ValueError: invalid literal for int() with base 10: 'deux'
#c'est un problème de donnée

# "Total : " + 12
#Traceback (most recent call last):
#  File "C:\Users\formation\projets\fondamentaux-python\exercices\g8_erreurs.py", line 12, in <module>
#    "Total : " + 12
#    ~~~~~~~~~~~^~~~
#TypeError: can only concatenate str (not "int") to str
#erreur de code


#["Riom", "Issoire"][5]
#Traceback (most recent call last):
#  File "C:\Users\formation\projets\fondamentaux-python\exercices\g8_erreurs.py", line 20, in <module>
#    ["Riom", "Issoire"][5]
#    ~~~~~~~~~~~~~~~~~~~^^^
#IndexError: list index out of range
#c'est une erreur de code


#{"Riom": 279.1}["Clermont"]
#Traceback (most recent call last):
#  File "C:\Users\formation\projets\fondamentaux-python\exercices\g8_erreurs.py", line 29, in <module>
#    {"Riom": 279.1}["Clermont"]
#    ~~~~~~~~~~~~~~~^^^^^^^^^^^^
#KeyError: 'Clermont'
# c'est une erreur de code


#open("donnees/inexistant.csv")
#Traceback (most recent call last):
#  File "C:\Users\formation\projets\fondamentaux-python\exercices\g8_erreurs.py", line 37, in <module>
#    open("donnees/inexistant.csv")
#    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
#FileNotFoundError: [Errno 2] No such file or directory: 'donnees/inexistant.csv'
#erreur de données

# application 2

while True:
    try:
        saisie = input("entrez un prix :")
        prix = float(saisie.replace(",", "."))
        break
    except ValueError:
        print("ce n'est pas un prix valide")
print(f"le prix valide est {prix:.2f} €")

# cette solution accepte plus d'entrée que la fonction isdigit()

# Activité de fin de guide : convertir sans planter

lignes = [
    {"id": "V010", "quantite": "5", "prix": "0.90"},
    {"id": "V012", "quantite": "", "prix": "3.50"},
    {"id": "V027", "quantite": "deux", "prix": "1.50"},
    {"id": "V036", "quantite": "6", "prix": "5,80"},
    {"id": "V040", "quantite": "3", "prix": ""},
    {"id": "V053", "quantite": "-5", "prix": "2.10"},
    {"id": "V058", "quantite": "5", "prix": "5.80"},
]

def valider_prix(texte):
    """verrifie le prix"""
    if texte.strip() == "":
        raise ValueError("prix manquant")
    try:
        prix = float(texte.replace(",", "."))
    except ValueError:
        raise ValueError("prix non numerique")
    if prix <= 0:
        raise ValueError("prix negative ou nulle")

    return prix

def valider_quantite(texte):
    """verifie la quantité"""
    if texte.strip() == "":
        raise ValueError("quantite manquante")
    try:
        quantite = int(texte)
    except ValueError:
        raise ValueError("quantité non numérique")
    if quantite <= 0:

        raise ValueError("quantité inferieure ou egale à 0")

    return quantite

def nettoyer_ligne(ligne):
    """nettoie la ligne pour renvoyer un dictionnaire propre"""
    quantite = valider_quantite(ligne["quantite"])
    prix = valider_prix(ligne["prix"])
    montant = round(quantite * prix, 2)

    return {"id": ligne["id"], "quantite": quantite, "prix": prix, "montant": montant}

ventes_valides = []
rejets = []

for ligne in lignes:
    try:
        vente = nettoyer_ligne(ligne)
        ventes_valides.append(vente)
    except ValueError as erreur:
        rejets.append((ligne["id"], str(erreur)))



ca_total = 0
for vente in ventes_valides:
    ca_total += vente["montant"]

print(f"Lignes valides = {len(ventes_valides)} sur {len(lignes)}")
print(f"CA des lignes valides {ca_total:.2f} €")
print("Rejets : ")

for id, raison in rejets:
    print(f"- {id} : {raison}")