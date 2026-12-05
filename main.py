
from src.model import construire_matrice_Q, afficher_matrice_Q


def main():
    print("====================================")
    print(" SYSTEME DE REPARATION DES MACHINES")
    print("====================================")

    Q = construire_matrice_Q()

    afficher_matrice_Q(Q)


if __name__ == "__main__":
    main()
