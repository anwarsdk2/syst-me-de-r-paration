
# Parametres du systeme
N = 3
LAMBDA = 0.2
MU = 0.5


def construire_matrice_Q():
    """
    Construction de la matrice generatrice Q
    pour un systeme de 3 machines.
    """

    Q = []

    for i in range(N + 1):
        ligne = [0.0] * (N + 1)

        # Taux de panne
        if i < N:
            ligne[i + 1] = (N - i) * LAMBDA

        # Taux de reparation
        if i > 0:
            ligne[i - 1] = MU

        # Diagonale
        ligne[i] = -sum(ligne)

        Q.append(ligne)

    return Q


def afficher_matrice(Q):
    print("\nMatrice generatrice Q :\n")

    for ligne in Q:
        print(["{:.2f}".format(x) for x in ligne])
