# Semantic Web practice and Wikidata homework

This revision includes student, self-paced and solved practice editions in English
and French, plus student and solved Wikidata homework.
**Extract the whole package**: the notebooks deliberately load RDF from files.

| Notebook | Student edition | Self-paced edition | Solved edition |
|---|---|---|---|
| Practice, English | [Practice_EN](notebooks/Practice_EN.ipynb) | [Practice_EN_SelfPaced](notebooks/Practice_EN_SelfPaced.ipynb) | [Practice_EN_Solved](notebooks/Practice_EN_Solved.ipynb) |
| Practice, French | [Practice_FR](notebooks/Practice_FR.ipynb) | [Practice_FR_SelfPaced](notebooks/Practice_FR_SelfPaced.ipynb) | [Practice_FR_Solved](notebooks/Practice_FR_Solved.ipynb) |
| Wikidata homework, English | [Homework_Wikidata_EN](notebooks/Homework_Wikidata_EN.ipynb) | — | [Homework_Wikidata_EN_Solved](notebooks/Homework_Wikidata_EN_Solved.ipynb) |
| Wikidata homework, French | [Homework_Wikidata_FR](notebooks/Homework_Wikidata_FR.ipynb) | — | [Homework_Wikidata_FR_Solved](notebooks/Homework_Wikidata_FR_Solved.ipynb) |

Student notebooks contain no inline solution blocks or saved outputs. The
self-paced practice keeps the original collapsible solutions; solved editions
contain completed exercises. [Read-only HTML previews](README.md#read-only-previews--aperçus-en-lecture-seule)
are also included.

## Start

Use Python 3.11 or newer. From this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab
```

On Windows activate with `.venv\Scripts\activate`. Select the Python 3 kernel and
run cells from the top. Alternatively:

```bash
docker compose up --build -d
```

Open <http://localhost:8888>. The service binds to localhost; edits are saved in
this folder. Stop it with `docker compose down`.

## What changed

- The setup is broken into small import, file-loading, prefix, query, result-display,
  function and magic steps. `run()` is defined and called before registering `%%sparql`.
- Prefixes receive their own lesson; full IRIs and abbreviated IRIs are compared.
- `students.n3` is unchanged. No RDF data is embedded in a Python string.
- Exercise 1.1a links to the free [draw.io editor](https://app.diagrams.net/).
  Self-paced and solved editions include an actual graph image. Its three panels show all 28 source triples;
  the same IRI across panels denotes the same resource. PNG, SVG panels and DOT
  sources are in `assets/`.
- Exercise 1.1b begins with a blank-node recap, then loads `blank_nodes.ttl`.
  It serializes and reloads one format at a time and checks isomorphism. The
  supplemental graph has two anonymous addresses and does not replace the original.
- Section 1.2 predicts answers; section 1.3 executes and compares them.
- Additional short examples introduce inverse edges, optional values and aggregation.
- Solved notebooks contain filled executable cells and written answers, rather than
  requiring solutions to be copied out of collapsed blocks. Student homework has
  no inline answer key. Student practice also omits inline solutions and saved
  outputs. The previous guided practice is now named **Self-paced** and retains
  its collapsible solutions.

## Execution modes

Local practice and all blank-node exercises work offline after installation.
DBpedia remains a live exercise: set `RUN_DBPEDIA = True` in section 2. Solved
DBpedia query code is complete, but live outputs are not precomputed or guaranteed.
The public endpoint can fail or return incomplete results; the helper exposes
these conditions instead of silently substituting data.

The Wikidata homework defaults to a real, dated **691-triple extract** from
11 December 2026. It covers six selected cities, selected direct properties,
country labels, population statements dated from 1800 onward, and the reachable
administrative hierarchy from Lyon. It is not a full Wikidata copy. The date
restriction keeps the population exercises within ordinary RDFLib date support.
The exact collection queries and provenance are in `queries/` and
`sample_data/wikidata_provenance.json`. Wikidata data is released under CC0.

Use `MODE = 'live'` in the homework to query Wikidata directly. Queries retain the
six-city scope and the population-date restriction. Live values can differ from
the snapshot. The solved homework includes executed snapshot outputs.

Exercise exports are written under `exports/EN/` or `exports/FR/` when you run
serialization solutions. They never overwrite the source RDF files.

## Why the screenshot showed `[object Object]`

The affected content was a rendered Markdown SPARQL block, not a query result.
The symptom is consistent with a frontend syntax highlighter passing token
objects to a text renderer. The exact Jupyter version or extension responsible
cannot be identified from the screenshot alone.

Displayed SPARQL now uses escaped plain HTML code blocks, which bypass that
Markdown highlighter. Executable `%%sparql` cells are unchanged in purpose.
RDFLib still parses and validates their queries; syntax colouring is separate
from linting and execution. This is a notebook-content workaround, not a claim
that the installed Jupyter frontend has been repaired or upgraded.

[French instructions](README_FR.md) · [Validation](VALIDATION.md)
