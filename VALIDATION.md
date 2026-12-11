# Validation — 11 December 2026

## Student and self-paced editions

The repository now contains **ten notebooks**. The previous guided practice
notebooks are named `Practice_EN_SelfPaced.ipynb` and
`Practice_FR_SelfPaced.ipynb`. Their lesson and solution cell contents are preserved;
only the edition label and solution metadata changed.

The new student practice notebooks omit all **19 solution cells per language**,
including the graph answer. They retain every exercise question and code example.
The surrounding text was adjusted where it referred to removed solutions or gave
an expected serialization result. All four student notebooks, including Wikidata
homework, are distributed without saved outputs. The four solved notebooks are
byte-for-byte unchanged from the previous package.

**29 focused checks passed** for this revision, including notebook structure,
preservation of the source dataset and existing material, removal of solution
blocks and outputs, and execution of all four student notebooks with zero errors.
Execution used local practice data and the included Wikidata snapshot; results
were checked in temporary copies and were not saved into student notebooks.

All ten HTML previews were generated. Student previews contain no solution
disclosures or graph answer image. Docker Compose configuration validation also
passed. The Python and library versions are the same as listed below.

Les TD guidés sont désormais nommés **Self-paced / En autonomie**. Chaque TD
étudiant omet les **19 cellules de corrigé**, y compris le graphe solution. Les
quatre notebooks étudiants ne contiennent aucun résultat enregistré et
s'exécutent sans erreur dans le mode vérifié. Les **29 vérifications** de cette
révision réussissent ; les corrigés complets et le fichier de données original
sont inchangés.

## Previous package validation

All eight notebooks in the preceding package executed from top to bottom with **zero cell errors**.
The focused validation suite passed **51 checks**. Practice notebooks were run
with DBpedia disabled; homework notebooks were run against the included real
Wikidata extract. Student exercise placeholders intentionally do nothing until
completed; all solved exercise cells contain answers.

## Content and execution

- The supplied `students.n3` remains byte-for-byte identical to the original.
- The separate blank-node graph has 8 triples and 2 blank nodes. RDF/XML,
  N-Triples, JSON-LD and RDF/JSON exports reload as isomorphic graphs.
- The graph drawing accounts for all 28 original triples: 6 name/partner edges,
  10 enrolment edges and 12 programme/department/type edges. The repeated IRIs
  across panels identify the same resources.
- Function definition and use precede magic registration. Sections 1.2 and 1.3
  are separate. RDF data is loaded from files; displayed SPARQL does not use
  the problematic Markdown language fence.
- English and French editions produce identical query answers.
- The eight homework solutions execute against the 691-triple Wikidata extract.
  Latest dated population results also agree with an independent date calculation;
  administrative ancestors agree with an independent graph traversal.

| Homework exercise | Saved result rows |
|---|---:|
| 1 — labels | 6 |
| 2 — countries | 6 |
| 3 — direct population filter | 5 |
| 4 — optional websites | 6 |
| 5 — city counts by country | 5 |
| 6 — Lyon population statements | 9 |
| 7 — latest dated populations | 7 |
| 8 — Lyon administrative ancestors | 4 |

Exercise 7 deliberately retains ties: seven rows for six cities is valid when
more than one statement shares a city's latest date.

## Rendering and packaging

All eight notebooks were exported to HTML. The previews contain no
`[object Object]` output. The English solved practice preview was inspected in a
browser: the variable-predicate query displays as readable SPARQL, section 1.3
is separate, and the graph image loads at its full 2942 × 3849 resolution.
The generated graph was also visually inspected for readable labels and arrows.

The Docker Compose configuration validates. The container image was not built
or executed during this revision.

Test environment: Python 3.14.6, RDFLib 7.6.0, pandas 3.1.2,
nbformat 5.11.1, nbclient 0.11.0. Other Python versions were not tested here.

## Scope and limits

DBpedia solutions are complete query code, but this validation does not establish
current live answers. Public endpoint failures, timeouts and incomplete responses
remain possible. The helper reports detected failures rather than returning a
substitute dataset.

The Wikidata extract was retrieved on 11 December 2026 with the exact collection
queries in `queries/`. It is limited to the documented six-city scope and dated
population statements from 1800 onward. Live Wikidata results may change.
See [provenance](sample_data/wikidata_provenance.json).

The display change bypasses the Markdown syntax highlighter. It does not diagnose
or repair a specific Jupyter installation or extension; the screenshot alone does
not identify that component.

## Résumé français

Les huit notebooks s'exécutent sans erreur dans le mode vérifié : pratique locale
(DBpedia désactivé) et devoir sur l'extrait Wikidata fourni. Les **51 vérifications**
réussissent. Le fichier original est inchangé ; les quatre conversions préservent
le graphe avec nœuds anonymes ; le dessin contient les 28 triplets ; les versions
française et anglaise donnent les mêmes réponses. Les huit aperçus HTML sont
générés, et le bloc de requête signalé a été contrôlé visuellement.

Les requêtes DBpedia corrigées sont fournies, mais leurs réponses actuelles ne
sont pas garanties. L'extrait Wikidata contient 691 triplets réels, collectés le
11 décembre 2026. La configuration Docker est valide ; l'image n'a pas été lancée
pendant cette révision. Le contournement d'affichage ne constitue pas une
réparation de l'installation Jupyter de l'utilisateur.
