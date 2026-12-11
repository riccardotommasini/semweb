# SPARQL + RDFLib — Semantic Web practice

Notebooks in English and French (Dix notebooks en français et en anglais).

| Practice / TD | Student / Étudiant | Self-paced / En autonomie | Solved / Corrigé |
|---|---|---|---|
| English | [Student](notebooks/Practice_EN.ipynb) | [Self-paced](notebooks/Practice_EN_SelfPaced.ipynb) | [Solved](notebooks/Practice_EN_Solved.ipynb) |
| Français | [Étudiant](notebooks/Practice_FR.ipynb) | [En autonomie](notebooks/Practice_FR_SelfPaced.ipynb) | [Corrigé](notebooks/Practice_FR_Solved.ipynb) |

| Wikidata homework / Devoir | Student / Étudiant | Solved / Corrigé |
|---|---|---|
| English | [Student](notebooks/Homework_Wikidata_EN.ipynb) | [Solved](notebooks/Homework_Wikidata_EN_Solved.ipynb) |
| Français | [Étudiant](notebooks/Homework_Wikidata_FR.ipynb) | [Corrigé](notebooks/Homework_Wikidata_FR_Solved.ipynb) |

Read-only HTML versions are in `previews/`.

## Run it

- **Easiest: GitHub Codespaces** — see [CODESPACES.md](CODESPACES.md) (EN/FR).
- **Locally** (Python 3.11+), keeping the whole repository together:

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m jupyter lab
```

Run cells from the top. Local practice and blank-node exercises work offline;
DBpedia needs `RUN_DBPEDIA = True` (section 2) and a working public endpoint.
The Wikidata homework uses the bundled snapshot in `sample_data/` by default
(`MODE = 'live'` queries Wikidata directly; data is CC0).

Maintainers: after editing the self-paced notebooks, regenerate the student copies with
`python scripts/build_student_notebooks.py`.
