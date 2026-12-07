# Organisation du dépôt collaboratif — Challenge Triple A
Équipe : Benoit (Administration) • Ana (Algorithmique) • Aly (Affichage)

Objectif : garder un dépôt lisible et faciliter le partage des travaux entre Windows, Linux et macOS. Cette arborescence représente la structure cible proposée ; certains fichiers seront ajoutés au fil du développement.

## Arborescence cible

```text
TripleA/
├── docs/                              Documentation du projet
│   ├── Rapport_Challenge_Triple_A.docx
│   ├── Rapport_02_TripleA_Pilotage.docx
│   ├── liste_28_variables_triple_a.pdf
│   ├── Vue_Page_HTML.pdf
│   └── schema_ascii_triple_a.pdf
├── tests/
│   └── system_check.sh                Vérifications Linux
├── screenshots/                       Captures de validation
├── monitor.py                         Ana : collecte et traitement
├── template.html                      Aly : modèle HTML
├── template.css                       Aly : mise en forme
├── index.html                         Résultat généré par Python
├── requirements.txt                   Dépendances Python
├── README.md                          Présentation du projet
└── .gitignore                         Fichiers exclus de Git
```

## Conventions de rangement

| Dossier | Contenu |
|---|---|
| `docs/` | Documentation et rapports |
| `tests/` | Scripts et tests de validation |
| `screenshots/` | Captures d’écran |
| `assets/` | Images, icônes et ressources graphiques |
| `scripts/` | Scripts d’administration et automatisation |
| `src/` | Code source d’un projet plus volumineux |
| `config/` | Fichiers de configuration |

Pour Triple A, docs/, tests/ et screenshots/ suffisent pour le moment.
Les autres dossiers sont des conventions utiles pour de futurs projets, pas des obligations.

Règles communes
- Conserver le README.md principal à la racine du dépôt.
- Privilégier les noms de dossiers en minuscules, sans accents ni espaces.
- Ranger les rapports et schémas dans docs/.
- Ne pas publier les clés privées, fichiers .env, environnements .venv, images ISO ou disques de VM.
- Vérifier les captures et les données de démonstration avant publication : le dépôt est public.

Flux de travail : Linux → monitor.py → template.html → index.html → navigateur.
Le navigateur utilise aussi template.css pour l’affichage.


## Conventions de commits Git

Adoptons une convention commune inspirée des Conventional Commits : `type: description`. Git enregistre déjà la date, l’auteur et l’identifiant du commit. Le message doit expliquer ce qui change, plutôt que répéter la date. Les préfixes sont en anglais ; la description peut être en français.

| Préfixe | Signification | Exemple |
|---|---|---|
| init: | Initialisation (convention interne) | init: création du projet |
| docs: | Documentation | docs: réorganisation des rapports |
| feat: | Nouvelle fonctionnalité | feat: collecte des données CPU |
| fix: | Correction de bug | fix: calcul de la RAM |
| style: | Formatage du code | style: indentation du HTML |
| refactor: | Réorganisation sans changer le comportement | refactor: fonctions Python |
| test: | Tests et vérifications | test: validation des données Linux |
| chore: | Entretien du projet | chore: mise à jour des dépendances |
| perf: | Optimisation des performances | perf: réduction du temps de collecte |

Exemple pour notre rangement actuel :

Summary : docs: réorganisation de la documentation

Description (facultative) :
- Création du dossier docs/.
- Regroupement des rapports et schémas techniques.
- Ajout du README présentant l’arborescence.

Règles de collaboration :
- Faire des commits courts et cohérents, idéalement un objectif par commit.
- Récupérer les changements de la branche de travail avant de commencer ; vérifier git status et résoudre les éventuels conflits avant de pousser.
- Vérifier les fichiers sélectionnés avant le commit, puis effectuer le push.
- Ne pas réécrire les anciens commits partagés pour changer leur intitulé.
- Pour une modification visuelle du dashboard, utiliser feat: ou fix: selon le cas ; style: désigne ici le formatage du code sans changement de comportement.

Ces conventions sont proposées à l’équipe : elles ne constituent pas une obligation du sujet Triple A.

Rangement commun, développement en parallèle, intégration collective !
