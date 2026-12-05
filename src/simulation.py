
import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path

from src.model import N, LAMBDA, MU


def simuler(duree=100, nombre_equipes=1):
    temps = 0.0
    etat = 0

    temps_simulation = [0.0]
    etats = [etat]

    while temps < duree:

        # Taux de panne et de reparation
        taux_panne = (N - etat) * LAMBDA
        taux_reparation = min(etat, nombre_equipes) * MU

        taux_total = taux_panne + taux_reparation

        if taux_total == 0:
            break

        # Temps avant le prochain evenement
        attente = np.random.exponential(1 / taux_total)
        temps_suivant = temps + attente

        if temps_suivant > duree:
            break

        # Choix de l'evenement
        hasard = np.random.random()

        if hasard < taux_panne / taux_total:
            etat += 1
        else:
            etat -= 1

        temps = temps_suivant

        temps_simulation.append(temps)
        etats.append(etat)

    temps_simulation.append(duree)
    etats.append(etat)

    return temps_simulation, etats


def afficher_simulation(duree=100, nombre_equipes=1):
    temps, etats = simuler(duree, nombre_equipes)

    plt.figure(figsize=(10, 5))
    plt.step(temps, etats, where="post")

    plt.xlabel("Temps (heures)")
    plt.ylabel("Nombre de machines en panne")
    plt.title(f"Simulation sur {duree} heures - {nombre_equipes} equipe(s)")
    plt.yticks(range(N + 1))
    plt.grid(True)

    dossier = Path("results/graphs")
    dossier.mkdir(parents=True, exist_ok=True)

    plt.savefig(dossier / "simulation.png")
    plt.show()

    # Sauvegarde des donnees
    dossier_data = Path("results/data")
    dossier_data.mkdir(parents=True, exist_ok=True)

    with open(dossier_data / "simulation.csv", "w", newline="") as fichier:
        writer = csv.writer(fichier)
        writer.writerow(["Temps", "Machines_en_panne"])

        for t, e in zip(temps, etats):
            writer.writerow([t, e])

    print("\nSimulation terminee.")
    print("Graphique : results/graphs/simulation.png")
    print("Donnees : results/data/simulation.csv")
