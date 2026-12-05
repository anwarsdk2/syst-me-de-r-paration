
# Analyse du systeme

## 1. Probabilites stationnaires

Les probabilites stationnaires sont obtenues en resolvant :

pi * Q = 0

avec :

Somme(pi_i) = 1

## 2. Disponibilite

La disponibilite represente la proportion moyenne
de machines en fonctionnement.

Formule :

A = Somme [pi_i * (3-i)/3]

## 3. Resultat theorique

Pour une seule equipe de reparation :

- Etat 0 : environ 0.2822
- Etat 1 : environ 0.3386
- Etat 2 : environ 0.2710
- Etat 3 : environ 0.1084

Disponibilite theorique : environ 59.82%.

## 4. Extension : deux equipes

Avec deux equipes, le taux de reparation de l'etat i devient :

min(i, 2) * mu

La disponibilite theorique est environ 70.61%.

## 5. Conclusion

L'ajout d'une deuxieme equipe augmente la capacite
de reparation et ameliore la disponibilite du systeme.
