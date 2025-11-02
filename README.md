# SmartPocket

Application Streamlit pour apprendre à gérer son argent de poche.

## Objectif du projet

- Permettre à un jeune de voir son budget du mois.
- Ajouter les revenus (argent des parents + argent gagné).
- Ajouter des dépenses par catégorie.
- Voir en temps réel ce qu’il reste à dépenser.
- Calculer en combien de temps il peut acheter un objet.

## Fonctionnalités

1. **Budget du mois**
   - Saisie de l’argent donné par les parents.
   - Saisie de l’argent gagné soi-même.
   - Calcul automatique du budget du mois.

2. **Dépenses**
   - Ajout d’une dépense avec catégorie : Sorties, Abonnements, Autre.
   - Description facultative.
   - Boutons : ajouter, supprimer la dernière, réinitialiser.
   - Calcul automatique :
     - Dépenses totales = sorties + abonnements + autre
     - Reste à dépenser = budget du mois – dépenses totales

3. **Objectif d’achat**
   - Saisie du prix de l’objet.
   - Saisie de ce qu’on peut mettre de côté chaque mois.
   - Calcul du nombre de mois et estimation en jours.

## Installation

```bash
pip install streamlit pandas