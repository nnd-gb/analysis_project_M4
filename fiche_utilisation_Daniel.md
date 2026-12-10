# Fiche d'utilisation — Livrables du bloc M4

## Fichiers à utiliser

- `analyse_m4.py` : relance l'analyse depuis le CSV de Nancy ;
- `resultats/moyennes_equipes_utilisees.csv` : copie contrôlée du tableau d'entrée ;
- `resultats/coordonnees_centree.csv` : coordonnées et qualité de représentation de l'ACP centrée ;
- `resultats/coordonnees_centree_reduite.csv` : mêmes informations pour l'ACP centrée-réduite ;
- `resultats/acp_equipes_centree.svg` et `acp_equipes_centree_reduite.svg` : figures à ouvrir ou intégrer aux slides ;
- `resultats/distances_equipes_standardisees.csv` : distances entre équipes ;
- `resultats/resultats_M4.json` : résultats numériques complets.

## Manipulation

Relancer depuis le dossier du projet avec l'environnement Python configuré :

```text
python analyse_m4.py
```

Le script lit uniquement `Données/student-performance-analysis-main/moyennes_equipes_v1.csv` et recrée les sorties. Il ne modifie ni la fiche d'hypothèses, ni le plan de travail, ni un rapport.

## Comment lire les résultats

- La carte centrée conserve les unités : une variable très dispersée peut dominer.
- La carte centrée-réduite donne le même poids initial aux cinq variables.
- Une distance faible signifie que deux profils d'équipe sont proches dans l'espace standardisé ; cela ne signifie pas que les étudiants individuels sont identiques.
- Les équipes comptent 8 lignes mais leurs tailles sont différentes ; une équipe de taille 2 ou 4 est une moyenne fragile.
- Les résultats Q14, du χ² et du retrait d'un étudiant extrême nécessitent le CSV individuel propre. Avec le fichier actuel, ils doivent rester mentionnés comme non calculables.

## À transmettre à l'équipe

Transmettre la synthèse, la figure centrée, le tableau des coordonnées et le JSON. Pour le rapport ou les slides, reprendre uniquement les chiffres du JSON et préciser qu'il s'agit de moyennes d'équipes. Ne pas présenter ces résultats comme une ACP individuelle.
