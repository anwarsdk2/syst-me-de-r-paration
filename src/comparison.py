
from src.model import construire_matrice_Q
from src.analysis import (
    probabilites_stationnaires,
    calculer_disponibilite
)


def comparer_equipes():

    print("\n===== COMPARAISON DES EQUIPES =====")

    for nombre_equipes in [1, 2]:

        Q = construire_matrice_Q(nombre_equipes)
        pi = probabilites_stationnaires(Q)

        disponibilite = calculer_disponibilite(pi)

        print(f"\nNombre d'equipes : {nombre_equipes}")
        print("Probabilites stationnaires :", pi)
        print(f"Disponibilite : {disponibilite * 100:.2f}%")
