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
| entrees | ventes(produit, quantite_vendue) |  
| traitement | group by produit, order by quantité_vendue |  
| sortie | produit_le_plus_vendu |


## 3


| Element | contenu |  
|---|---|
| entrees | ca_magasin, objectif_magasin |  
| traitement | if ca_magasin >= objectif_magasin alors afficher « Objectif atteint », sinon afficher « Objectif non atteint » |  
| sortie | statut : « Objectif atteint » ou « Objectif non atteint » |  


## question

Ce qui pourrait poser problème dans le cas 2 c'est d'obtenir les données de vente uniquement de la semaine si les dates ne font pas partie des données enregistrées.