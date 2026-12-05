
# Systeme de reparation

Projet de simulation d'un processus de naissance et de mort
applique a un systeme de reparation de trois machines.

## Parametres

- Nombre de machines : 3
- Taux de panne : lambda = 0.2 / heure
- Taux de reparation : mu = 0.5 / heure
- Nombre initial d'equipes : 1
- Duree de simulation : 100 heures

## Fonctionnalites

- Construction de la matrice generatrice Q
- Calcul des probabilites stationnaires
- Calcul de la disponibilite
- Simulation sur 100 heures
- Comparaison entre une et deux equipes

## Installation

Installer les dependances :

```bash
pip install -r requirements.txt
```

## Execution

```bash
python main.py
```

## Technologies

- Python
- NumPy
- Matplotlib
