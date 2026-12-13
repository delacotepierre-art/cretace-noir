# Questions ouvertes

Points que les specs et le pack ne tranchent pas. Pour chacun, la lecture retenue en attendant la réponse de Pierre.

## B1. Socle du projet

### Q-B1-1. Où vit la racine du projet, et que devient `cretace-noir-pack/` ?

`02_architecture.md`, §1 nomme la racine `cretace-noir-prototype/` ; le dépôt s'appelle `cretace-noir`. Le backlog demande de **copier** les specs dans `docs/`.

- Lecture retenue : la racine du dépôt est la racine du projet. `CLAUDE.md`, `docs/specs/`, `docs/relais/` et le simulateur Python sont copiés ; `cretace-noir-pack/` n'est pas modifié.
- Question : supprimer `cretace-noir-pack/` pour éviter deux copies qui divergent ? Si oui, où ranger `docs/registres/` (absent de l'arborescence, resté dans le pack) ?
- Lié (B15) : le lien de playtest de `02_architecture.md`, §7 contient `cretace-noir-prototype`. Renommer le dépôt, ou garder `cretace-noir` ?

### Q-B1-2. « L'arborescence est celle de §1 » : dossiers seuls, ou aussi les fichiers ?

- Lecture retenue : B1 crée les dossiers (avec `.gitkeep`), `index.html` et un `src/main.js` vide. Les autres fichiers (`alea.js`, `donnees/*.json`, etc.) sont créés par leur récit.

### Q-B1-3. Les commandes `test:sim` et `deploy` de `CLAUDE.md`

`test:sim` dépend de `outils/simulation.js` (B8). Pour le déploiement, `CLAUDE.md` prévoit `npm run deploy`, alors que B15 et `02_architecture.md`, §7 prévoient une action GitHub à chaque fusion sur `main`.

- Lecture retenue : les deux scripts ne sont pas créés en B1.
- Question (B15) : faut-il un `npm run deploy` en plus de l'action GitHub ?

### Q-B1-4. Titre de la page et règle « aucun texte en dur »

`CLAUDE.md` veut tous les textes affichés dans `donnees/textes_combat.json`. Le titre d'onglet « Crétacé Noir » est écrit dans `index.html`.

- Lecture retenue : le titre reste dans `index.html`.

## Dépendances ajoutées hors de la liste du pack

- `@eslint/js` : règles recommandées d'ESLint (configuration « flat »).
- `globals` : déclare les variables globales de Node et du navigateur pour ESLint.
