# Protocole de playtest — « Crétacé Noir » (POC)
 
*Version 1.4 (9 décembre 2026). Décisions : D-021, D-032, D-033, D-035, D-036, D-037, D-039, D-040, D-041, D-065. Porte : plan v1.4, phase 0. Changements : section 13.*
 
## 1. Objectif
Mesurer, avec le moins de biais possible, si le combat donne envie d'en refaire un (moteur « Encore un combat ») sur ordinateur comme sur mobile, puis décider : go ou no-go.
 
## 2. Ce que chaque playtest teste
| Playtest | Moteurs testés | Critères mesurés |
|---|---|---|
| **P.3, prototype de combat** (2 dinosaures, graphismes provisoires, navigateur sur ordinateur et sur mobile, D-021) | « Encore un combat » | 3 combats enchaînés sans y être poussé ; 5 à 10 tours par combat (2 à 4 min) ; un testeur nomme un dinosaure ou raconte un combat ; temps de visée et temps de décision sur mobile et ordinateur (R-019) |
| Étape 2 (capture) | « La bonne dose », « Le carnet se remplit » (niveaux 0 à 2) | Surdoses sous 10 % chez un joueur qui lit tous les indices ; 15 à 30 % de réveils chez un joueur pressé ; premiers retours volontaires vers le carnet |
| Étape 4 (partie complète) | Histoire, profil, carnet | Le testeur nomme son profil et le choix qui l'a forgé ; partie complète en 45 à 90 minutes ; **au moins 3 testeurs sur 5 retournent explorer pour compléter une fiche sans y être poussés** |
 
Le prototype ne contient ni dosage, ni profil, ni carnet : P.3 ne mesure que le combat. Les autres critères ont leur propre playtest, plus tard.
 
## 3. Testeurs
- Pierre plus 3 à 5 adultes (**adultes uniquement**, D-035), dont au moins un qui ne joue pas aux jeux de collecte (D-032). **Cible recommandée : 5 testeurs externes** ; 3 est le minimum et donne un résultat fragile.
- Les testeurs sont désignés « Testeur n°1, Testeur n°2… » dans tous les documents et dans le journal. Pierre tient la liste nominative à part, hors du projet.
- **Répartition par appareil (D-041) :** au moins 2 testeurs sur ordinateur et au moins 2 sur mobile, chacun jouant sur l'appareil de son choix. Le champ `appareil` du journal permet de vérifier la répartition.
- **Les résultats de Pierre ne comptent pas dans le go / no-go** (D-036, validé le 5 décembre) : il connaît les règles et il est juge et partie. Il joue pour détecter les bugs et affiner le protocole.
- Chaque testeur ne joue qu'une fois au prototype (un seul premier contact).
- Avertissement de ton lu avant de jouer.
 
## 4. Déroulé d'une session (environ 35 minutes par testeur)
**Passation en présence, ou en visio si ce n'est pas possible** (D-037, validé le 5 décembre). Sur ordinateur, le testeur partage son écran. Sur mobile, il tourne la caméra vers son écran (ou joue en présence), car le partage d'écran du téléphone ne montre pas le doigt.
 
1. **Accueil (3 min)** : trois phrases de présentation, rien sur la stratégie. Pas de tutoriel parlé.
2. **Jeu libre (15 min)** : le testeur joue seul. L'observateur se tait et ne propose jamais de relancer un combat.
3. **Fin de partie libre** : au bout de 15 minutes, on s'arrête, même au milieu d'un combat.
4. **Entretien (10 à 15 min)** : questions ouvertes, voir section 7.
5. **Remerciements** : pas de question sur la suite du projet.
 
## 5. Règles de l'observateur
- Ne pas expliquer les règles, sauf blocage technique.
- Ne jamais dire « tu peux refaire un combat ». Si le testeur s'arrête, on note l'arrêt et son moment.
- Noter, sans commenter : hésitations, incompréhensions, sourires, soupirs, « encore un ». Sur mobile, noter aussi les erreurs de visée et les touches répétées.
- Si le testeur demande « je fais quoi ? », répondre « comme tu veux ».
 
## 6. Journal de partie automatique (spec technique minimale, P.2)
Un enregistrement par combat, exportable en fichier JSON. Les mesures de visée sont définies par l'écran de combat (`ux_ecran_combat.md`, U28).
 
| Champ | Contenu |
|---|---|
| `testeur_id` | Identifiant anonyme (T1, T2…, correspond aux testeurs n°1, n°2…) |
| `appareil` | `ordinateur` ou `mobile` (D-021) |
| `combat_id` | Numéro du combat dans la session |
| `debut`, `fin` | Horodatage |
| `lance_par` | `joueur` (bouton de relance) ou `premier` (premier combat de la session) |
| `tours` | Nombre de tours |
| `actions` | Liste : tour, action, zone visée, résultat, dégâts |
| `temps_visee_s` | Par tour : secondes entre le **premier toucher d'une zone** et la confirmation de l'attaque (mesure de la friction tactile, R-019) |
| `erreurs_visee` | Par tour : nombre de **changements de zone et de « Retour »** avant la confirmation de l'attaque |
| `temps_decision_s` | **Nouveau (D-065).** Par tour : secondes entre le début du choix (panneau déverrouillé) et la confirmation de n'importe quelle action. Sépare le temps de réflexion du temps de visée |
| `blessures` | Liste des blessures infligées et subies |
| `issue` | Victoire, défaite, fuite, abandon |
| `delai_relance_s` | Secondes entre la fin d'un combat et le lancement du suivant |
 
Exigence pour le prototype (à reporter en P.2) : **aucun enchaînement automatique**. Un nouveau combat ne démarre que sur une action du joueur (bouton de relance), sinon `lance_par` ne mesure rien.
 
Le critère « enchaîne 3 combats sans y être poussé » se lit sur `lance_par = joueur` : le testeur doit lancer lui-même les combats 2 et 3 sans suggestion de l'observateur.
 
**Lecture de `temps_decision_s` et `temps_visee_s` :** un temps de décision long avec un temps de visée court signale un joueur qui réfléchit (bon signe, si le combat reste dans 2 à 4 minutes) ; un temps de visée long ou des erreurs de visée fréquentes signalent un problème d'ergonomie, à corriger avant de conclure sur le combat (section 10).
 
**Extension à l'étape 4 (carnet)** : le journal enregistre aussi les retours volontaires du joueur vers un lieu déjà découvert ou vers une fiche incomplète du carnet (`retour_carnet`, avec l'identifiant du lieu ou de la fiche et le niveau avant et après).
 
## 7. Entretien (questions ouvertes, dans cet ordre)
1. Raconte-moi un combat dont tu te souviens.
2. Y a-t-il un moment où tu as eu envie d'arrêter ? Lequel ?
3. Comment as-tu choisi quelle zone viser ?
4. Y a-t-il un dinosaure auquel tu as donné un nom, même dans ta tête ?
5. As-tu eu l'impression de perdre à cause de la malchance ?
6. Qu'est-ce qui t'a le plus plu ? Le plus agacé ?
7. Si on te proposait de continuer, tu voudrais voir quoi ?
 
Les questions 4 et 5 alimentent « Mon dinosaure a une histoire » et la règle « pas de malchance cachée ».
 
**Questions ajoutées à l'étape 4 (carnet)** : 8. Y a-t-il un animal ou un lieu que tu voulais revoir ? Pourquoi ? 9. Qu'est-ce qui t'a donné envie de compléter une fiche ? 10. Y a-t-il une fiche que tu as trouvé facile à remplir, trop facile ?
 
**Question ajoutée pour le prototype (mobile et ordinateur) :** 11. Est-ce que tu as eu du mal à viser une zone ? Qu'est-ce qui était difficile ?
 
## 8. Règle de décision (go / no-go)
Un testeur **réussit** s'il lance lui-même au moins 3 combats (le premier plus deux relances) pendant les 15 minutes.
 
| Testeurs externes | Réussites nécessaires pour un go |
|---|---|
| 5 | 3 sur 5 |
| 4 | 3 sur 4 |
| 3 | 3 sur 3 |
 
- **Go** : seuil atteint (au moins 3 réussites et au moins 60 % des testeurs externes). On passe à la boucle 2.
- **Garde-fou par appareil (D-041) :** le go exige aussi au moins une réussite sur chaque appareil représenté. Un go obtenu uniquement sur ordinateur, ou uniquement sur mobile, est traité comme un no-go partiel : on corrige le combat sur l'appareil qui échoue avant de continuer.
- **No-go** : seuil non atteint, y compris un résultat partagé (2 sur 5). On corrige le combat (une ou deux sessions), puis nouveau playtest, avec de nouveaux testeurs si possible.
- Un testeur arrêté par un bug bloquant est remplacé, pas compté comme un échec.
- Les critères secondaires (5 à 10 tours, noms donnés, malchance ressentie, temps de visée et de décision) ne décident pas seuls ; ils orientent les corrections.
 
## 9. Analyse et livrable
- `bilan_playtest_combat.md` : tableau par testeur et par appareil (combats lancés, durée moyenne, tours, temps de visée, temps de décision, abandon), citations courtes de l'entretien, décision, corrections à faire.
- Les chiffres viennent du journal ; l'entretien explique, il ne décide pas.
 
## 10. Biais à surveiller
| Biais | Parade |
|---|---|
| Testeurs trop indulgents (amis) | Questions neutres, au moins un testeur étranger au genre, pas de relance de l'observateur |
| Graphismes provisoires jugés | Annoncer qu'ils sont provisoires ; juger la décision et le ressenti |
| Un seul prototype à 2 dinosaures : peu de variété | Le critère porte sur l'envie de rejouer, pas sur la variété |
| Joueur arrêté par un bug | Noter le bug, remplacer le testeur |
| Carnet « coché » trop vite (étape 4) | Vérifier le délai entre les niveaux ; le dernier niveau doit demander un effort |
| Ergonomie tactile jugée à la place du jeu (mobile) | Séparer dans le bilan « difficulté de visée » (`temps_visee_s`, `erreurs_visee`) et « temps de réflexion » (`temps_decision_s`) de l'« envie de rejouer » ; corriger la visée avant de conclure sur le combat |
| Mobile sous-représenté ou sur-représenté | Vérifier la répartition par appareil dans le journal (section 3, D-041) |
 
## 11. Données et éthique
- Journaux anonymisés (identifiant T1, T2…), aucune donnée personnelle.
- Les testeurs, adultes, sont informés du ton (humour noir, violence animale réaliste) avant de jouer et peuvent s'arrêter à tout moment.
 
## 12. Points ouverts
- Les testeurs : Pierre les liste de son côté, sous le nom « Testeur n°X » dans le projet (à faire avant P.3).
 
## 13. Changements par rapport à la v1.3
1. En-tête : version 1.4, décision D-065.
2. Section 2 : temps de décision ajouté aux critères mesurés de P.3.
3. Section 6 : `temps_visee_s` et `erreurs_visee` définis précisément (renvoi à `ux_ecran_combat.md`, U28) ; nouveau champ `temps_decision_s` ; règle de lecture des deux temps.
4. Sections 8, 9 et 10 : temps de décision pris en compte dans les critères secondaires, le bilan et le biais d'ergonomie.
 
### Changements par rapport à la v1.2 (rappel)
Champs `appareil`, `temps_visee_s`, `erreurs_visee` ; passation sur mobile ; question 11 ; garde-fou par appareil (D-041) ; deux biais liés au mobile.
 