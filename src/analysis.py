
import numpy as np


def probabilites_stationnaires(Q):
    """
    Calcule les probabilites stationnaires pi.
    On resout pi Q = 0 avec somme(pi) = 1.
    """
    A = Q.T.copy()
    b = np.zeros(Q.shape[0])

    A[-1, :] = 1
    b[-1] = 1

    pi = np.linalg.solve(A, b)

    return pi


def calculer_disponibilite(pi, nombre_machines=3):
    """
    Calcule la disponibilite moyenne du systeme.
    """
    disponibilite = 0

    for i, probabilite in enumerate(pi):
        machines_en_marche = nombre_machines - i
        disponibilite += probabilite * machines_en_marche

    return disponibilite / nombre_machines


def afficher_analyse(pi):
    print("\nProbabilites stationnaires :")

    for i, p in enumerate(pi):
        print(f"Etat {i} : {p:.4f}")

    disponibilite = calculer_disponibilite(pi)

    print(f"\nDisponibilite : {disponibilite * 100:.2f}%")
