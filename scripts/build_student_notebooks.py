"""Derive practice handouts from the self-paced notebooks.

Run from any directory after installing requirements.txt:
    python scripts/build_student_notebooks.py

Lessons, example queries and exercise prompts are retained. Solution cells,
embedded solution assets and saved outputs are excluded from student notebooks.
"""

from copy import deepcopy
from pathlib import Path
import re

import nbformat


ROOT = Path(__file__).resolve().parents[1]


def student_copy(source, language):
    notebook = deepcopy(source)
    notebook.metadata["edition"] = "student"
    cells = []
    for cell in notebook.cells:
        if "solution" in cell.metadata.get("tags", []):
            continue
        if cell.cell_type == "markdown":
            # Also handle new collapsible solutions that have not yet been tagged.
            cell.source = re.sub(
                r"<details\b[^>]*>.*?</details>", "", cell.source,
                flags=re.DOTALL | re.IGNORECASE,
            ).strip()
            if not cell.source:
                continue
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None
            cell.metadata.pop("execution", None)
        cells.append(cell)
    notebook.cells = cells

    if language == "EN":
        replacements = {
            "examples, **✏️ Your turn** cells and collapsible worked solutions.":
                "examples and **✏️ Your turn** cells. No inline solutions are included.",
            "**Self-paced edition** — includes collapsible worked solutions.":
                "**Student edition** — complete the exercises and save your answers.",
            "Expected for every format: **8 triples and `True`**. Both address resources and their links must survive. Their serialized identifiers need not remain the same.":
                "For every format, record the triple count and the isomorphism result. Compare the blank-node identifiers before and after serialization.",
            "The worked solutions state their data choices explicitly:":
                "Use the following vocabulary choices for these exercises:",
            "The counting solution below is valid for a **linear,\nacyclic chain**, not for an arbitrary graph.":
                "For the distance calculation in 2.2.6b, assume a **linear,\nacyclic chain**, not an arbitrary graph.",
        }
    else:
        replacements = {
            "exécutables, cellules **✏️ À vous de jouer** et corrigés repliables.":
                "exécutables et cellules **✏️ À vous de jouer**. Aucun corrigé intégré n’est inclus.",
            "**Version en autonomie (Self-paced)** — avec corrigés repliables.":
                "**Version étudiant** — complétez les exercices et enregistrez vos réponses.",
            "Résultat attendu pour chaque format : **8 triplets et `True`**. Les deux ressources d’adresse et leurs liens doivent être conservés. Leurs identifiants sérialisés ne sont pas nécessairement identiques.":
                "Pour chaque format, notez le nombre de triplets et le résultat du test d’isomorphisme. Comparez les identifiants des nœuds anonymes avant et après sérialisation.",
            "Les corrigés explicitent leurs choix :":
                "Utilisez les choix de vocabulaire suivants :",
            "La solution par comptage ci-dessous est\nvalide pour une **chaîne linéaire et acyclique**, pas pour un graphe quelconque.":
                "Pour le calcul de distance de l’exercice 2.2.6b, supposez\nune **chaîne linéaire et acyclique**, pas un graphe quelconque.",
        }
    for old, new in replacements.items():
        matches = [cell for cell in notebook.cells if old in cell.source]
        if len(matches) != 1:
            raise ValueError(f"Expected exactly one {language} passage: {old!r}")
        matches[0].source = matches[0].source.replace(old, new)

    nbformat.validate(notebook)
    return notebook


def main():
    for language in ("EN", "FR"):
        source = ROOT / "notebooks" / f"Practice_{language}_SelfPaced.ipynb"
        target = ROOT / "notebooks" / f"Practice_{language}.ipynb"
        notebook = student_copy(nbformat.read(source, as_version=4), language)
        nbformat.write(notebook, target)
        print(f"Created {target.relative_to(ROOT)} ({len(notebook.cells)} cells)")


if __name__ == "__main__":
    main()
