# l'algorithme de préparation du thé

1/ prendre une bouilloire.  
2/ mettre de l'eau dans la bouilloire.  
3/ allumer la bouilloire.  
4/ prendre une tasse.  
5/ prendre un sachet de thé.  
6/ mettre le sachet de thé dans la tasse.  
7/ quand l'eau est chaude eteindre la bouilloire.  
8/ verser l'eau chaude dans la tasse.  
9/ quand la tasse est remplie aux 4/5 arreter de verser l'eau.  
10/ attendre 3mn que le thé soit infusé.  
11/ retirer le sachet de thé de la tasse.  
12/ (option) mettre un peu de sucre.  
13/ (option) mettre un peu de lait.  
14/ votre thé est prêt.  

## questions

question 1 : dans l'algorithme de sharaf certaines étapes sont ambigues comme par exemple l'étape entre l'étape 2 et 3 il ne précise pas qu'il faut mettre l'eau dans la bouilloire.

question 2 : l'algorithme ne peut aboutir, il y aura une erreur, par ex si je verse l'eau avant d'avoir pris la bouilloire l'eau ne pourra jamaiss être chaude.

question 3 : non, il faut alors ajouter "se proccurer du thé"

# Entrées, Traitement, sorties

## 1


| Element | contenu |
|---|---|
| entrees | prix_hors_taxe, taux_de_tva |
| traitement | prix_hors_taxe + prix_hors_taxe * taux_de_tva |
| sortie | prix_ttc |


## 2


| Element | contenu |  
|---|---|
| entrees | ventes(produit, quantite_vendue), produit_le_plus_vendu |  
| traitement | group by produit, order by quantité_vendue,  |  
| sortie | afficher produit_le_plus_vendu |


## 3


| Element | contenu |  
|---|---|
| entrees | ca_magasin, objectif_magasin |  
| traitement | if ca_magasin >= objectif_magasin alors affcher « Objectif atteint », sinon afficher « Objectif non atteint » |  
| sortie | statut : « Objectif atteint » ou « Objectif non atteint » |  


## question

dans le cas numero 2 la date sera aussi une donnée importante puisque l'on souhaite faire ressortir les meilleures ventes de la semained



# Écrire vos premiers pseudo-codes

## 1


DÉBUT
    LIRE prix_ht
    LIRE tva

    prix_ttc <- prix_ht + prix_ht * tva

    AFFICHER prix_ttc
FIN

## 2

DÉBUT
    ventes_sup_20 <- 0

    POUR chaque vente dans ventes
        SI vente >= 20 ALORS
            ventes_sup_20 <-  ventes_sup_20 + 1
        FIN SI
    FIN POUR

    afficher ventes_sup_20
FIN

## 3

DÉBUT
    ventes : liste des montants
    vente_la_plus_elevee <- 0

    POUR chaque vente dans ventes
        SI vente >= vente_la_plus_elevee ALORS
            vente_la_plus_elevee <- vente
        FIN SI
    FIN POUR
    
    AFFICHER vente_la_plus_elevee
FIN


## questions

la valeur pour initier la variable vente_la_plus_elevee est 0, si toutes les valeurs des ventes étaient négative alors cette variable resterait à 0

Pour l'exercice 1 les briques utilisées sont une sequence et deux variables  
pour l'exercice 2 deux variables, une boucle et une condition + une sequence 
pour l'exercice 3  deux variables, une boucle, une condition et une séquence  

# Dessiner un logigramme

DÉBUT
    LIRE montant_facture

    SI montant_facture >= 60
        livraison = 0
    SINON 
        SI ville = clermont-fd
            livraison = 3
        SINON 
            livraison = 6.50
        FIN SI
    FIN SI

    AFFICHER livraison
FIN

![alt text](../captures/logigramme_livraison.png)

## questions

1/ il y a deux losanges dans mon logigramme, l'une concerne le montant de la commande (>=60) et le nom de la ville (=clermont-fd)  
2/ 75€ à riom : livraison = 0, 40€ à clermont : livraison = 3, 40€ à Issoire : livraison = 6.50, soit si l'on veut le montant de la facture 75, 43 et 46.50  
3/ si le nom de la ville n'est pas écrit exactement comme dans la variable alors la livraison sera 6.50. C'est un problème de données.


# Vérifier un algorithme avec un tableau de suivi

| étapes | q | compteur | somme |
|---|---|---|---|
| init | 0 | 0 | 0 |
| tour 1 | 5 | 1 | 5 |
| tour 2 | 0 | 1 | 5 |
| tour 3 | 12 | 2 | 17 |
| tour 4 | 3 | 3 | 20 |
| tour 5 | 0 | 3 | 20 |
| tour 6 | 7 | 4 | 27 |


la valeur affiché sera "4 / 27"

cet algorithme calcul le nombre de ventes effectives et la quantité totale des ventes.


# validation
## A
1/ oui  
2/ noon, dans un losange  
3/ oui
4/ faux  

## B

DEBUT

    LIRE ventes(montant)
    LIRE objectif_magasin

    ca <- 0
    nbre_vente <- 0

    POUR vente DANS ventes
        ca <- ca + vente.montant
        nbre_vente <- nbre_vente + 1
    FIN POUR

    SI ca >= objectif_magasin
        AFFICHER "objectif atteint"
    SINON
        x <- objectif_magasin - ca
        AFFICHER "objectif non atteint, il manque ", x, "€"
    FIN SI

FIN



## logigramme


![alt text](../captures/logigramme_magasin.png)


| tour | montant | ca | nbre_vente |
|---|---|---|---|
| init | 0 | 0 | 0 |
| 1 | 45 | 45 | 1 |
| 2 | 120 | 165 | 2 |
| 3 | 30 | 195 | 3 |
| 4 | 80 | 275 | 4 |


300 - 275 = 25

objectif non atteint, il manque 25 €

| Je sais... | 0 à 3 |
|---|---|
| identifier entrées, traitement et sorties | 2 |
| écrire un pseudo-code avec une condition | 2 |
| écrire un pseudo-code avec une boucle | 2 |
| dessiner un logigramme | 2 |
| faire la trace d'un algorithme | 3 |