
# Rapport : Systeme de reparation

## Introduction

Ce projet consiste a etudier un systeme de reparation
compose de trois machines identiques.

L'objectif est de modeliser le systeme par un processus
de naissance et de mort, puis de simuler son evolution.

## 1. Modelisation

Le systeme est represente par quatre etats.
Chaque etat correspond au nombre de machines en panne.

Les pannes suivent un processus exponentiel de taux lambda = 0.2.
La reparation suit une loi exponentielle de taux mu = 0.5.

## 2. Matrice generatrice

La matrice Q est construite a partir des taux de panne
et des taux de reparation.

## 3. Simulation

Une simulation est realisee sur une duree de 100 heures.
Le programme enregistre les changements d'etat et genere
un graphique representant le nombre de machines en panne.

## 4. Analyse stationnaire

Les probabilites stationnaires sont calculees a partir
de l'equation pi Q = 0.

La disponibilite theorique avec une equipe est d'environ 59.82%.

## 5. Extension

Une deuxieme equipe de maintenance est ajoutee.
La disponibilite theorique devient environ 70.61%.

## Conclusion

L'ajout d'une equipe supplementaire permet d'ameliorer
la disponibilite du systeme de reparation.
