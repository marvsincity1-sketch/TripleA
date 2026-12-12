# Triple A — laboratoire de validation

Complément expérimental indépendant du projet principal. Les trois sources monitor.py, template.html et template.css proviennent du commit aeb6111. Les scripts de contrôle et simulation sont reconstruits à partir des exercices du 12 décembre 2026 ; cette copie doit être retestée. Aucun JavaScript supplémentaire.

## Debian / Ubuntu

Depuis la racine du dépôt :

```bash
cd tests/lab
python3 -c "import psutil"
bash -n monitor_control.sh
python3 -m py_compile monitor.py mock_data.py
bash monitor_control.sh
```

Si psutil manque : installer le paquet python3-psutil via apt, ou utiliser un environnement virtuel. Choisir 1 pour générer index.html, 7 pour l'ouvrir, 2 à 6 pour les collectes répétées. Ctrl+C arrête la boucle ; Q quitte le menu. L'intervalle est une attente après chaque collecte, pas une cadence exacte. Le navigateur recharge la page toutes les 30 s si son rafraîchissement est autorisé.

Simulation (sans collecte réelle) :

```bash
python3 mock_data.py
xdg-open mock_index.html
```

| Choix | CPU | RAM | Disque | Attendu |
|---|---:|---:|---:|---|
| 1 | 15 | 35 | 40 | vert/vert/vert |
| 2 | 65 | 75 | 79 | orange/orange/orange |
| 3 | 95 | 98 | 99 | rouge/rouge/rouge |
| 4 | 49.9 | 50 | 50.1 | vert/orange/orange |
| 5 | 79.9 | 80 | 80.1 | orange/rouge/rouge |
| 6 | 0 | 100 | 100 | vert/rouge/rouge |

Le simulateur peut fonctionner sous Windows/macOS avec Python 3, puis ouvrir mock_index.html manuellement. Le contrôleur Bash utilise xdg-open et stat GNU : destiné à Linux.

## Confidentialité et limites

monitor.py parcourt le dossier personnel, y compris les dossiers cachés accessibles, et produit des données système et des noms de fichiers. Ne pas lancer avec sudo. Ne pas publier index.html généré, ni les journaux. Les fichiers générés du laboratoire sont ignorés par Git. Les sources du projet principal restent inchangées ; les copies du laboratoire ne se synchronisent pas automatiquement.

Le test Debian a réussi, avec une génération de 2,161 s et 825 fichiers lors du premier essai. Les six scénarios ont été essayés. Glances donne des résultats globalement cohérents, mais le comptage des utilisateurs, le CPU par processus et le calcul de RAM utilisée restent à examiner. La validation Ubuntu et le rafraîchissement autonome du navigateur restent à confirmer. Ce dossier est proposé au trio, pas une modification imposée au produit final.
