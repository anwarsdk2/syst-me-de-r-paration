
# Modelisation du systeme de reparation

## 1. Description du systeme

Le systeme contient trois machines identiques.
Chaque machine peut tomber en panne selon une loi exponentielle
de parametre lambda = 0.2 par heure.

Une seule equipe assure la reparation.
Le temps de reparation suit une loi exponentielle
de parametre mu = 0.5 par heure.

Une machine reparee retourne en fonctionnement.

## 2. Definition des etats

L'etat i represente le nombre de machines en panne.

- Etat 0 : aucune machine en panne.
- Etat 1 : une machine en panne.
- Etat 2 : deux machines en panne.
- Etat 3 : trois machines en panne.

## 3. Transitions

Le taux de panne de l'etat i vers i+1 est :

(3-i) * lambda

Le taux de reparation de l'etat i vers i-1 est :

mu, lorsque i > 0, avec une seule equipe.

## 4. Matrice generatrice

Q =

[[-0.6,  0.6,  0,    0  ],
 [ 0.5, -0.9,  0.4,  0  ],
 [ 0,    0.5, -0.7,  0.2],
 [ 0,    0,    0.5, -0.5]]
