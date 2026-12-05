
from src.model import construire_matrice_Q, afficher_matrice
from src.analysis import (
    probabilites_stationnaires,
    afficher_analyse
)
from src.simulation import afficher_simulation
from src.comparison import comparer_equipes


def main():

    print("===================================")
    print(" SYSTEME DE REPARATION")
    print(" Processus de naissance et de mort")
    print("===================================")

    # Partie 1 : Modelisation
    Q = construire_matrice_Q(nombre_equipes=1)
    afficher_matrice(Q)

    # Partie 2 : Analyse stationnaire
    pi = probabilites_stationnaires(Q)
    afficher_analyse(pi)

    # Partie 3 : Simulation sur 100 heures
    afficher_simulation(duree=100, nombre_equipes=1)

    # Partie 4 : Comparaison avec deux equipes
    comparer_equipes()


if __name__ == "__main__":
    main()
