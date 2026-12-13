# Pack de relais du prototype de combat — « Crétacé Noir »

*Version 1.0 (10 décembre 2026), session P.2. Statut : **validé par Pierre le 10 décembre** (D-066 à D-069). Ce dossier permet à Claude Code de construire le prototype de combat (étape 1 de la fiche v2) sans poser de question.*

---

## 1. Ce qu'on construit

Un jeu web, jouable dans le navigateur d'un ordinateur et d'un téléphone, qui ne contient **que le combat** : un dinosaure du joueur contre un dinosaure sauvage, au tour par tour, avec ciblage de zones, endurance, blessures, télégraphe et ressenti des coups. Il sert au playtest P.3, qui décide si le combat donne envie d'« en refaire un » (go / no-go).

**But mesurable :** au moins 3 testeurs externes sur 5 lancent eux-mêmes au moins 3 combats en 15 minutes, avec au moins une réussite sur ordinateur et une sur mobile (protocole v1.4, §8).

---

## 2. Ordre de lecture

| # | Document | Contenu |
|---|---|---|
| 00 | `00_lisez_moi.md` | Ce document : périmètre, décisions, ordre de travail |
| 01 | `01_CLAUDE.md` | Conventions pour Claude Code (à copier à la racine du dépôt sous le nom `CLAUDE.md`) |
| 02 | `02_architecture.md` | Structure du dépôt, moteur pur, adversaire, interface, journal de partie, déploiement |
| 03 | `03_donnees.md` | Fichiers JSON du prototype, avec leurs valeurs |
| 04 | `04_backlog.md` | 15 récits ordonnés, avec critères d'acceptation et tailles |
| 05 | `05_plan_tests.md` | Tests automatiques, valeurs de référence du simulateur, recette manuelle |

**Specs de référence** (à copier dans `docs/specs/` du dépôt) : `spec_combat_partie1.md` (v1.3), `spec_combat_partie2.md` (v1.5), `contenu_combat_especes.md` (v1.2), `ux_ecran_combat.md` (v1.1), `spec_ressenti_minimal.md` (v1.0), `protocole_playtest.md` (v1.4, §6), `glossaire.md`. Le simulateur `outils/simulateur_combat_1-4.py` sert de référence de calcul.

**Règle de priorité :** en cas de contradiction, les specs l'emportent sur ce pack, sauf sur le périmètre (section 3), qui est propre au prototype. Une contradiction trouvée est signalée à Pierre, pas tranchée en silence.

---

## 3. Périmètre du prototype

| Dans le prototype | Hors du prototype (plus tard) |
|---|---|
| 2 espèces adultes : **Stégosaure** et **Ornitholestes** (Q1) | Diplodocus, Dryosaurus, Allosaurus ; juvéniles |
| 1 dinosaure par camp | Équipe de 3, Changer, remplacement après K.O. (UX 3.3) |
| Attaquer (zone, basique ou signature), Souffler, Fuir | Objets (Objet masqué, D-065) ; Foulée de fuite (Dryosaurus) |
| Blessures : saignement, fracture, boiterie garantie, plaie perforante (affichée) | Étourdissement, saignement profond, infection, frénésie, règles d'alpha |
| Adversaire sauvage contrôlé par l'ordinateur (R35 à R38), avec télégraphe à zone fixe (D-063) et fuite à 15 % (R37) | Rival, alpha |
| Écran de combat (ux v1.1), ressenti minimal (ressenti v1.0) | Graphismes définitifs (D-028), musique, vibration |
| Accueil avec avertissement de ton, choix du dinosaure (Q3) | Camp, capture, carnet, économie, moralité |
| **Combats indépendants** : chaque combat repart à PV et endurance pleins, sans blessure (Q3) | Blessures persistantes et soins (étape 3) |
| Journal de partie exportable (protocole §6) | Sauvegarde de partie |
| Ordinateur et mobile, en ligne par un lien | Application installable, mode hors ligne |

**Garde-fou :** le moteur refuse tout effet de données qu'il ne sait pas appliquer (erreur explicite), pour qu'une espèce ajoutée trop tôt ne fonctionne pas « à moitié » sans qu'on le voie.

---

## 4. Choix techniques (studio)

| Sujet | Choix | Pourquoi |
|---|---|---|
| Langage | JavaScript moderne (modules ES), types en commentaires JSDoc | Conforme aux consignes (HTML et JS) ; lisible sans compilation de types |
| Rendu | **HTML et CSS, sans moteur de jeu** ; dessins en SVG provisoires (Q2) | L'écran est surtout des boutons, des barres et du texte ; la mise en page souple et les cibles tactiles sont natives |
| Outils | Vite (serveur et build), Vitest (tests), ESLint et Prettier | Standard, rapide, un seul `npm install` |
| Générateur aléatoire | mulberry32 à graine, état stocké dans l'état du combat | Déterminisme et rejeu (spec 1, critère 8) |
| Hébergement | GitHub Pages (site statique) | Gratuit, un lien à envoyer aux testeurs ; demande un compte GitHub à Pierre |
| Test de rendu mobile | Playwright, un test de fumée à 360 × 640 | Vérifie le critère 14 de l'écran (aucun défilement, cibles de 48 px) |

**Écart signalé :** les consignes du projet prévoient « Phaser ou canvas ». Le studio propose du HTML et CSS pour ce prototype (Q2). Phaser ou un canvas restent possibles plus tard pour la carte d'exploration (étape 4).

**Précision sur la parité avec le simulateur :** le simulateur Python utilise le générateur de Python, que JavaScript ne reproduit pas tirage pour tirage. La parité se vérifie donc en deux temps : **valeurs exactes** pour tout ce qui est déterministe (dégâts, chances, aperçu, ressenti), et **valeurs statistiques** (taux de victoire, durées, part des zones) à ± 2,5 points sur 4 000 combats. Le plan v1.9 (« mêmes graines, mêmes résultats ») est corrigé dans ce sens.

---

## 5. Choix validés par Pierre (10 décembre)

- **Q1 (D-066). Les 2 dinosaures du prototype : Stégosaure et Ornitholestes.** Validé. Cuirassé contre Rapide est le duel le plus lisible (encaisser contre esquiver), il dure 4 à 8 tours, et c'est l'exemple chiffré de l'écran. Alternatives : Ornitholestes et Diplodocus (Rapide > Colosse, signature d'étourdissement plus spectaculaire, mais un effet de plus à coder) ; Stégosaure et Diplodocus (écarté : 11 à 12 tours par combat, R-025).
- **Q2 (D-067). Rendu en HTML et CSS, sans Phaser.** Validé (section 4). Alternative : Phaser, plus adapté aux animations riches, mais plus lourd pour une interface de boutons et de texte, et plus difficile à rendre lisible sur mobile.
- **Q3 (D-068). Format des combats : le joueur choisit son dinosaure, l'adversaire sauvage est tiré au sort parmi les deux espèces et annoncé avant le combat, et chaque combat est indépendant.** Validé. Mesures (joueur glouton contre animal sauvage, 4 000 combats) : avec le Stégosaure, 75 % contre un Ornitholestes et 45 % contre un Stégosaure ; avec l'Ornitholestes, 31 % contre un Stégosaure et 64 % contre un Ornitholestes. Le tirage donne quatre duels et une moyenne de 48 à 60 % selon le dinosaure choisi. Alternatives : adversaire toujours de l'autre espèce (deux duels très déséquilibrés, 75 % ou 31 %) ; le joueur choisit aussi l'adversaire.

---

## 6. Ordre de travail pour Claude Code

1. Lire `01_CLAUDE.md`, puis ce dossier, puis les specs.
2. Suivre le backlog (`04_backlog.md`) dans l'ordre : **le moteur d'abord, testé sans interface** (B1 à B8), puis l'interface (B9 à B14), puis la mise en ligne (B15).
3. Ne pas passer à l'interface tant que le test de parité statistique (B8) n'est pas vert.
4. À la fin : recette manuelle (`05_plan_tests.md`, section 5) sur un ordinateur, un iPhone et un téléphone Android.

**Durée estimée :** environ 16 jours de travail au rythme du backlog, soit **2 à 3 semaines calendaires** selon la disponibilité de Pierre (R-011). Le plan v1.9 annonçait 1 à 2 semaines : c'était optimiste.

---

## 7. Avant le playtest (côté Pierre)

- ~~Valider ce pack (Q1 à Q3).~~ Fait le 10 décembre.
- Créer le dépôt GitHub et activer GitHub Pages (5 minutes, Claude Code peut guider).
- Lister les testeurs « Testeur n°1 à n°5 », dont au moins 2 sur ordinateur et 2 sur mobile (protocole §3).
- Préparer les liens personnalisés (`?testeur=T1&appareil=mobile`, voir `02_architecture.md`, §6).
