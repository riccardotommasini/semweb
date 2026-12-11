# SPARQL + RDFLib

Ten notebooks in English and French. Practice has three editions:
**Student** (lessons and exercises without inline solutions), **Self-paced**
(the guided notebook with collapsible solutions), and **Solved** (completed
exercises). Wikidata homework has separate student and solved editions.

Dix notebooks en français et en anglais. Le TD propose trois versions :
**Étudiant** (leçons et exercices sans corrigés intégrés), **En autonomie /
Self-paced** (le notebook guidé avec corrigés repliables) et **Corrigé**
(exercices complétés). Le devoir Wikidata dispose de versions étudiant et corrigée.

| Practice / TD | Student / Étudiant | Self-paced / En autonomie | Solved / Corrigé |
|---|---|---|---|
| English | [Student](notebooks/Practice_EN.ipynb) | [Self-paced](notebooks/Practice_EN_SelfPaced.ipynb) | [Solved](notebooks/Practice_EN_Solved.ipynb) |
| Français | [Étudiant](notebooks/Practice_FR.ipynb) | [En autonomie](notebooks/Practice_FR_SelfPaced.ipynb) | [Corrigé](notebooks/Practice_FR_Solved.ipynb) |

| Wikidata homework / Devoir | Student / Étudiant | Solved / Corrigé |
|---|---|---|
| English | [Student](notebooks/Homework_Wikidata_EN.ipynb) | [Solved](notebooks/Homework_Wikidata_EN_Solved.ipynb) |
| Français | [Étudiant](notebooks/Homework_Wikidata_FR.ipynb) | [Corrigé](notebooks/Homework_Wikidata_FR_Solved.ipynb) |

Keep the whole repository together: RDF data and graph images are loaded from
files. Student notebooks have no saved outputs. Teaching examples and exercise
prompts remain intact. Graph solutions appear in the self-paced and solved editions.

Conservez tout le dépôt : les données RDF et les images sont chargées depuis des
fichiers. Les notebooks étudiants ne contiennent aucun résultat enregistré ; les
exemples pédagogiques et les consignes sont conservés.

- [English guide and notebook links](README_EN.md)
- [Guide français et liens vers les notebooks](README_FR.md)
- [Validation / Vérifications](VALIDATION.md)

## Read-only previews / Aperçus en lecture seule

| | English | Français |
|---|---|---|
| Practice / Pratique | [Student](previews/Practice_EN.html) · [Self-paced](previews/Practice_EN_SelfPaced.html) · [Solved](previews/Practice_EN_Solved.html) | [Étudiant](previews/Practice_FR.html) · [En autonomie](previews/Practice_FR_SelfPaced.html) · [Corrigé](previews/Practice_FR_Solved.html) |
| Wikidata homework / Devoir Wikidata | [Student](previews/Homework_Wikidata_EN.html) · [Solved](previews/Homework_Wikidata_EN_Solved.html) | [Étudiant](previews/Homework_Wikidata_FR.html) · [Corrigé](previews/Homework_Wikidata_FR_Solved.html) |

After editing the self-paced notebooks, regenerate the student practice copies
with `python scripts/build_student_notebooks.py`. This replaces the generated
student files; preserve submitted student work separately.
