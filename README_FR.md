# TD Web sémantique et devoir Wikidata

Cette révision propose des versions étudiant, en autonomie (Self-paced) et corrigée
du TD, ainsi que des versions étudiant et corrigée du devoir Wikidata, en français
et en anglais.
**Décompressez tout le paquet** : les notebooks chargent les données RDF depuis des fichiers.

| Notebook | Version étudiant | En autonomie / Self-paced | Corrigé |
|---|---|---|---|
| TD français | [Practice_FR](notebooks/Practice_FR.ipynb) | [Practice_FR_SelfPaced](notebooks/Practice_FR_SelfPaced.ipynb) | [Practice_FR_Solved](notebooks/Practice_FR_Solved.ipynb) |
| TD anglais | [Practice_EN](notebooks/Practice_EN.ipynb) | [Practice_EN_SelfPaced](notebooks/Practice_EN_SelfPaced.ipynb) | [Practice_EN_Solved](notebooks/Practice_EN_Solved.ipynb) |
| Devoir Wikidata français | [Homework_Wikidata_FR](notebooks/Homework_Wikidata_FR.ipynb) | — | [Homework_Wikidata_FR_Solved](notebooks/Homework_Wikidata_FR_Solved.ipynb) |
| Devoir Wikidata anglais | [Homework_Wikidata_EN](notebooks/Homework_Wikidata_EN.ipynb) | — | [Homework_Wikidata_EN_Solved](notebooks/Homework_Wikidata_EN_Solved.ipynb) |

Les notebooks étudiants ne contiennent ni corrigés intégrés ni résultats
enregistrés. La version en autonomie conserve les corrigés repliables ; la version
corrigée contient les exercices complétés. Les [aperçus HTML](README.md)
permettent une lecture sans Jupyter.

## Démarrage

Utilisez Python 3.11 ou une version plus récente. Depuis ce dossier :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab
```

Sous Windows, activez avec `.venv\Scripts\activate`. Choisissez le noyau Python 3
et exécutez les cellules dans l'ordre. Variante Docker :

```bash
docker compose up --build -d
```

Ouvrez <http://localhost:8888>. Le service est lié à localhost et les modifications
sont enregistrées dans ce dossier. Arrêtez-le avec `docker compose down`.

## Changements

- La préparation sépare imports, fichier, préfixes, requête, affichage, fonction
  et magie. `run()` est définie puis utilisée avant l'enregistrement de `%%sparql`.
- Une leçon distincte compare les IRI complets et préfixés.
- Le fichier `students.n3` reste inchangé. Aucune donnée RDF n'est intégrée dans
  une chaîne Python.
- L'exercice 1.1a indique l'[éditeur gratuit draw.io](https://app.diagrams.net/).
  Les versions en autonomie et corrigée incluent une image du graphe. Les trois panneaux représentent les 28 triplets ;
  un même IRI répété désigne la même ressource. PNG, panneaux SVG et sources DOT
  sont disponibles dans `assets/`.
- L'exercice 1.1b commence par un rappel sur les nœuds anonymes puis charge
  `blank_nodes.ttl`. Chaque format est écrit, rechargé et comparé par isomorphisme.
  Ce graphe complémentaire contient deux adresses anonymes et ne remplace pas l'original.
- La section 1.2 est consacrée aux prédictions ; la section 1.3 à leur vérification.
- Des exemples courts introduisent chemins inverses, valeurs optionnelles et agrégations.
- Les corrigés comportent des cellules exécutables complétées et des explications.
  Le devoir étudiant ne contient pas de corrigé intégré. Le TD étudiant ne contient
  ni corrigé intégré ni résultat enregistré. Le TD guidé précédent porte désormais
  le nom **En autonomie (Self-paced)** et conserve ses corrigés repliables.

## Modes d'exécution

Le TD local et les exercices sur les nœuds anonymes fonctionnent hors ligne après
installation. DBpedia reste un exercice en ligne : passez `RUN_DBPEDIA = True`
dans la section 2. Les requêtes du corrigé sont complètes, mais les résultats
DBpedia ne sont pas précalculés ni garantis. Le service peut échouer ou renvoyer
un résultat incomplet ; l'interface signale ces cas sans substituer de données.

Le devoir Wikidata utilise initialement un **extrait réel de 691 triplets**, collecté
le 11 décembre 2026. Il couvre six villes, certaines propriétés directes, les noms
de pays, les déclarations de population datées à partir de 1800 et la hiérarchie
administrative accessible depuis Lyon. Ce n'est pas tout Wikidata. La restriction
de date maintient les exercices dans le domaine habituel de gestion des dates de
RDFLib. Les requêtes exactes et la provenance sont dans `queries/` et
`sample_data/wikidata_provenance.json`. Les données Wikidata sont sous CC0.

Le réglage `MODE = 'live'` interroge directement Wikidata. Les requêtes conservent
le périmètre des six villes et la restriction de date. Les valeurs en ligne peuvent
différer de l'extrait. Le corrigé du devoir contient les résultats exécutés sur l'extrait.

Les sérialisations sont écrites dans `exports/EN/` ou `exports/FR/`, sans écraser
les fichiers RDF sources.

## Pourquoi la capture affichait `[object Object]`

Le contenu touché était un bloc SPARQL rendu en Markdown, pas un résultat de
requête. Le symptôme correspond à un coloriseur de syntaxe qui transmet des objets
de jetons à un rendu textuel. La capture seule ne permet pas d'identifier la
version de Jupyter ou l'extension responsable.

Les exemples SPARQL affichés utilisent désormais des blocs HTML simples et
échappés, qui contournent ce coloriseur Markdown. Les cellules `%%sparql` conservent
leur rôle. RDFLib analyse et valide toujours les requêtes ; coloration, vérification
de syntaxe et exécution sont distinctes. Il s'agit d'un contournement dans le
contenu du notebook, pas d'une réparation ni d'une mise à niveau de Jupyter installé.

[Instructions en anglais](README_EN.md) · [Vérifications](VALIDATION.md)
