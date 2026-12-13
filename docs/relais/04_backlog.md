# Backlog du prototype de combat (étape 1) — « Crétacé Noir »

*Version 1.0 (10 décembre 2026, session P.2). Tous les récits sont rattachés à l'**étape 1 (Combat)** de la fiche v2. Tailles relatives : S (une demi-journée de travail avec Claude Code), M (une journée), L (deux jours). Total : 4 S, 8 M, 3 L, soit environ 16 jours de travail au rythme indiqué (4 × 0,5 + 8 × 1 + 3 × 2). Avec Claude Code, une bonne part se fait en parallèle des journées de Pierre ; le plan v1.9 comptait 1 à 2 semaines, **c'est optimiste** : prévoir plutôt 2 à 3 semaines calendaires (R-011).*

**Ordre imposé :** B1 à B8 (moteur, sans interface) → B9 à B14 (interface) → B15 (mise en ligne). L'interface ne commence pas tant que B8 n'est pas vert.

---

## Moteur (sans interface)

### B1. Socle du projet — S
*En tant qu'équipe, je veux un dépôt prêt (Vite, Vitest, ESLint, Prettier, Playwright, structure de dossiers, `CLAUDE.md`, specs copiées dans `docs/`) afin de développer et tester dès le premier jour.*
- Étant donné un clone neuf, quand on lance `npm install` puis `npm test`, alors la commande réussit (un test vide passe).
- Étant donné le dépôt, quand on lance `npm run lint`, alors aucune erreur n'apparaît.
- L'arborescence est celle de `02_architecture.md`, §1.
Dépendances : aucune.

### B2. Générateur aléatoire à graine — S
*En tant qu'équipe, je veux un générateur mulberry32 dont l'état vit dans l'état du combat afin de rejouer un combat à l'identique.*
- Étant donné la même graine, quand on tire 1 000 nombres deux fois, alors les suites sont identiques.
- Étant donné 100 000 tirages, quand on mesure leur moyenne, alors elle est entre 0,495 et 0,505, et aucun tirage n'est hors de [0, 1).
- Le module n'utilise ni `Math.random` ni l'heure.
Dépendances : B1.

### B3. Données et validation — M
*En tant qu'équipe, je veux charger et valider les fichiers JSON du prototype afin qu'une donnée fausse soit refusée au démarrage, pas découverte en combat.*
- Étant donné les fichiers de `03_donnees.md`, quand on les charge, alors la validation passe.
- Étant donné une espèce dont la somme des stats vaut 201, quand on charge, alors une erreur nomme l'espèce et le budget attendu (200).
- Étant donné une zone à la fois blindée et vulnérable, ou une signature d'effet `etourdissement`, quand on charge, alors une erreur explicite est levée.
Dépendances : B1.

### B4. Calculs purs : esquive, chance, dégâts, aperçu — M
*En tant que joueur, je veux que chaque chiffre affiché soit exact afin de décider sur des informations vraies (D-043, D-062).*
- Les **tests de référence** de `05_plan_tests.md`, §2 (dégâts et chances) passent tous.
- Étant donné un calcul de dégâts inférieur à 1, quand l'attaque touche, alors les dégâts valent 1 (spec 1, critère 4).
- `apercuAttaque` renvoie coût, chance, dégâts, effet et relation de type, et ses dégâts sont ceux qu'inflige la résolution (spec 1, critère 19).
Dépendances : B3.

### B5. Blessures — M
*En tant que joueur, je veux que les blessures suivent des règles visibles afin que chaque coup ait une conséquence prévisible.*
- R24 : une basique qui touche à au moins 20 % des PV max déclenche un tirage à 40 % ; sous 20 %, aucun tirage (spec 2, critères 1 et 2). Cas limite : 18 dégâts sur 90 PV donne un tirage.
- R26 bis : une basique aux pattes inflige la boiterie, sans tirage ni seuil.
- R25 : une signature qui touche applique toujours la blessure de zone ; celle du Stégosaure ajoute la plaie perforante (spec 2, critère 4).
- Saignement : 4 % des PV max par tour, 3 tours, deux au plus ; fracture et boiterie ne se cumulent pas (R30) ; boiterie : Agilité × 0,75 et régénération − 1.
Dépendances : B4.

### B6. Résolution d'un tour — L
*En tant que joueur, je veux que chaque tour se résolve dans un ordre clair afin de comprendre ce qui s'est passé.*
- Ordre R3 (Agilité effective, égalité au joueur) ; action annulée d'un dinosaure mis K.O. avant d'agir, endurance intacte (spec 1, critères 5 et 11).
- Souffler (+ 5, plus la régénération de 3, plafond 10 ; spec 2, critère 6) ; séquence de trois signatures depuis 10 d'endurance, quatrième refusée (spec 2, critère 16).
- Fuite du joueur (R9) : coup gratuit si plus lent ; K.O. pendant la fuite = défaite dans le prototype ; fuite bloquée par la boiterie (spec 1, critères 6 et 7 ; spec 2, critère 20).
- Fin de combat : victoire, défaite, fuite du joueur, fuite de l'animal, nul au 60e tour.
- Liste d'événements conforme à `02_architecture.md`, §2.5 ; déterminisme (spec 1, critère 8).
Dépendances : B2, B5.

### B7. Adversaire et télégraphe — M
*En tant que joueur, je veux un adversaire qui joue bien et qui annonce ses gros coups afin d'avoir un tour pour réagir.*
- R35 à R38 conformes à `02_architecture.md`, §3 ; égalités départagées par la zone (gorge, flanc, pattes) puis basique avant signature.
- Télégraphe : basique et annonce au même tour, signature au tour suivant **à la zone annoncée**, endurance dépensée à l'exécution, annulation si K.O. (spec 2, critères 15 et 22 ; R33, R34).
- R37 : un animal sauvage plus rapide, sous 15 % de ses PV, qui ne boite pas, fuit ; s'il boite, il ne fuit pas.
Dépendances : B6.

### B8. Simulateur JS et parité avec le simulateur Python — M
*En tant qu'équipe, je veux simuler des milliers de combats sans interface afin de prouver que le moteur JS se comporte comme le modèle équilibré.*
- `npm run test:sim` lance 4 000 combats par duel (IA contre IA, sans fuite d'animal) et compare aux **valeurs de référence** de `05_plan_tests.md`, §3 : taux de victoire à ± 2,5 points, médiane de tours à ± 1, part de chaque zone à ± 4 points.
- Le même outil mesure « joueur glouton contre animal sauvage » (section 3.2 du plan de tests) à ± 3 points.
- Un écart hors tolérance fait échouer le test et affiche le duel et la valeur attendue.
Dépendances : B7.

---

## Interface

### B9. Accueil, choix du dinosaure, rencontre — S
*En tant que testeur, je veux comprendre le ton, choisir mon dinosaure et savoir contre quoi je me bats afin de commencer sans explication de l'observateur.*
- L'accueil affiche l'avertissement de ton ; « J'ai compris » débloque le son (F14).
- Le choix propose les 2 espèces avec une ligne chacune ; l'adversaire est tiré au sort et annoncé (« Un Ornitholestes sauvage surgit. ») avant le combat (Q3).
- Les paramètres `testeur`, `appareil`, `graine`, `observateur` sont lus dans l'adresse.
Dépendances : B3.

### B10. Écran de combat : mise en page et informations permanentes — L
*En tant que joueur, je veux voir PV, endurance, blessures, ordre du tour et annonce adverse sur un seul écran afin de décider sans chercher.*
- U1 à U4, U14 à U16, U23 à U26 de `ux_ecran_combat.md` ; maquettes ordinateur et mobile (§4).
- À 360 × 640 et 1024 × 640 : aucun défilement pour atteindre une action, aucune cible sous 48 × 48 px (critère 14, test Playwright).
- Bannière avec signature, zone et effet ; repère « dans 1 tour » ; aucune information au survol.
Dépendances : B7, B9.

### B11. Sélection en deux temps, aperçu, actions et grisés — M
*En tant que joueur, je veux viser une zone, lire le risque, puis confirmer afin de ne jamais jouer par erreur.*
- U5 à U13 ; deux touchers par attaque (D-064) ; dégâts exacts (D-062) ; texte d'effet (sous le seuil, tirage 40 %, boiterie garantie, blessure déjà présente, signature).
- Fuir : coup gratuit annoncé, confirmation si « fuite coûteuse » ; grisés avec leur raison.
- Critères 1 à 8, 15 et 17 de l'écran de combat.
Dépendances : B10.

### B12. Résolution animée, journal de combat et ressenti — L
*En tant que joueur, je veux sentir chaque coup et lire ce qui s'est passé afin que le combat « claque » et reste compréhensible.*
- File d'animation pilotée par `evenements` ; séquence F16 ; tour animé ≤ 2,5 s, accéléré × 3 par un toucher (critères 9 et 12 du ressenti et de l'écran).
- Arrêt sur impact, tremblement, nombre de dégâts, barre fantôme, manqué, blessure, K.O., zoom de signature, respiration (F1 à F10) ; mouvement réduit (F18).
- 4 sons CC0 (F11 à F15) ; bouton son mémorisé ; `public/sons/sources.md` rempli.
- Journal : 3 lignes visibles sur ordinateur, une à une sur mobile, complet derrière un bouton.
Dépendances : B11.

### B13. Écran de fin — S
*En tant que joueur, je veux savoir pourquoi j'ai gagné ou perdu, puis décider seul de rejouer, afin que l'envie de recommencer soit mesurable.*
- U20 et U21 : issue, tours, dégâts infligés et subis, attaques touchées sur tentées avec la chance moyenne affichée, blessures qui resteraient, plaie perforante signalée.
- « Nouveau combat » ramène au choix du dinosaure ; « Arrêter » ramène à l'accueil ; **aucun enchaînement automatique, aucun compte à rebours**.
Dépendances : B12.

### B14. Journal de partie et export — M
*En tant qu'observateur, je veux un journal complet et exportable afin d'appliquer la règle de go / no-go sans compter à la main.*
- Un enregistrement par combat avec tous les champs de `02_architecture.md`, §6 ; `lance_par` correct (premier, puis joueur).
- `temps_visee_s`, `erreurs_visee`, `temps_decision_s` mesurés selon U28 (critère 16 de l'écran).
- Export en fichier JSON ; effacement seulement avec `?observateur=1` et confirmation ; aucune donnée personnelle.
Dépendances : B13.

---

## Mise en ligne

### B15. Déploiement et recette sur appareils réels — M
*En tant que Pierre, je veux un lien qui marche sur ordinateur et sur téléphone afin de lancer le playtest P.3.*
- Une action GitHub construit et publie sur GitHub Pages à chaque fusion sur `main`.
- La recette manuelle de `05_plan_tests.md`, §5 est passée sur un ordinateur (Chrome et Firefox ou Safari), un iPhone (Safari) et un Android (Chrome), et son compte rendu est écrit dans `docs/recette.md`.
- Tous les tests automatiques passent sur la version publiée.
Dépendances : B14.

---

## Définition de « terminé » pour le prototype

1. B1 à B15 terminés, critères cochés.
2. `npm test`, `npm run test:sim` et `npm run test:e2e` verts.
3. Recette manuelle passée sur les trois appareils.
4. `docs/questions.md` ne contient aucune question bloquante sans réponse de Pierre.
5. Le lien de playtest fonctionne avec les paramètres `testeur` et `appareil`, et l'export du journal produit un fichier lisible.
