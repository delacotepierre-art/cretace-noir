# CLAUDE.md — Prototype de combat « Crétacé Noir »

*À copier à la racine du dépôt sous le nom `CLAUDE.md`. Version 1.0 (10 décembre 2026, session P.2).*

## Le projet en trois lignes

Prototype web d'un combat au tour par tour entre deux dinosaures réalistes (Stégosaure, Ornitholestes), pour adultes, ton d'humour noir. Il sert à un playtest qui mesure une seule chose : est-ce que le joueur a envie de refaire un combat ? Tout ce qui ne sert pas cette mesure est hors périmètre (`docs/relais/00_lisez_moi.md`, §3).

## Sources de vérité

1. `docs/specs/` : specs validées (combat parties 1 et 2, données des espèces, écran de combat, ressenti minimal, protocole de playtest, glossaire).
2. `docs/relais/` : ce pack (architecture, données, backlog, plan de tests).
3. En cas de contradiction : les specs gagnent, sauf sur le périmètre. **Ne tranche pas en silence** : note la contradiction dans `docs/questions.md` et préviens Pierre.
4. Le vocabulaire du jeu est celui du glossaire : Vigueur, Force, Agilité, Carapace, Rapide, Colosse, Cuirassé, gorge, flanc, pattes, Souffler, signature, télégraphe… Ne le traduis pas et ne le change pas dans le code des données ni dans les textes.

## Commandes

```bash
npm install          # installer
npm run dev          # serveur local (Vite)
npm test             # tests unitaires et de parité (Vitest)
npm run test:sim     # simulation de parité complète (4 000 combats par duel)
npm run test:e2e     # test de fumée Playwright à 360 × 640 et 1024 × 640
npm run lint         # ESLint + Prettier
npm run build        # build statique dans dist/
npm run deploy       # publication sur GitHub Pages
```

## Architecture (règles non négociables)

- **Moteur pur** dans `src/moteur/` : aucune dépendance au navigateur (pas de `document`, `window`, `localStorage`, `Math.random`, `Date`). Fonctions pures : même entrée, même sortie. L'état du générateur aléatoire est **dans l'état du combat**.
- **Interface** dans `src/interface/` : elle affiche ce que renvoie le moteur et ne calcule **aucune** règle de jeu. L'aperçu d'une attaque vient de `apercuAttaque` du moteur, jamais d'un calcul dans l'interface.
- **Ressenti** dans `src/ressenti/` : lit la liste `evenements` du moteur. N'utilise **jamais** le générateur du combat (un aléa visuel séparé est permis).
- **Données** dans `donnees/*.json` : toutes les valeurs réglables (statistiques, précisions, multiplicateurs, coûts, seuils, durées du ressenti, textes). **Aucun nombre de règle dans le code** : si tu écris `0.55` ou `1.25` dans `src/`, c'est une erreur.
- **Textes** en français dans `donnees/textes_combat.json`, avec variables (`{espece}`, `{pct}`). Aucun texte affiché n'est écrit en dur dans le code.
- Le moteur **refuse** (erreur explicite) un effet de données qu'il ne sait pas appliquer.

## Règles de qualité

- **Tests d'abord pour le moteur** : chaque règle numérotée (R1 à R45) qui est dans le périmètre a au moins un test, nommé avec son numéro (`R24 : basique à 20 % des PV max peut blesser`).
- Les exemples chiffrés des specs sont des **tests de référence** : 18 dégâts et 70 % au flanc, 27 et 43 % à la gorge, etc. (`docs/relais/05_plan_tests.md`). Ils ne doivent jamais être modifiés pour faire passer un test.
- **Arrondi** : à l'entier le plus proche, `Math.floor(x + 0.5)`, une seule fois à la fin du calcul des dégâts (R17). Les chances de toucher ne sont pas arrondies pour le tirage ; elles sont arrondies à l'unité **pour l'affichage seulement**.
- **Tirage** : un nombre `u` dans [0, 1) ; l'attaque touche si `u < chance`. Le tirage de blessure (R24) n'a lieu que si la basique touche et atteint le seuil, et toujours **après** le tirage de toucher.
- **Pas d'enchaînement automatique** des combats, jamais (protocole §6). Pas de compte à rebours, pas de fenêtre « encore un combat ? ».
- **Aucune information au survol** ; cibles tactiles d'au moins 48 × 48 px CSS ; aucune information par la couleur seule.
- **Accessibilité du mouvement** : respecter `prefers-reduced-motion` (ressenti, F18).
- Code et commentaires en français pour les noms du domaine (`degats`, `endurance`, `zone`) ; noms techniques usuels en anglais acceptés (`state` non, `etat` oui ; `render` toléré).
- Petites fonctions, pas de classe géante. Pas de dépendance ajoutée sans raison écrite dans `docs/questions.md`.
- Pas de console ni de code mort dans un commit.

## Ton et contenu

- Public adulte, violence animale réaliste mais **stylisée** : pas de sang qui gicle, pas de détail anatomique. Les textes de combat du prototype sont **factuels** (journal) ; la voix du Doc (humour noir) n'est pas dans le prototype.
- Graphismes provisoires : formes simples ou silhouettes ; pas de reproduction d'une œuvre existante ni d'un personnage connu.
- Sons : uniquement des sons sous licence CC0 ou enregistrés par l'équipe ; source et licence dans `public/sons/sources.md`.

## Façon de travailler

- Suis `docs/relais/04_backlog.md` dans l'ordre. Un récit = une branche = une demande de fusion, avec ses critères d'acceptation cochés.
- Avant de passer à l'interface (B9), le test de parité statistique (B8) doit être vert.
- Si une spec est ambiguë : propose une lecture, écris-la dans `docs/questions.md`, demande à Pierre. Ne réinvente pas une règle.
- Messages de commit courts, au présent, en français (`moteur : ajoute la boiterie garantie (R26 bis)`).
