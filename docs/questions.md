# Questions ouvertes

Points que les specs et le pack ne tranchent pas. Pour chacun, la lecture retenue en attendant la réponse de Pierre.

## B1. Socle du projet (réponses de Pierre, 13 décembre 2026)

### Q-B1-1. Racine du projet et `cretace-noir-pack/` — résolue

- `cretace-noir-pack/` est supprimé. `docs/registres/` est déplacé dans `docs/`, sans `glossaire.md`, qui doublait `docs/specs/glossaire.md` (seuls des blancs différaient).
- Le dépôt garde le nom `cretace-noir` ; `02_architecture.md` (§1 et §7) est corrigé en ce sens.

### Q-B1-2. Arborescence — résolue

Les dossiers seuls en B1 ; les fichiers sont créés par leur récit.

### Q-B1-3. `test:sim` et `deploy` — résolue

Le backlog l'emporte : pas de commande `deploy` (retirée de `CLAUDE.md`), déploiement par action GitHub en B15, pas de `test:sim` avant B8.

### Q-B1-4. Titre de la page — exception jusqu'en B9

Le titre « Crétacé Noir » reste dans `index.html` pour l'instant.

- **À faire en B9 :** le remplacer par une donnée de `donnees/textes_combat.json`.

## Dépendances ajoutées hors de la liste du pack

Acceptées par Pierre le 13 décembre 2026.

- `@eslint/js` : règles recommandées d'ESLint (configuration « flat »).
- `globals` : déclare les variables globales de Node et du navigateur pour ESLint.
