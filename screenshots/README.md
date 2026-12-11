# Captures d’écran — Challenge Triple A

Album pédagogique de l’administration et de la validation sous Debian, du 7 au 10 décembre 2026. Préparé pour la soutenance et les parcours Dev/Cyber.

## Parcours

```text
01–03  Fondations et premier test
   ↓
04–06  Organisation et intégrité Git
   ↓
07–09  Confiance SSH, publication et Bash
   ↓
10–13  Synchronisation et revue Python/HTML
   ↓
14     Croisement des sources système
```

## Index des captures

Cliquer sur un nom pour ouvrir la capture originale copiée et renommée.

| Capture | Date | Outils | Démarche et résultat |
|---|---|---|---|
| [01_git_fetch_fondations.png](01_git_fetch_fondations.png) | 07/12/2026 | git status, fetch, log | Première récupération des références distantes ; les fichiers locaux restent intacts. |
| [02_git_pull_fondations.png](02_git_pull_fondations.png) | 07/12/2026 | git pull --ff-only | Intégration des contributions ; tree est encore absent à ce stade. |
| [03_premier_test_python_debian.png](03_premier_test_python_debian.png) | 07/12/2026 | python3, hostname | Premier test Mac → GitHub → Debian ; nom identique. Capture de la synthèse. |
| [04_rangement_git.png](04_rangement_git.png) | 08/12/2026 | git mv, git rm --cached | Déplacement des fichiers, préparation du .gitignore et contrôle du statut. |
| [05_arborescence_et_r100.png](05_arborescence_et_r100.png) | 08/12/2026 | tree, git check-ignore, git diff | Arborescence nettoyée, exclusion de .DS_Store, renommages R100. |
| [06_sha256_et_commit.png](06_sha256_et_commit.png) | 08/12/2026 | sha256sum, git commit | Empreintes identiques du fichier déplacé ; format des objets SHA-1 ; commit local. |
| [07_verification_serveur_ssh.png](07_verification_serveur_ssh.png) | 08/12/2026 | ssh -T | Empreinte publique du serveur à vérifier avant de répondre yes. |
| [08_premier_push_ssh.png](08_premier_push_ssh.png) | 08/12/2026 | git push, git log | Publication du rangement par SSH et références alignées. Capture de la synthèse. |
| [09_controle_syntaxe_bash.png](09_controle_syntaxe_bash.png) | 08/12/2026 | ls -l, bash -n | Script en permissions 644 ; aucune erreur de syntaxe affichée. |
| [10_fetch_et_diagnostic.png](10_fetch_et_diagnostic.png) | 10/12/2026 | git fetch, git diff | Déconnexion initiale puis réussite ; nouvelles contributions identifiées. |
| [11_pull_et_revue_python.png](11_pull_et_revue_python.png) | 10/12/2026 | git pull, tree, wc, grep | Récupération du programme d'Ana, 112 fins de ligne et absence de déclaration def classique. |
| [12_python_cpu_ram.png](12_python_cpu_ram.png) | 10/12/2026 | sed -n | Lecture des collectes CPU et RAM et du début de la boucle des processus. |
| [13_python_processus_html.png](13_python_processus_html.png) | 10/12/2026 | sed -n | Exceptions, classement par RAM, lambda et génération de fragments HTML. |
| [14_comparaison_sessions_linux.png](14_comparaison_sessions_linux.png) | 10/12/2026 | who, loginctl, psutil.users | Trois entrées who, quatre sessions logind (deux user et deux manager), deux utilisateurs actifs et liste psutil vide. Capture du Grimoire 05. |

## Sélection conseillée pour la soutenance

- 03 : premier test Python sur Debian.
- 05 et 06 : rangement et intégrité.
- 08 : publication sécurisée.
- 13 : préparation de l’interconnexion Python/HTML.
- 14 : limites des outils et validation croisée.

## Précautions et limites

Les fichiers sources de l’album restent inchangés. Cette sélection évite les captures montrant l’adresse de compte, la clé publique personnelle complète, les identifiants machine uniques et les adresses réseau locales. Les noms des comptes de laboratoire, le nom de la VM et les références publiques du dépôt restent visibles : vérifier leur diffusion avant publication. Aucune clé privée ni phrase secrète n’est incluse. L’empreinte du serveur GitHub est publique.

Les captures ne prouvent pas encore la génération du dashboard complet, son actualisation ou la validation Ubuntu. Le fragment HTML de la capture 13 est du code source, pas un rendu final. La cause du résultat vide de psutil.users() reste à établir.

Les trois images de la synthèse et du Grimoire 05 sont les numéros 03, 08 et 14. Les autres complètent la progression.

## Convention de nommage

`NN_description.png` : numéro pédagogique sur deux chiffres, minuscules, underscores, sans espace. Pour compléter l’album, poursuivre avec 15, 16, etc.
