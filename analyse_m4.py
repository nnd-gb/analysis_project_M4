"""Analyse du bloc M4 à partir du CSV fourni par Nancy.

Ce fichier ne reconstruit pas les réponses individuelles : le CSV source
contient déjà une ligne par équipe et des moyennes. Les analyses impossibles
à partir de ces agrégats sont signalées dans les fiches produites.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).parent
SOURCE = ROOT / "Données" / "student-performance-analysis-main" / "moyennes_equipes_v1.csv"
OUT = ROOT / "resultats"
OUT.mkdir(exist_ok=True)
VARIABLES = ["Q4", "Q5", "Q13", "Q15", "Q19"]


def mean(values: list[float]) -> float:
    return sum(values) / len(values)


def sd(values: list[float]) -> float:
    m = mean(values)
    return math.sqrt(sum((value - m) ** 2 for value in values) / (len(values) - 1))


def jacobi_symmetric(matrix: list[list[float]]) -> tuple[list[float], list[list[float]]]:
    """Valeurs/vecteurs propres d'une petite matrice symétrique."""
    a = [row[:] for row in matrix]
    n = len(a)
    vectors = [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(10000):
        p, q, largest = 0, 1, 0.0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(a[i][j]) > largest:
                    largest, p, q = abs(a[i][j]), i, j
        if largest < 1e-12:
            break
        angle = 0.5 * math.atan2(2 * a[p][q], a[q][q] - a[p][p])
        c, s = math.cos(angle), math.sin(angle)
        for i in range(n):
            if i not in (p, q):
                aip, aiq = a[i][p], a[i][q]
                a[i][p] = a[p][i] = c * aip - s * aiq
                a[i][q] = a[q][i] = s * aip + c * aiq
        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        a[p][p] = c * c * app - 2 * s * c * apq + s * s * aqq
        a[q][q] = s * s * app + 2 * s * c * apq + c * c * aqq
        a[p][q] = a[q][p] = 0.0
        for i in range(n):
            vip, viq = vectors[i][p], vectors[i][q]
            vectors[i][p] = c * vip - s * viq
            vectors[i][q] = s * vip + c * viq
    values = [a[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda i: values[i], reverse=True)
    return [values[i] for i in order], [[vectors[row][i] for i in order] for row in range(n)]


def load_rows() -> list[dict[str, object]]:
    with SOURCE.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        row["n"] = int(row["n"])
        for variable in VARIABLES:
            row[variable] = float(row[variable])
    return rows


def pca(rows: list[dict[str, object]], standardized: bool) -> dict[str, object]:
    x = [[float(row[var]) for var in VARIABLES] for row in rows]
    means = [mean([row[col] for row in x]) for col in range(len(VARIABLES))]
    centered = [[row[col] - means[col] for col in range(len(VARIABLES))] for row in x]
    scales = [sd([row[col] for row in x]) if standardized else 1.0 for col in range(len(VARIABLES))]
    transformed = [[centered[row][col] / scales[col] for col in range(len(VARIABLES))] for row in range(len(x))]
    matrix = [[sum(row[i] * row[j] for row in transformed) / (len(rows) - 1)
               for j in range(len(VARIABLES))] for i in range(len(VARIABLES))]
    values, vectors = jacobi_symmetric(matrix)
    scores = [[sum(row[j] * vectors[j][axis] for j in range(len(VARIABLES)))
               for axis in range(len(VARIABLES))] for row in transformed]
    total = sum(values)
    qlt = [sum(score * score for score in row[:2]) / sum(score * score for score in row) for row in scores]
    return {
        "means": means, "scales": scales, "matrix": matrix,
        "eigenvalues": values, "explained": [value / total for value in values],
        "vectors": vectors, "scores": scores, "qlt_axis_1_2": qlt,
    }


def write_team_table(rows: list[dict[str, object]]) -> None:
    fields = ["equipe", "n"] + VARIABLES
    with (OUT / "moyennes_equipes_utilisees.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def write_scores(rows: list[dict[str, object]], result: dict[str, object], name: str) -> None:
    fields = ["equipe", "n", "F1", "F2", "qlt_F1_F2"]
    with (OUT / f"coordonnees_{name}.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row, score, qlt in zip(rows, result["scores"], result["qlt_axis_1_2"]):
            writer.writerow({"equipe": row["equipe"], "n": row["n"], "F1": score[0], "F2": score[1], "qlt_F1_F2": qlt})


def write_distances(rows: list[dict[str, object]], standardized: dict[str, object]) -> None:
    # Les distances sont calculées dans l'espace des cinq variables standardisées.
    x = [[float(row[var]) for var in VARIABLES] for row in rows]
    x = [[(row[col] - mean([item[col] for item in x])) / sd([item[col] for item in x])
          for col in range(len(VARIABLES))] for row in x]
    distances = [[math.sqrt(sum((x[i][col] - x[j][col]) ** 2 for col in range(len(VARIABLES))))
                  for j in range(len(rows))] for i in range(len(rows))]
    with (OUT / "distances_equipes_standardisees.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["equipe"] + [row["equipe"] for row in rows])
        for label, values in zip([row["equipe"] for row in rows], distances):
            writer.writerow([label] + values)


def write_svg(rows: list[dict[str, object]], result: dict[str, object], path: Path, title: str) -> None:
    scores = result["scores"]
    xs = [score[0] for score in scores]
    ys = [score[1] for score in scores]
    xmin, xmax = min(xs), max(xs)
    ymin, ymax = min(ys), max(ys)
    padx = (xmax - xmin or 1) * 0.18
    pady = (ymax - ymin or 1) * 0.18
    xmin, xmax, ymin, ymax = xmin - padx, xmax + padx, ymin - pady, ymax + pady

    def point(x: float, y: float) -> tuple[float, float]:
        return 80 + (x - xmin) / (xmax - xmin) * 620, 420 - (y - ymin) / (ymax - ymin) * 340

    body = [f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="500" viewBox="0 0 760 500">',
            f'<title>{title}</title><rect width="100%" height="100%" fill="white"/>',
            '<line x1="80" y1="420" x2="700" y2="420" stroke="#888"/><line x1="80" y1="80" x2="80" y2="420" stroke="#888"/>',
            '<text x="380" y="475" text-anchor="middle" font-family="Arial">F1</text>',
            '<text x="18" y="250" transform="rotate(-90 18 250)" text-anchor="middle" font-family="Arial">F2</text>']
    zero_x, zero_y = point(0, 0)
    body += [f'<line x1="{zero_x:.1f}" y1="80" x2="{zero_x:.1f}" y2="420" stroke="#ddd"/>',
             f'<line x1="80" y1="{zero_y:.1f}" x2="700" y2="{zero_y:.1f}" stroke="#ddd"/>']
    for row, score in zip(rows, scores):
        px, py = point(score[0], score[1])
        body.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="#2563eb"/><text x="{px + 9:.1f}" y="{py + 4:.1f}" font-family="Arial" font-size="13">{row["equipe"]}</text>')
    body.append('</svg>')
    path.write_text("\n".join(body), encoding="utf-8")


def write_fiches(rows: list[dict[str, object]], centered: dict[str, object], reduced: dict[str, object]) -> None:
    sizes = ", ".join(f"{row['equipe']} : {row['n']}" for row in rows)
    total_n = sum(row["n"] for row in rows)
    center_pct = [value * 100 for value in centered["explained"]]
    reduced_pct = [value * 100 for value in reduced["explained"]]
    largest_variance = max(range(len(VARIABLES)), key=lambda index: centered["matrix"][index][index])
    fiche = f"""# Synthèse — Travail réalisé pour le bloc M4 de Daniel

## Sources utilisées

Le traitement a été réalisé directement à partir de `Données/student-performance-analysis-main/moyennes_equipes_v1.csv`, fourni par Nancy, et des règles de `Données/Feuille de référence - Hypothèses seuils et conditions de validité.pdf`. Le plan de travail attribue à M4 l'ACP centrée des équipes, la fragilité des petites équipes, Q14 et la démonstration de non-validité du χ².

Le CSV comporte **{len(rows)} équipes** et un effectif cumulé de **{total_n} étudiants** : {sizes}. Il s'agit d'un fichier agrégé : chaque ligne est une équipe et Q4, Q5, Q13, Q15 et Q19 sont déjà des moyennes.

## Analyses effectivement réalisées

1. Lecture et contrôle du CSV : colonnes, effectifs et variables quantitatives.
2. ACP centrée : retrait de la moyenne de chaque colonne, matrice de covariance Σ, valeurs propres, parts d'inertie, coordonnées F et qualité de représentation sur les deux premiers axes.
3. ACP centrée-réduite : standardisation des cinq variables, matrice de corrélation R, valeurs propres, parts d'inertie, coordonnées et qualité de représentation.
4. Distances euclidiennes entre équipes dans l'espace des cinq variables standardisées.
5. Vérification des limites : l'ACP porte sur **8 équipes**, donc au plus 7 axes non nuls ; elle est exploratoire et ne doit pas être transposée directement aux étudiants.

## Résultats numériques

- ACP centrée : F1 explique **{center_pct[0]:.2f} %** et F2 **{center_pct[1]:.2f} %** de l'inertie.
- ACP centrée-réduite : F1 explique **{reduced_pct[0]:.2f} %** et F2 **{reduced_pct[1]:.2f} %**.
- En ACP centrée, la variable ayant la plus grande variance est **{VARIABLES[largest_variance]}** ; elle peut donc peser davantage dans les axes en raison de son unité et de sa dispersion.

## Ce qui ne peut pas être calculé avec ce CSV

- Q14 nécessite les réponses individuelles et Q19 individuel par modalité ; elles ne figurent pas dans le fichier.
- Le tableau Q14 × Q6 et ses effectifs théoriques ne peuvent donc pas être reconstruit.
- La fragilité demandée par le plan consiste à retirer l'étudiant le plus extrême dans chaque équipe. Les observations individuelles manquent : on ne peut pas produire honnêtement ce déplacement de moyenne ni un écart-type intra-équipe à partir des seules moyennes.

Ces éléments sont signalés comme **non calculables**, et aucun résultat inventé n'est présenté.
"""
    (ROOT / "synthese_traitements_Daniel.md").write_text(fiche, encoding="utf-8")

    usage = f"""# Fiche d'utilisation — Livrables du bloc M4

## Fichiers à utiliser

- `analyse_m4_daniel.py` : relance l'analyse depuis le CSV de Nancy ;
- `resultats/moyennes_equipes_utilisees.csv` : copie contrôlée du tableau d'entrée ;
- `resultats/coordonnees_centree.csv` : coordonnées et qualité de représentation de l'ACP centrée ;
- `resultats/coordonnees_centree_reduite.csv` : mêmes informations pour l'ACP centrée-réduite ;
- `resultats/acp_equipes_centree.svg` et `acp_equipes_centree_reduite.svg` : figures à ouvrir ou intégrer aux slides ;
- `resultats/distances_equipes_standardisees.csv` : distances entre équipes ;
- `resultats/resultats_M4.json` : résultats numériques complets.

## Manipulation

Relancer depuis le dossier du projet avec l'environnement Python configuré :

```text
python analyse_m4_daniel.py
```

Le script lit uniquement `Données/student-performance-analysis-main/moyennes_equipes_v1.csv` et recrée les sorties. Il ne modifie ni la fiche d'hypothèses, ni le plan de travail, ni un rapport.

## Comment lire les résultats

- La carte centrée conserve les unités : une variable très dispersée peut dominer.
- La carte centrée-réduite donne le même poids initial aux cinq variables.
- Une distance faible signifie que deux profils d'équipe sont proches dans l'espace standardisé ; cela ne signifie pas que les étudiants individuels sont identiques.
- Les équipes comptent {len(rows)} lignes mais leurs tailles sont différentes ; une équipe de taille 2 ou 4 est une moyenne fragile.
- Les résultats Q14, du χ² et du retrait d'un étudiant extrême nécessitent le CSV individuel propre. Avec le fichier actuel, ils doivent rester mentionnés comme non calculables.

## À transmettre à l'équipe

Transmettre la synthèse, la figure centrée, le tableau des coordonnées et le JSON. Pour le rapport ou les slides, reprendre uniquement les chiffres du JSON et préciser qu'il s'agit de moyennes d'équipes. Ne pas présenter ces résultats comme une ACP individuelle.
"""
    (ROOT / "fiche_utilisation_Daniel.md").write_text(usage, encoding="utf-8")


def main() -> None:
    rows = load_rows()
    centered = pca(rows, standardized=False)
    reduced = pca(rows, standardized=True)
    write_team_table(rows)
    write_scores(rows, centered, "centree")
    write_scores(rows, reduced, "centree_reduite")
    write_distances(rows, reduced)
    write_svg(rows, centered, OUT / "acp_equipes_centree.svg", "ACP centrée des équipes")
    write_svg(rows, reduced, OUT / "acp_equipes_centree_reduite.svg", "ACP centrée-réduite des équipes")
    result = {"source": str(SOURCE), "n_equipes": len(rows), "n_etudiants": sum(row["n"] for row in rows),
              "equipes": rows, "acp_centree": centered, "acp_centree_reduite": reduced,
              "q14_q6_chi2": "non calculable : données individuelles absentes",
              "fragilite_individuelle": "non calculable : données individuelles absentes"}
    (OUT / "resultats_M4.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    write_fiches(rows, centered, reduced)
    print(f"Analyse terminée : {len(rows)} équipes, {sum(row['n'] for row in rows)} étudiants agrégés.")


if __name__ == "__main__":
    main()
