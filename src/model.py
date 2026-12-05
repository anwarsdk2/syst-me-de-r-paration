
import numpy as np

# Parametres du systeme
N = 3
LAMBDA = 0.2  # Taux de panne par heure
MU = 0.5      # Taux de reparation par heure


def construire_matrice_Q(nombre_equipes=1):
    """
    Construit la matrice generatrice Q.
    Etat i = nombre de machines en panne.
    """
    Q = np.zeros((N + 1, N + 1))

    for i in range(N + 1):

        # Taux de panne
        if i < N:
            Q[i, i + 1] = (N - i) * LAMBDA

        # Taux de reparation
        if i > 0:
            Q[i, i - 1] = min(i, nombre_equipes) * MU

        # Diagonale
        Q[i, i] = -np.sum(Q[i])

    return Q


def afficher_matrice(Q):
    print("\nMatrice generatrice Q :")
    print(Q)
