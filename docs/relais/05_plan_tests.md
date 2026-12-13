# Plan de tests du prototype de combat — « Crétacé Noir »

*Version 1.0 (10 décembre 2026, session P.2). Les valeurs exactes de la section 2 sont calculées par les formules des specs (vérifiées au script le 9 décembre). Les valeurs statistiques de la section 3 viennent du simulateur Python (`outils/simulateur_combat_1-4.py`, réglage 1.4-A, `zone_annoncee_fixe=True`, 4 000 combats par duel, graine 1, mesure du 10 décembre).*

---

## 1. Stratégie

| Niveau | Outil | Quoi | Quand |
|---|---|---|---|
| Unitaire moteur | Vitest | Chaque règle du périmètre (R1 à R45 concernées), tests de référence exacts (§2) | À chaque commit |
| Unitaire ressenti | Vitest | Formules F1 à F3 (§2.6), file d'animation qui n'utilise pas le générateur du combat | À chaque commit |
| Parité statistique | `npm run test:sim` | Taux de victoire, durées, zones et signatures contre le simulateur Python (§3) | Avant chaque fusion qui touche `src/moteur/` ou `donnees/` |
| Fumée de rendu | Playwright | Parcours complet et tailles à 360 × 640 et 1024 × 640 (§4) | Avant chaque fusion qui touche `src/interface/` |
| Recette manuelle | Grille (§5) | Ordinateur, iPhone, Android | Avant la mise en ligne pour P.3 |

**Règle :** un test de référence ne se modifie jamais pour faire passer le code. Si une valeur semble fausse, on l'écrit dans `docs/questions.md` et on prévient Pierre.

---

## 2. Tests de référence exacts

Adultes, PV et endurance pleins, aucune blessure sauf mention.

### 2.1 Ton Stégosaure contre un Ornitholestes (avantage de type × 1,25 ; esquive de l'Ornitholestes 22 %)

| Zone | Attaque | Dégâts | % des PV (90) | Chance (exacte → affichée) | Effet affiché |
|---|---|---|---|---|---|
| Gorge | Basique | **27** | 30 % | 42,9 % → **43 %** | blessure 40 % : saignement |
| Gorge | Signature | **54** | 60 % | 42,9 % → 43 % | saignement garanti + plaie perforante |
| Flanc | Basique | **18** | 20 % | 70,2 % → **70 %** | blessure 40 % : fracture (seuil atteint pile) |
| Flanc | Signature | **36** | 40 % | 70,2 % → 70 % | fracture garantie + plaie perforante |
| Pattes | Basique | **14** | 15,6 % | 62,4 % → **62 %** | boiterie garantie |
| Pattes | Signature | **29** | 32,2 % | 62,4 % → 62 % | boiterie garantie + plaie perforante |

### 2.2 Ton Ornitholestes contre un Stégosaure (désavantage × 0,80 ; aucune esquive, l'Ornitholestes est plus agile)

| Zone | Attaque | Dégâts | % des PV (130) | Chance | Effet affiché |
|---|---|---|---|---|---|
| Gorge (vulnérable) | Basique | **17** | 13,1 % | **55 %** | pas de blessure (moins de 20 % des PV) |
| Gorge | Signature | **34** | 26,2 % | **70 %** (55 + 15) | saignement garanti |
| Flanc (blindé) | Basique | **9** | 6,9 % | **90 %** | pas de blessure |
| Flanc | Signature | **18** | 13,8 % | **95 %** (plafond) | fracture garantie |
| Pattes (vulnérable) | Basique | **9** | 6,9 % | **80 %** | boiterie garantie |
| Pattes | Signature | **18** | 13,8 % | **95 %** (plafond) | boiterie garantie |

### 2.3 Fuite

- Ton Stégosaure (Agilité 30) contre un Ornitholestes (85) : fuite avec coup gratuit ; `apercuFuite.degatsMax` = **17** (meilleure basique de l'Ornitholestes, à la gorge). Avec 17 PV ou moins : « fuite coûteuse ».
- Ton Ornitholestes contre un Stégosaure : pas de coup gratuit (`coupGratuit = false`).
- Un Ornitholestes sauvage à **13 PV** (sous 13,5 = 15 % de 90), plus agile, sans boiterie : il fuit à son tour. À **14 PV** : il ne fuit pas. Boiteux à 13 PV : il ne fuit pas.

### 2.4 Endurance et blessures

- Signatures enchaînées depuis 10 : permises à 10, 8 et 6 ; refusée à 4 (spec 2, critère 16).
- Souffler à 5 : 5 + 5 = 10, puis régénération plafonnée à 10. Souffler à 1 : 1 + 5 + 3 = 9.
- Saignement : **4** PV par tour sur un Ornitholestes (3,6 arrondi), **5** sur un Stégosaure (5,2 arrondi), 3 tours.
- Boiterie : Agilité de l'Ornitholestes 85 → **64** ; du Stégosaure 30 → **23** (22,5 arrondi au plus proche). Régénération 3 → 2.
- Fracture : Force de l'Ornitholestes 45 → **34** ; du Stégosaure 35 → **26**.
- Ornitholestes boiteux (64) contre Stégosaure (30) : esquive (64 − 30) × 0,4 % = **13,6 %** ; basique du Stégosaure à la gorge : 55 % × 0,864 = **47,5 %** (affiché 48 %).
- Troisième saignement : le plus ancien est retiré (deux au plus).

### 2.5 Télégraphe (D-063)

- Un adversaire qui choisit une signature annonce et frappe d'une basique le même tour ; au tour suivant, la signature frappe **la zone annoncée**, et 5 d'endurance sont dépensés à ce moment-là.
- Si l'adversaire est mis K.O. avant l'exécution : `annonce_annulee`, aucune endurance dépensée.
- Le moteur accepte `annonce` et `executerSignature` pour les deux camps (le simulateur en a besoin) ; l'interface ne les envoie jamais pour le joueur.

### 2.6 Ressenti (formules F1 et F2)

| Coup | Dégâts / PV max | Arrêt (ms) | Tremblement (px) |
|---|---|---|---|
| Ornitholestes → Stégosaure, basique gorge | 17 / 130 | **90** | **5** |
| Ornitholestes → Stégosaure, signature gorge | 34 / 130 | **101** | **7** |
| Stégosaure → Ornitholestes, basique pattes | 14 / 90 | **92** | **5** |
| Stégosaure → Ornitholestes, basique flanc | 18 / 90 | **96** | **6** |
| Stégosaure → Ornitholestes, basique gorge | 27 / 90 | **104** | **8** |
| Stégosaure → Ornitholestes, signature gorge | 54 / 90 | **120** | **12** (plafond) |

Les formules utilisent les **dégâts réellement infligés** (pas plus que les PV restants).

---

## 3. Valeurs de référence statistiques (parité avec le simulateur)

**Politiques du simulateur JS** (`outils/simulation.js`) :
- **IA contre IA** : les deux camps utilisent `choisirActionIA` (annonce comprise), sans fuite d'animal sauvage.
- **Joueur glouton** : même évaluation que l'IA (§3.2 de l'architecture), mais la signature frappe tout de suite (pas d'annonce), et le joueur ne fuit jamais ; l'adversaire est un animal sauvage (R37 active).

Les tirages diffèrent de ceux de Python : on compare des **moyennes sur 4 000 combats**, avec les tolérances indiquées.

### 3.1 IA contre IA (tolérances : victoire ± 2,5 points ; médiane ± 1 tour ; zones ± 4 points ; signatures ± 4 points)

| Joueur → adversaire | Victoire du joueur | Médiane (10e–90e centile) | Zones du joueur G / F / P | Part des signatures | Souffler |
|---|---|---|---|---|---|
| Stégosaure → Stégosaure | **51,9 %** | 8 (5–13) | 77,9 / 5,5 / 16,6 % | 26,0 % | 0 |
| Stégosaure → Ornitholestes | **71,7 %** | 6 (4–8) | 9,3 / 50,1 / 40,6 % | 36,7 % | 0 |
| Ornitholestes → Stégosaure | **23,6 %** | 6 (4–8) | 75,7 / 3,2 / 21,1 % | 36,1 % | 0 |
| Ornitholestes → Ornitholestes | **66,8 %** | 4 (4–6) | 41,8 / 27,7 / 30,5 % | 45,8 % | 0 |

*Lecture :* dans un miroir, le joueur agit en premier à égalité d'Agilité (R3) : d'où 52 % et 67 %. « Souffler » n'est jamais choisi (R-026, connu).

### 3.2 Joueur glouton contre animal sauvage (tolérance ± 3 points)

| Joueur → animal sauvage | Victoire | Défaite | Fuite de l'animal | Médiane |
|---|---|---|---|---|
| Stégosaure → Stégosaure | **44,9 %** | 55,1 % | 0 % | 8 (5–13) |
| Stégosaure → Ornitholestes | **75,3 %** | 24,6 % | 0 % | 5 (4–8) |
| Ornitholestes → Stégosaure | **30,8 %** | 69,2 % | 0 % | 5 (4–8) |
| Ornitholestes → Ornitholestes | **64,4 %** | 34,7 % | 0,9 % | 4 (2–6) |

*Ce que vivra un testeur :* avec l'adversaire tiré au sort (Q3), il gagne environ 60 % de ses combats avec le Stégosaure et 48 % avec l'Ornitholestes (s'il joue aussi bien que le joueur glouton).

---

## 4. Tests de fumée Playwright

À 360 × 640 et à 1024 × 640, avec `?graine=42&testeur=T0&appareil=mobile` :
1. Accueil → « J'ai compris » → choix du Stégosaure → rencontre annoncée → écran de combat.
2. Tous les boutons d'action ont une boîte d'au moins 48 × 48 px, et le panneau d'actions est entièrement visible sans défilement.
3. Toucher « Gorge » n'envoie aucune action ; toucher « Basique » lance la résolution (deux touchers).
4. En jouant « Basique au flanc » jusqu'à la fin, l'écran de fin s'affiche, et aucun combat ne démarre tant que « Nouveau combat » n'est pas touché (attendre 10 s et vérifier).
5. « Arrêter » → « Exporter le journal » produit un fichier JSON avec un enregistrement dont `lance_par = "premier"` et les champs de visée renseignés.

---

## 5. Recette manuelle (sur chaque appareil : ordinateur, iPhone, Android)

| # | Vérification | Réf. |
|---|---|---|
| 1 | L'avertissement de ton s'affiche ; le son marche après « J'ai compris » | F14 |
| 2 | Les chiffres de l'aperçu correspondent au §2 (Stégosaure contre Ornitholestes, gorge : 27 dégâts, 43 %) | D-062 |
| 3 | Aucune information n'exige le survol (tout est lisible au doigt) | U25 |
| 4 | Viser au doigt est facile ; changer de zone ne joue rien | U5, R-019 |
| 5 | La bannière d'annonce montre la signature, la zone et « dans 1 tour », et la signature frappe bien cette zone | U14, D-063 |
| 6 | Un coup à 60 % des PV se sent nettement plus qu'un coup à 13 % | F1, F2 |
| 7 | « Manqué » ne fait ni pause ni tremblement | F5 |
| 8 | Un toucher pendant la résolution accélère sans rien sauter dans le journal | U17 |
| 9 | Le bouton son coupe le son, et l'état reste après rechargement | F13 |
| 10 | Avec « réduire les animations » activé dans le système : ni tremblement, ni zoom, ni respiration | F18 |
| 11 | Rotation du téléphone pendant le choix : la sélection reste | ux §7 |
| 12 | Double toucher rapide sur une attaque : une seule action | ux §7 |
| 13 | Onglet en arrière-plan pendant la résolution : reprise sans saut | ressenti §6 |
| 14 | Écran de fin : récapitulatif complet ; aucun nouveau combat automatique | U20, U21 |
| 15 | Le journal exporté contient `testeur_id`, `appareil`, les graines et les mesures de visée | protocole §6 |
| 16 | Aucun texte en dur hors `textes_combat.json` (changer un texte dans le JSON le change à l'écran) | CLAUDE.md |

Le compte rendu va dans `docs/recette.md` : appareil, navigateur, version, résultat de chaque ligne, captures en cas d'échec.

---

## 6. Traçabilité (règle → test)

| Règles | Fichier de test |
|---|---|
| R3, R5 à R7, R9, R12, R19, R40 à R43 | `tests/tour.test.js` |
| R10 à R18, D-062 (aperçu = résolution) | `tests/calculs.test.js`, `tests/apercu.test.js` |
| R20 à R23 | `tests/endurance.test.js` |
| R24 à R30 (périmètre du prototype) | `tests/blessures.test.js` |
| R31 à R39, D-063 | `tests/ia.test.js`, `tests/telegraphe.test.js` |
| Données (validation) | `tests/donnees.test.js` |
| F1 à F3, F18, F19 | `tests/ressenti.test.js` |
| Parité (§3) | `outils/simulation.js` via `npm run test:sim` |
| U1, U14, U23, critère 14 | `tests/e2e/fumee.spec.js` |
