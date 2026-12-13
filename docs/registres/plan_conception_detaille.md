# Plan de conception détaillé — « Crétacé Noir » (POC)

*Version 2.0 (10 décembre 2026), rédigé par le Producteur du studio. Base : fiche de conception v2.6 et registre des décisions (D-001 à D-069). Remplace la v1.9 (changements en section 12).*

---

## 0. Où on en est (état au 10 décembre 2026)

| Étape | Statut | Référence |
|---|---|---|
| Fiche de conception | **v2.6** (7 décembre) ; v2.7 à faire, non urgente (D-062 à D-064, D-066 à D-068) | `fiche_conception_jeu_dinosaures_v2.md` |
| Plan détaillé en deux boucles | Validé | Ce document, sections 2 à 5 |
| 0.1 Registres et décisions | **Terminée** | `registre_decisions.md` (D-001 à D-069), `registre_risques.md` (R-001 à R-033), `glossaire.md` |
| 0.2 Vision, critères, protocole de playtest | **Terminée** (D-039) | `vision.md` (v1.2), `protocole_playtest.md` (v1.4) |
| 1.1 à 1.4 bis Combat (specs, données, équilibrage) | **Validées**, porte 1A franchie (D-061) | `spec_combat_partie1.md` (v1.3), `spec_combat_partie2.md` (v1.5), `contenu_combat_especes.md` (v1.2), `equilibrage_combat.md` (v1.2) |
| P.1 Écran de combat et ressenti minimal | **Validée** (D-062 à D-065) | `ux_ecran_combat.md` (v1.1), `spec_ressenti_minimal.md` (v1.0) |
| **P.2 Pack de relais du prototype** | **Validée** (D-066 à D-069, 10 décembre) | `relais_prototype/` (00 à 05) |
| **Développement du prototype** | **Prochaine étape** (Claude Code, piloté par Pierre, 2 à 3 semaines) | `relais_prototype/04_backlog.md` |
| P.3 Playtest, puis 1B à 7 | Non commencées | |

**Décisions verrouillées depuis la v1.9 (session P.2) :** prototype avec le Stégosaure et l'Ornitholestes adultes (D-066) ; rendu en HTML et CSS sans moteur de jeu, hébergement GitHub Pages, écart assumé avec « Phaser ou canvas » (D-067) ; joueur qui choisit son dinosaure, adversaire tiré au sort et annoncé, combats indépendants (D-068) ; pack de relais validé, avec parité statistique et durée de 2 à 3 semaines (D-069).

**Décisions verrouillées avant :** session P.1 (D-062 à D-065) ; porte 1A (D-061) ; Q4 et Q5 (D-059, D-060) ; réglage du combat et quatrième espèce (D-052 à D-058).

**Restent ouverts :** mur du souvenir (D-026), nom du Doc (D-027), style graphique (D-028), titre définitif (D-029). Edmontosaurus reporté hors POC (D-024). Ambiguïté 16, deuxième moitié (capacité de fuite pour une autre espèce), à trancher en 2.2.

**Prochaine étape :** développement du prototype par Claude Code (backlog B1 à B15), puis playtest P.3. Aucune session de conception de la boucle 2 avant le go (section 4).

---

## 1. En bref

- **Deux boucles au lieu d'un long tunnel sur papier.**
  - **Boucle 1, « Le combat est-il amusant ? »** : 9 sessions (plus la 1.4 bis, absorbée sans session ajoutée). Elle se termine par un prototype de combat jouable, un playtest, puis une décision « on continue / on retravaille le combat ».
  - **Boucle 2, « La boucle complète du POC »** : 20 sessions. Elle couvre la capture, l'exploration et le carnet, la croissance, l'économie, la moralité, le contenu, l'interface (ordinateur et mobile), le style graphique, la technique et le pack de relais final.
- **29 sessions, plus une marge de 2, soit 31 au total.** Sessions faites : 0.1, 0.2, 1.1 à 1.4 (et 1.4 bis), P.1, P.2, soit **8 sur 29**. Reste P.3 dans la boucle 1.
- **Calendrier révisé :** le développement du prototype prend 2 à 3 semaines calendaires (D-069, R-011), et non 1 à 2. Le premier combat jouable arrive donc vers la fin décembre ou début janvier, selon la disponibilité de Pierre pendant les fêtes.
- **La quatrième espèce n'ajoute pas de session**, mais elle alourdit le contenu et les assets (section 5 et R-013) : +4 textes de carnet, +1 fiche de Dex complète, +2 sprites et +12 animations. Aucune compensation n'est imposée à ce stade (D-057) ; elle sera réexaminée en 1.5 et en 4.2.
- **Le carnet et les lieux sont absorbés dans les sessions existantes** (1.5, 2.2, 2.3, 3.1, 3.2). **Le mobile est ajouté en phase 3** (sessions 3.3 et 3.4, D-040) ; la marge passe de 4 à 2 sessions pour compenser (R-017, R-020).
- **Chaque phase a une définition de « prêt » et de « terminé »** (section 3), et chaque porte de sortie comprend un `Scope check`.

---

## 2. Vue d'ensemble

| Boucle | Phase | Sessions | Porte de sortie |
|---|---|---|---|
| **1. Le combat est-il amusant ?** | 0. Cadrage et vision | 2 (terminée) | Vision, critères mesurables et protocole de playtest validés |
| | 1A. Combat (spec, données, équilibrage) | 4 (faites, plus 1.4 bis) | Aucune stratégie dominante en simulation (validée, D-061) |
| | P. Prototype de combat | 3 (P.1 et P.2 faites) | **Décision : continuer ou retravailler le combat**, sur ordinateur et sur mobile |
| **2. La boucle complète** | 1B. Capture, carnet, croissance, économie, moralité | 5 | 5 specs validées, simulations économie et dosage dans les cibles |
| | 2. Contenu du POC | 4 | Playtest mental d'une partie complète sans trou |
| | 3. UX et UI (ordinateur et mobile) | 4 | Chaque écran : « que faire, pourquoi j'ai perdu », lisible sur les deux tailles |
| | 4. Direction artistique et ressenti | 3 | Liste d'assets chiffrée, produisible, droits clairs |
| | 5. Consolidation technique | 1 | Chaque spec a son test |
| | 6. Plan de production | 2 | Backlog ordonné sur les étapes 2 à 6 de la fiche v2 |
| | 7. Passage de relais | 1 | Un développeur sans contexte peut démarrer |
| **Total** | | **29 + 2 de marge** (9 en boucle 1, 20 en boucle 2) | |

**Lien avec les 6 étapes de réalisation de la fiche v2 :** la boucle 1 conçoit et fait coder l'étape 1 (combat), avec un prototype à 2 espèces (D-066). La boucle 2 conçoit les étapes 2 (capture et carnet niveaux 0 à 2), 3 (camp et économie, mise en page mobile), 4 (zone et monde, lieux, carnet complet) et 6 (finition). L'étape 5 (arène, optionnelle) n'est pas conçue ici.

---

## 3. Définitions communes

**Une spec est « prête » à être rédigée** quand ses dépendances sont validées, les décisions qui la bloquent sont prises, et les données dont elle a besoin existent.

**Une phase est « terminée »** quand :
1. Ses livrables suivent le modèle obligatoire et passent le contrôle qualité du projet.
2. Chaque règle a un critère d'acceptation au format « Étant donné… quand… alors… ».
3. Les registres (décisions, risques, glossaire) sont à jour.
4. Un `Scope check` ne montre aucune dérive non compensée.
5. Pierre a validé la porte.

**Rituel d'une session :** cadrage, options, décision (3 questions au plus), livrable dans un document du projet, revue croisée par un autre rôle, mise à jour des registres.

---

## 4. Boucle 1 — Le combat est-il amusant ? (9 sessions)

### Phase 0 — Cadrage et vision (2 sessions, terminée)

| # | Étape | Commande | Livrable | Statut |
|---|---|---|---|---|
| 0.1 | Registres, glossaire, décisions du plan | `Décision` | `registre_decisions.md`, `registre_risques.md`, `glossaire.md` | **Fait** |
| 0.2 | Document de vision d'une page, critères de réussite mesurables, groupe de testeurs et protocole de playtest | `Atelier vision` | `vision.md`, `protocole_playtest.md` | **Fait, validé le 5 décembre (D-039)** |

**Critères de réussite (validés, D-032 et D-033) :**

| Moteur de plaisir | Critère | Comment on le mesure |
|---|---|---|
| « Encore un combat » | Au moins 3 combats enchaînés sans y être poussé | Le testeur joue librement 15 minutes ; on compte les combats lancés de lui-même |
| « Encore un combat » | 5 à 10 tours par combat, soit 2 à 4 minutes | Journal de partie automatique |
| « La bonne dose » | Moins de 10 % de surdoses chez un joueur qui lit tous les indices ; 15 à 30 % de réveils chez un joueur pressé | Simulations, puis journal de partie |
| « Mon dinosaure a une histoire » | Le testeur donne un nom à au moins un dinosaure ou raconte un de ses combats | Entretien après la partie |
| « Mon profil, mes choix » | Le testeur sait nommer son profil et le choix qui l'a forgé | Entretien après la partie |
| « Le carnet se remplit » | Au moins 3 testeurs sur 5 retournent explorer pour compléter une fiche, sans y être poussés | Journal de partie (retours vers un lieu ou une fiche) et entretien |
| Global | Partie complète en 45 à 90 minutes | Chronomètre |

**Groupe de testeurs (validé, D-032) :** Pierre, plus 3 à 5 testeurs adultes, dont au moins un qui ne joue pas aux jeux de collecte. Les testeurs sont désignés « Testeur n°1, Testeur n°2… » dans les documents ; Pierre gère leur liste de son côté. Les résultats de Pierre ne comptent pas dans le go / no-go (D-036). Le journal de partie automatique est spécifié dans `relais_prototype/02_architecture.md` (§6).

### Phase 1A — Combat (4 sessions, faites, porte validée)

| # | Étape | Commande | Statut | Résultat |
|---|---|---|---|---|
| 1.1 | Spec combat, partie 1 : tour, actions, dégâts | `Spec combat` | **Validée** (v1.3) | Capacité de fuite (R9 bis), Allosaurus à 7, Dryosaurus signature 10 +10 ; fonction `apercuAttaque` |
| 1.2 | Spec combat, partie 2 : endurance, blessures, adversaire, fin de combat | `Spec combat` | **Validée** (v1.5) | Capacité de fuite, signature de dégâts du Dryosaurus, zone annoncée fixée (D-063) |
| 1.3 | Données de combat des espèces : vérification scientifique, attaques chiffrées, zones | `Spec contenu dinosaures` (partie combat) | **Validée** (v1.2) | Cinq espèces, contrôles recalculés le 7 décembre |
| 1.4 | Équilibrage : simulation de milliers de combats | `Équilibrage combat` | **Validée** (réglage 1.4-A) | Voir le bilan ci-dessous |
| 1.4 bis | Quatrième espèce : Dryosaurus, capacité et signature (absorbée, sans session ajoutée) | `Équilibrage combat` | **Validée**, réconciliée le 7 décembre | Q4 = option B (D-059) |

**Bilan de 1.4 (détail dans `equilibrage_combat.md`) :**

| Cible | Résultat | Suite |
|---|---|---|
| 60 à 75 % de victoires avec l'avantage de type à rang égal | Tenue (70 / 74 / 74 % avec la zone annoncée fixe, D-063), sauf Dryosaurus contre Diplodocus (53 % en symétrique, 62 % avec un joueur réaliste qui utilise la capacité) | Accepté (D-055), R-030 traité |
| 5 à 10 tours par combat | Tenue, sauf duels blindés (Stégosaure–Diplodocus, 11 à 12 tours, hors prototype) | R-025, après P.3 |
| Aucune action choisie à plus de 60 % par l'adversaire optimal | La gorge reste choisie à 74–80 % contre le Stégosaure (76 % mesurés le 10 décembre) | Assumé (D-049, R-023) ; central dans le prototype |
| Aucune signature ne tue un adulte à PV pleins | **Tenue** à puissance 7 | **R-031 résolu (D-060)** |
| 40 à 60 % de victoires au premier essai contre l'alpha | Dépend de l'équipe : trivial avec un trio d'adultes (R-027), quasi imbattable sans Rapide (R-028) | À observer en 2.4 |
| Souffler sert à quelque chose | Jamais choisi en simulation, y compris dans les 4 duels du prototype (R-026, qualifié) | À observer en P.3 |

### Phase P — Prototype de combat (3 sessions, plus le développement)

| # | Étape | Livrable | Statut |
|---|---|---|---|
| P.1 | Écran de combat (aperçu chiffré, deux touchers, télégraphe avec zone, liste des actions), ordinateur et mobile, et ressenti minimal | `ux_ecran_combat.md` (v1.1), `spec_ressenti_minimal.md` (v1.0) | **Validée** (D-062 à D-065, 9 décembre) |
| P.2 | Pack de relais du prototype : périmètre, conventions pour Claude Code, architecture (moteur pur, adversaire, journal de partie, mise en ligne), données JSON, backlog de 15 récits, plan de tests avec valeurs de référence | `relais_prototype/` (00 à 05) | **Validée** (D-066 à D-069, 10 décembre) |
| — | **Développement par Claude Code**, piloté par Pierre (hors sessions de conception, **2 à 3 semaines calendaires**, environ 16 jours de travail) | Prototype jouable en ligne : Stégosaure et Ornitholestes, graphismes provisoires, ordinateur et mobile | **Prochaine étape** |
| P.3 | Playtest selon le protocole (v1.4), sur ordinateur et sur mobile, bilan chiffré, corrections des specs. Points à observer : lisibilité du télégraphe (D-063), effet de l'aperçu chiffré sur le plaisir (D-062), fuite punitive (R-032), usage de Souffler (R-026), gorge contre le Stégosaure (R-023), temps de visée et de décision | `bilan_playtest_combat.md` | |

**Format du prototype (D-066, D-068) :** le joueur choisit le Stégosaure ou l'Ornitholestes ; l'adversaire sauvage est tiré au sort parmi les deux et annoncé ; chaque combat est indépendant. Victoire attendue pour un joueur qui joue bien : environ 60 % avec le Stégosaure, 48 % avec l'Ornitholestes (`relais_prototype/05_plan_tests.md`, §3.2). La Foulée de fuite et l'alpha ne sont pas dans le prototype ; R-029 et R-031 se mesurent en simulation.

**Porte de sortie (go / no-go) :**
- **Go :** au moins 3 testeurs externes sur 5 enchaînent 3 combats ou plus (3 sur 4, ou 3 sur 3, si moins de testeurs), avec au moins une réussite sur chaque appareil représenté (D-041). On passe à la boucle 2.
- **No-go :** on reste sur le combat (une ou deux sessions de correction, puis un nouveau playtest). On ne conçoit rien d'autre sur un combat qui n'amuse pas.

---

## 5. Boucle 2 — La boucle complète du POC (20 sessions)

### Phase 1B — Systèmes cœur suite (5 sessions)

L'ordre des consignes est conservé : capture, croissance, économie, moralité et loyauté. Le carnet se loge dans la spec capture.

| # | Étape | Commande | Points à trancher |
|---|---|---|---|
| 1.5 | Spec capture : pistage, indices **et carnet du naturaliste** (niveaux de savoir 0 à 3, effet sur la fourchette de poids, règle exacte du niveau 3, lieux à découvrir) | `Spec capture` | Nombre d'indices, largeur de la fourchette selon la qualité de lecture et le niveau de savoir, règle du niveau 3, délais pour éviter un carnet « coché » ; poids de référence des cinq espèces (contenu v1.2, Dryosaurus 70 à 110 kg) ; **comment et où le Dryosaurus s'obtient** (D-058) ; réexamen de la charge du carnet à 20 déblocages (D-057) |
| 1.6 | Spec capture : dosage et vol d'œufs, avec équilibrage du dosage | `Spec capture` + `Équilibrage dosage` | Fenêtre de dose sûre selon les PV restants (blessures de la spec 2), risque de retour des parents par œuf ; effet de la boiterie garantie (fuite bloquée) sur la capture |
| 1.7 | Spec croissance | `Spec croissance` | Victoires et repas pour passer adulte, éclosion, bonus de vétéran, cicatrices |
| 1.8 | Spec économie, avec modificateurs de profil exposés (valeur neutre 1,0) et simulation d'une boucle de 30 minutes | `Spec économie` + `Équilibrage économie` | Grille de prix, règle « soigner ≈ valeur de vente de l'animal blessé », rapatriement (R44), le carnet ne rapporte pas d'argent directement |
| 1.9 | Spec moralité et loyauté, remplissage des modificateurs de profil, nouvelle simulation économique avec les 3 profils | `Spec moralité` + `Équilibrage économie` | Barème des jauges, seuil de profil, refus d'ordre rendu visible ou déterministe (R-009) |

### Phase 2 — Contenu du POC (4 sessions)

| # | Étape | Livrable |
|---|---|---|
| 2.1 | Le Doc et le rival : noms, répliques, deux scènes du rival avec variantes par profil | `contenu_personnages.md` |
| 2.2 | Dilemmes, messages de mort (une seule version, D-023), fiches du Dex (science et humour noir, hypothèses et discordances signalées, D-051, **dont l'absence de trace fossile de la Foulée de fuite du Dryosaurus**), **20 textes de carnet (4 niveaux × 5 espèces)**, **décision sur la portée de la capacité de fuite pour une autre espèce (ambiguïté 16)**, voix définitive des textes de l'écran de combat (`textes_combat.json`) | `contenu_textes.md` |
| 2.3 | Objets du Doc, indices de pistage par espèce, textes des attaques et des signatures (noms définitifs, dont « Foulée de fuite » et « Ruade lourde »), **5 à 6 lieux à découvrir du Morrison** | `contenu_objets_indices.md` |
| 2.4 | Combat de l'alpha (Allosaurus), 3 épilogues, contrôle de distance avec Pokémon, `Playtest mental` d'une partie complète (dont un départ en juvénile face au rival, ambiguïté 8) | `contenu_alpha_epilogues.md`, compte rendu |

**Budget de texte (plafond) :** environ 30 répliques du Doc ; 2 scènes du rival × 3 variantes de profil ; 4 dilemmes ; 3 épilogues de 150 mots au plus ; **5 fiches de Dex complètes** (4 capturables et l'alpha ; les 8 autres restent des silhouettes) ; **20 textes de carnet d'environ 40 mots au plus** ; 5 à 6 lieux avec une description courte. Par rapport à la v1.5 : +1 fiche de Dex et +4 textes de carnet, soit environ 250 mots de plus, non compensés (D-057).

### Phase 3 — UX et UI, ordinateur et mobile (4 sessions)

| # | Étape | Livrable |
|---|---|---|
| 3.1 | Flux entre les 8 écrans, sauvegarde, carte avec lieux découverts, écrans de pistage et de capture (fourchette, retour après un échec de dosage) | `ux_flux_ecrans.md`, `ux_pistage_capture.md` |
| 3.2 | Camp, Dex et carnet (13 silhouettes, 5 débloquables, niveaux de savoir), épilogue, écran d'avertissement (public adulte, sans réglage d'intensité, D-023) | `ux_camp_dex.md` |
| 3.3 | Adaptation mobile et tactile des écrans de pistage et de capture, et **extension de l'écran de combat à l'équipe de 3** (Changer, remplacement après K.O., Objet), à partir de `ux_ecran_combat.md` (v1.1) : mise en page en colonne, cibles de 48 px, sélection en deux temps, aucune information réservée au survol (R-019, D-040) | `ux_mobile_combat_capture.md` |
| 3.4 | Adaptation mobile du camp, du Dex, du carnet et de la carte, contrôle de cohérence des deux tailles d'écran | `ux_mobile_camp_dex.md` |

### Phase 4 — Direction artistique et ressenti (3 sessions)

| # | Étape | Livrable |
|---|---|---|
| 4.1 | Choix du style sur planches comparatives (D-028), palette, gabarit par espèce, blessures stylisées (blessure de zone, plaie perforante) | `guide_style.md` |
| 4.2 | Liste d'assets chiffrée, méthode de production (dessin, banque libre, génération par IA) et point sur les droits (information, pas un conseil juridique) | `liste_assets.md` |
| 4.3 | Ressenti complet (étend `spec_ressenti_minimal.md` : cris par espèce, sons de signature, musique, vibration à vérifier) et banque de sons | `spec_ressenti_son.md` |

**Ordre de grandeur des assets (recalculé) :** **9 sprites de base** (4 espèces capturables × juvénile et adulte, plus l'Allosaurus adulte) × 6 animations (attente, basique, signature, touché, boiterie, K.O.), soit **environ 54 animations** ; s'ajoutent les animations de la Foulée de fuite (départ) ; surcouches de blessures génériques ; 1 œuf ; 2 portraits ; 3 décors ; 5 à 6 icônes de lieux ; environ 10 sons (dont les 4 provisoires du prototype). Levier si la production coince en 4.2 : un seul sprite pour le Dryosaurus (juvénile = adulte réduit), soit −1 sprite et −6 animations.

### Phase 5 — Consolidation technique (1 session)

L'architecture de base existe depuis P.2 (moteur pur, données JSON, journal de partie, rendu HTML et CSS, D-067). Il reste : schémas JSON consolidés (lieux, niveaux de carnet, tous les effets de signature et la capacité `fuite_assuree`), sauvegarde en localStorage, choix du rendu de la carte d'exploration (HTML, canvas ou Phaser), plan de tests et de simulations complet (ordinateur et mobile) → `dossier_technique.md`, `plan_tests_simulations.md`.

### Phase 6 — Plan de production (2 sessions)

| # | Étape | Livrable |
|---|---|---|
| 6.1 | Backlog des étapes 2 à 6 en récits, tailles relatives, dépendances | `backlog.md` |
| 6.2 | Registre des risques mis à jour, plan de playtests par étape (dont le critère « retour vers le carnet »), titre définitif (D-029) | `registre_risques.md`, `plan_playtests.md` |

### Phase 7 — Passage de relais (1 session)

Pack complet : specs numérotées, schémas de données, registres, glossaire, backlog ordonné, plan de tests et de simulations, fichier de conventions mis à jour depuis P.2 (`relais_prototype/01_CLAUDE.md`).

### Après le plan (optionnel, 1 session)

Arène clandestine (étape 5 de la fiche v2), seulement si les playtests montrent que la boucle est déjà amusante. Étiquette : **après POC**, sauf décision contraire.

---

## 6. Calendrier des décisions ouvertes

| # | Décision | Au plus tard | Recommandation | Statut |
|---|---|---|---|---|
| 1 | Structure du plan | 0.1 | Deux boucles | Validé (D-018) |
| 2 | Mode du POC | 0.1 | Normal seul | **Verrouillé** (D-020) |
| 3 | Plateforme | 0.1 | Ordinateur et mobile dès le POC | **Verrouillé** (D-021, compensation D-040) |
| 4 | Langue | 0.1 | Français pour le POC | **Verrouillé** (D-022) |
| 5 | Réglage d'intensité | 0.1 | Aucun, avertissement seul | **Verrouillé** (D-023) |
| 6 | Quatrième espèce | Sortie de 1.4 | Non, sauf déséquilibre | **Verrouillé autrement** : conservée, Dryosaurus (D-054, D-055) |
| 7 | Nom du Doc et des personnages | 2.1 | À trouver | Ouvert (D-027) |
| 8 | Mur du souvenir | 2.2 | Mention dans le Dex seulement | Ouvert (D-026) |
| 9 | Style graphique | 4.1 | Arbitrage sur planches | Ouvert (D-028) |
| 10 | Titre définitif | 6.2 | Garder le titre de travail jusque-là | Ouvert (D-029) |
| 11 | Classement de l'Edmontosaurus | Non bloquant | Reporter, hors POC | Reporté (D-024) |
| 12 | Cinquième moteur « Le carnet se remplit » | 0.2 | Oui | **Verrouillé** (D-033) |
| 13 | Collection de savoir ou de possession | 0.2 | Savoir | **Verrouillé** (D-034) |
| 14 | Public | 0.2 | Adultes uniquement | **Verrouillé** (D-035) |
| 15 | Règle exacte du niveau 3 du carnet | 1.5 | Adulte capturé ou observé de près | Ouvert |
| 16 | Compensation du mobile | 3.3 | Marge réduite de 4 à 2 | **Verrouillé** (D-040) |
| 17 | Zones du Stégosaure | 1.3 | Selon la fiche | **Verrouillé** (D-049) |
| 18 | Signatures par espèce | 1.3 | Une identité par espèce | **Verrouillé** (D-050) |
| 19 | Télégraphe | 1.4 | Option B | **Verrouillé** (D-052) |
| 20 | Réglage du combat | 1.4 | Réglage 1.4-A | **Verrouillé** (D-053) |
| 21 | Capacité de fuite (Foulée de fuite) et sa limite | 1.4 bis | Fuite assurée, une fois par combat | **Verrouillé** (D-056, D-059) |
| 22 | Plafond du carnet | 1.4 bis | 20 déblocages, réexamen en 1.5 | **Verrouillé** (D-057) |
| 23 | Premier compagnon | 1.4 bis | Trois juvéniles, Dryosaurus obtenu en jeu | **Verrouillé** (D-058) |
| 24 | Signature de l'Allosaurus contre le Dryosaurus (R-031) | Porte 1A | Puissance 7 | **Résolu** (D-060) |
| 25 | Les 2 dinosaures du prototype | P.2 | Stégosaure et Ornitholestes | **Verrouillé** (D-066) |
| 26 | Q4 : capacité de fuite distincte, signature de dégâts du Dryosaurus | 1.4 bis | Option B | **Verrouillé** (D-059) |
| 27 | Porte de la phase 1A | 1A | Valider après réserve de fuite | **Verrouillé** (D-061) |
| 28 | Aperçu chiffré, zone annoncée, deux touchers | P.1 | Oui, oui, oui | **Verrouillé** (D-062, D-063, D-064) |
| 29 | Livrables de P.1 | P.1 | Valider | **Verrouillé** (D-065) |
| 30 | Rendu du prototype | P.2 | HTML et CSS, sans moteur de jeu | **Verrouillé** (D-067) |
| 31 | Format des combats du prototype | P.2 | Choix du joueur, adversaire tiré au sort, combats indépendants | **Verrouillé** (D-068) |
| 32 | Pack de relais du prototype | P.2 | Valider | **Verrouillé** (D-069) |
| 33 | Fuite punitive (R-032) : le coup gratuit s'ajoute-t-il à l'attaque normale de l'adversaire ? | P.3 | Garder la lecture littérale, observer | Ouvert (à trancher après le playtest) |

---

## 7. Ambiguïtés de la fiche à lever

| # | Point | Où | Statut |
|---|---|---|---|
| 1 | Taille de l'équipe dans le POC final | 1.1 | Levée (D-042 : 3) |
| 2 | La régénération d'endurance s'ajoute-t-elle à « Souffler » ? | 1.2 | Levée (R23 : oui, 8 au total) |
| 3 | Refus d'ordre (Prédateur à 25 %, loyauté sous 30) : aléa qui contredit « pas de malchance cachée » (R-009) | 1.9 | Ouverte |
| 4 | Valeur de la zone vulnérable | 1.1 | Levée (× 0,85, D-053) |
| 5 | Combinaison entre la précision par zone et l'esquive liée à l'Agilité | 1.1 | Levée (R10, R11) |
| 6 | Équipe entière à 0 PV en mode Normal | 1.2 | Levée (R44) |
| 7 | Formule de fuite | 1.1 | Levée (R9, R9 bis) |
| 8 | Juvénile (× 0,6) face au rival et à l'alpha (260) : début de partie peut-être trop dur | 2.4 | Ouverte |
| 9 | Apparition et aggravation de l'infection | 1.2 | Levée (R29) |
| 10 | Prix et effets des profils sur les prix | 1.8 et 1.9 | Ouverte |
| 11 | Niveau 3 du carnet : adulte capturé seulement, ou aussi observé de près | 1.5 | Ouverte |
| 12 | Largeur de la fourchette de poids par niveau de savoir | 1.5 | Ouverte |
| 13 | Ciblage tactile : taille minimale des zones de toucher et sélection en deux temps (R-019) | P.1 | **Levée** (D-064, D-065) |
| 14 | Zones du Stégosaure : science contre fiche | 1.3 | Levée (D-049, R-022) |
| 15 | Ordre exact de l'annonce du télégraphe dans le tour | 1.4 | Levée (D-052, R31 à R34) |
| 16 | La capacité de fuite peut-elle sauver un autre dinosaure de l'équipe, ou être donnée à une autre espèce ? | P.1 et 2.2 | **Levée en partie** (D-065). Reste : une autre espèce peut-elle l'avoir ? 2.2 (recommandation : non) |
| 17 | Zone d'une signature annoncée : fixée à l'annonce ou rechoisie à l'exécution ? | P.1 | **Levée** (D-063) |
| 18 | Les blessures persistent-elles entre deux combats du prototype ? | P.2 | **Levée** (D-068 : non, combats indépendants) |

---

## 8. Contrôles déjà faits

- **Budgets de points :** les 13 espèces de la fiche v2.6 respectent leur budget (commun 200, alpha 260, boss 310). Les 5 espèces du POC sont vérifiées par script (contenu v1.2).
- **Exemples chiffrés :** recalculés le 7 décembre (Allosaurus à 7) et le 9 décembre pour l'écran de combat ; repris comme tests de référence exacts dans `relais_prototype/05_plan_tests.md` (§2), avec les effets des blessures (saignement 4 et 5 PV, boiterie 64 et 23 d'Agilité, fracture 34 et 26 de Force).
- **Valeurs de référence du prototype** (simulateur, 10 décembre, zone annoncée fixe, 4 000 combats par duel) : IA contre IA, Stégosaure contre Ornitholestes 71,7 %, Ornitholestes contre Stégosaure 23,6 %, miroirs 51,9 % et 66,8 % (le joueur agit en premier à égalité) ; joueur glouton contre animal sauvage : 75,3 / 44,9 / 30,8 / 64,4 %.
- **Dépendances du plan :** aucune étape n'utilise une donnée produite plus tard. Le carnet (1.5) dépend du pistage et alimente 2.2, 2.3, 3.1 et 3.2. Le mobile (3.3, 3.4) dépend des écrans de 3.1 et 3.2 et de l'écran de combat de P.1.
- **Décompte des sessions :** boucle 1 = 2 + 4 + 3 = 9 (la 1.4 bis est absorbée) ; boucle 2 = 5 + 4 + 4 + 3 + 1 + 2 + 1 = 20 ; total 29 + marge 2 = 31.
- **Périmètre de P.1 et P.2 :** aucune dérive. Le prototype n'a que 2 espèces, aucun camp, aucune persistance, aucun objet (D-066, D-068) ; la vibration, les particules, la musique et les sons de signature sont étiquetés « 4.3 ».

---

## 9. Revue croisée

- **QA et équilibrage :** le go / no-go de P.3 repose sur 5 testeurs. Si les résultats sont partagés (2 sur 5), on traite comme un no-go. Le prototype n'a ni l'alpha ni la Foulée de fuite : leurs risques (R-027 à R-031) restent mesurés en simulation. Toute nouvelle mesure au simulateur se fait avec `zone_annoncee_fixe=True`.
- **Lead développeur :** l'architecture est fixée en P.2 : moteur pur (`resoudreTour`, `apercuAttaque`, `choisirActionIA`), aléatoire à graine dans l'état du combat, données séparées, rendu HTML et CSS. **Correction de la v1.9 :** le moteur JavaScript ne peut pas reproduire le simulateur Python tirage pour tirage (générateurs différents). La parité se vérifie par des valeurs exactes pour les calculs déterministes et par des valeurs statistiques à ± 2,5 points sur 4 000 combats (D-069, R-033). Le prototype ne doit jamais enchaîner les combats automatiquement.
- **Directeur créatif :** le prototype aura des graphismes provisoires ; les testeurs jugent la décision et le ressenti, pas l'image. L'aperçu chiffré (D-062) est un parti pris : si les testeurs « calculent » au lieu de « chasser », on le saura en P.3.
- **Producteur :** le développement passe de 1 à 2 semaines à 2 à 3 semaines (D-069, R-011). Pendant ce temps, aucune session de la boucle 2 ne commence (règle de la porte P.3). Travaux possibles sans risque de rework : fiche v2.7 (report des décisions D-062 à D-068), liste des testeurs, création du dépôt GitHub.

---

## 10. Registres liés

- `registre_decisions.md` : D-001 à D-069.
- `registre_risques.md` : R-001 à R-033.
- `glossaire.md` : termes du jeu et du prototype.
- `suivi_trello.md` : tableau de suivi (statut et dates). Trello n'est mis à jour que sur demande.
- `contenu_combat_especes.md` (v1.2), `equilibrage_combat.md` (v1.2), `outils/simulateur_combat_1-4.py`.
- `ux_ecran_combat.md` (v1.1), `spec_ressenti_minimal.md` (v1.0) : livrables de P.1.
- `relais_prototype/` (00 à 05) : livrables de P.2.

---

## 11. Prochaine étape

**Développement du prototype par Claude Code**, piloté par Pierre.

- **Démarrage :** créer le dépôt GitHub, y copier `relais_prototype/01_CLAUDE.md` (sous le nom `CLAUDE.md`), le dossier `relais_prototype/` dans `docs/relais/` et les specs dans `docs/specs/` ; puis demander à Claude Code de suivre le backlog à partir de B1.
- **Pendant le développement :** les questions de Claude Code arrivent dans `docs/questions.md` ; le studio y répond en session courte si besoin (une contradiction trouvée = une mise à jour de spec).
- **Fin du développement :** backlog B1 à B15 terminé, tests verts, recette passée sur ordinateur, iPhone et Android (`05_plan_tests.md`, §5).
- **Puis P.3 :** playtest selon le protocole v1.4 ; Pierre aura listé ses testeurs (au moins 2 sur ordinateur, 2 sur mobile).
- **En parallèle, sans risque :** fiche v2.7.

---

## 12. Changements par rapport à la v1.9

1. En-tête et section 0 : P.2 validée (D-066 à D-069) ; registres portés à D-069 et R-033 ; prochaine étape : développement du prototype.
2. Section 1 : 8 sessions sur 29 faites ; calendrier révisé (développement de 2 à 3 semaines).
3. Section 4 : bilan de 1.4 complété (gorge à 76 % contre le Stégosaure, Souffler jamais choisi dans les duels du prototype) ; tableau de la phase P avec P.2 validée et le développement ; format du prototype (D-066, D-068) ; points à observer en P.3 (R-032).
4. Section 5 : phase 5 (architecture de base posée en P.2, choix du rendu de la carte d'exploration à faire) ; phase 7 (fichier de conventions repris de P.2).
5. Section 6 : décisions 25 verrouillée, 30 à 32 ajoutées, 33 ouverte (R-032).
6. Section 7 : ambiguïté 18 ajoutée et levée (D-068).
7. Sections 8 à 11 : valeurs de référence du prototype ; correction sur la parité avec le simulateur (D-069) ; prochaine étape détaillée.
