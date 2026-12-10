# Synthèse — Travail réalisé pour le bloc M4 

## Sources utilisées

Le traitement a été réalisé directement à partir de `Données/student-performance-analysis-main/moyennes_equipes_v1.csv`, fourni par Nancy, et des règles de `Données/Feuille de référence - Hypothèses seuils et conditions de validité.pdf`. Le plan de travail attribue à M4 l'ACP centrée des équipes, la fragilité des petites équipes, Q14 et la démonstration de non-validité du χ².

Le CSV comporte **8 équipes** et un effectif cumulé de **32 étudiants** : Team 1 : 4, Team 2 : 5, Team 3 : 4, Team 4 : 4, Team 5 : 4, Team 6 : 5, Team 7 : 4, Team 8 : 2. Il s'agit d'un fichier agrégé : chaque ligne est une équipe et Q4, Q5, Q13, Q15 et Q19 sont déjà des moyennes.

## Analyses effectivement réalisées

1. Lecture et contrôle du CSV : colonnes, effectifs et variables quantitatives.
2. ACP centrée : retrait de la moyenne de chaque colonne, matrice de covariance Σ, valeurs propres, parts d'inertie, coordonnées F et qualité de représentation sur les deux premiers axes.
3. ACP centrée-réduite : standardisation des cinq variables, matrice de corrélation R, valeurs propres, parts d'inertie, coordonnées et qualité de représentation.
4. Distances euclidiennes entre équipes dans l'espace des cinq variables standardisées.
5. Vérification des limites : l'ACP porte sur **8 équipes**, donc au plus 7 axes non nuls ; elle est exploratoire et ne doit pas être transposée directement aux étudiants.

## Résultats numériques

- ACP centrée : F1 explique **80.12 %** et F2 **13.28 %** de l'inertie.
- ACP centrée-réduite : F1 explique **47.96 %** et F2 **31.50 %**.
- En ACP centrée, la variable ayant la plus grande variance est **Q4** ; elle peut donc peser davantage dans les axes en raison de son unité et de sa dispersion.

## Ce qui ne peut pas être calculé avec ce CSV

- Q14 nécessite les réponses individuelles et Q19 individuel par modalité ; elles ne figurent pas dans le fichier.
- Le tableau Q14 × Q6 et ses effectifs théoriques ne peuvent donc pas être reconstruit.
- La fragilité demandée par le plan consiste à retirer l'étudiant le plus extrême dans chaque équipe. Les observations individuelles manquent : on ne peut pas produire honnêtement ce déplacement de moyenne ni un écart-type intra-équipe à partir des seules moyennes.

Ces éléments sont signalés comme **non calculables**, et aucun résultat inventé n'est présenté.
