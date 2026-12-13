# Spec combat, partie 2 : endurance, blessures, adversaire, fin de combat — « Crétacé Noir » (POC)
 
*Version 1.5 (9 décembre 2026, session P.1). Changements par rapport à la v1.4 : **la zone d'une signature annoncée est fixée à l'annonce, affichée et conservée à l'exécution** (D-063, ambiguïté 17) dans R31, R32, R38, R39, le JSON (§4), les cas limites (§6), les retours (§7) et le critère 22 ; la réserve sur les chiffres du Dryosaurus est levée (réconciliation du 7 décembre). Changements de la v1.4 conservés : capacité de fuite (Foulée de fuite, D-059), signature de dégâts du Dryosaurus, signature de l'Allosaurus à puissance 7 (D-060). Base : spec combat partie 1 (v1.3), fiche v2.6, données `contenu_combat_especes.md` (v1.2), `equilibrage_combat.md` (v1.2), `ux_ecran_combat.md` (v1.1). Décisions liées : D-043 (amendée par D-046), D-045, D-046 à D-048, D-050, D-052, D-053, D-056, D-059, D-060, D-063.*
 
## 1. Objectif du joueur et moteur de plaisir servi
 
Le combat devient une suite de choix qui laisse des traces : on gère son endurance, on accepte une blessure pour une attaque plus forte, on lit le télégraphe de l'adversaire et on décide de la suite. Chaque espèce a sa signature : le joueur apprend ce qu'elle fait et choisit en conséquence. Le Dryosaurus a en plus une **capacité de sortie**, distincte de sa signature : elle permet de quitter un combat, mais une seule fois. Le moteur servi est « Encore un combat » (un combat se termine par une décision lisible) et, par les blessures et les signatures, « Mon dinosaure a une histoire » (ce qui reste après le combat).
 
## 2. Règles (numérotées)
 
**Endurance**
- **R20.** Endurance maximale : **10** par dinosaure. Un combat commence avec la pleine endurance pour les dinosaures engagés. Les dinosaures du banc démarrent à leur endurance sauvegardée.
- **R21. Coûts** : attaque basique **2**, attaque signature **5**, capacité de fuite (Foulée de fuite) **5** (partie 1, R9 bis). Une action dont le coût dépasse l'endurance restante est impossible.
- **R22. Régénération** : **+3** par tour, pour **tous** les dinosaures de l'équipe, actifs ou sur le banc. Plafond 10. **−1** pour un dinosaure qui boite (R26 bis).
- **R23. Souffler** : **+5** (en plus de la régénération de R22). Un tour de Souffler rend donc **8** points au total, plafonné à 10. **Trois signatures de suite** sont possibles depuis une endurance pleine. Séquence depuis 10, en comptant la régénération de R22 après chaque tour : signature à 10 (→ 5, puis +3 = 8), signature à 8 (→ 3, puis +3 = 6), signature à 6 (→ 1, puis +3 = 4). La quatrième signature n'est pas permise à 4 (4 < 5) : il faut alors souffler ou attaquer.
 
**Blessures : déclenchement** (D-046)
- **R24.** Une attaque **basique** qui touche et inflige **au moins 20 % des PV max** de la cible peut blesser. Le tirage de blessure est un **second tirage**, à graine, avec une chance de **40 %** (plage à calibrer : 25 à 50 %). La chance de blessure est **affichée avant confirmation**, comme la chance de toucher.
- **R25. Signature (D-050).** Une attaque **signature** qui touche applique **toujours** l'effet propre à l'espèce, sans tirage de blessure. Les effets possibles, définis dans les données (`signature.effet`) :
  - **blessure de zone** (Ornitholestes, Stégosaure, Dryosaurus) : applique la blessure de R26 pour la zone visée ;
  - **étourdissement** (Diplodocus) : remplace la blessure de zone ;
  - **saignement profond** (Allosaurus) : remplace la blessure de zone.
  Une signature peut aussi porter une **plaie perforante** (Stégosaure) : voir R29.
- **R25 bis. Précision de la signature.** La chance de toucher d'une signature est `min(95 %, précision de la zone + bonus_precision) × (1 − esquive)`. Le bonus vaut **+15** pour l'Ornitholestes, **+10** pour le Dryosaurus (D-059) et **0** pour les autres espèces. Cette règle remplace R10 de la partie 1 pour les signatures ; R10 reste la règle des basiques.
- **R25 ter. Capacité de fuite : Foulée de fuite (Dryosaurus, D-056, D-059).** La capacité n'est **pas une signature** : elle ne s'affiche pas dans la liste des attaques, mais dans la liste des actions, à côté de « Fuir ». Effet `fuite_assuree` : elle ne fait **aucun dégât** et ne blesse pas. Elle termine le combat sans vainqueur, **sans attaque gratuite** de l'adversaire, à coup sûr (100 %), même si le Dryosaurus est plus lent. Elle est impossible contre le rival et l'alpha, et elle est **limitée à une utilisation par combat** (validé le 5 décembre). Elle n'a pas de bonus de précision, car elle ne touche rien.
- **R26. Type de blessure selon la zone** : gorge → **saignement** ; flanc → **fracture** ; pattes → **boiterie**. Pour la signature de l'Allosaurus, le saignement est **profond** (10 % des PV max par tour au lieu de 4 %) et s'applique quelle que soit la zone.
- **R26 bis. Boiterie garantie (D-053).** Une attaque **basique** qui touche les **pattes** inflige la boiterie **sans tirage et sans seuil de 20 %**. Une boiterie empêche la fuite du dinosaure concerné (R9 de la partie 1), mais pas la Foulée de fuite (R25 ter).
- **R27.** Une attaque qui ne touche pas ne blesse pas. Une attaque **basique** qui touche sans atteindre 20 % des PV max n'inflige aucune blessure (sauf pattes, R26 bis). Une signature qui touche applique son effet (R25) même si les dégâts sont faibles.
 
**Effets des blessures**
 
| Blessure | Effet | Durée |
|---|---|---|
| **Saignement** | Perd **4 %** des PV max à chaque tour (10 % pour le saignement profond) | **3 tours**, puis s'arrête. **Deux saignements au plus** en même temps : le plus récent remplace le plus ancien |
| **Étourdissement** (signature du Diplodocus) | La cible perd sa **prochaine action**, puis reste **immunisée un tour** | Fin du combat |
| **Fracture** (flanc) | Force effective **× 0,75** | Jusqu'aux soins au camp |
| **Boiterie** (pattes) | Agilité effective **× 0,75** ; régénération **−1** ; **fuite bloquée** (la Foulée de fuite reste disponible) | Jusqu'aux soins au camp |
| **Plaie perforante** (signature du Stégosaure) | Aucun effet pendant le combat ; à la fin du combat, si elle n'est pas soignée, elle déclenche une **infection** (R29) | Jusqu'aux soins au camp |
| **Infection** | PV max **× 0,85** ; après une deuxième sortie sans soins, **× 0,70** | Jusqu'aux soins au camp |
 
- **R28. Persistance.** Saignement et étourdissement s'arrêtent à la fin du combat. Fracture, boiterie, plaie perforante et infection persistent jusqu'aux soins (économie, spec 1.8).
- **R29. Infection.** Une **fracture** ou une **plaie perforante** non soignée à la fin du combat entraîne une **infection**. Elle ne se déclenche pas aléatoirement. Elle se voit sur la fiche et est annoncée au retour au camp.
- **R30. Cumul.** Fracture et boiterie ne se cumulent pas avec elles-mêmes. Infection et fracture se cumulent (× 0,85 × 0,75). Les stats effectives sont recalculées à chaque changement d'état (partie 1, R4).
 
**Télégraphe de la signature** (D-047, option B retenue par D-052, zone fixée par D-063)
- **R31.** Lorsque l'adversaire **décide** d'utiliser une signature (règles R35 à R38), il **annonce** la signature **et sa zone** pendant le tour N **tout en effectuant son action normale** de ce tour (une attaque basique ou un souffle, selon R38). La signature est exécutée au **tour N+1**, **à la zone annoncée**, sur le dinosaure qui est actif à ce moment-là. **La zone ne change pas entre l'annonce et l'exécution**, même si la cible a changé (D-063). La capacité de fuite n'est jamais annoncée : elle est choisie par le joueur, qui l'utilise immédiatement.
- **R31 bis.** Le **joueur n'annonce pas** ses signatures : elles frappent au tour où il les choisit (*Décision A3 de l'équilibrage*). Le télégraphe est donc un avantage du joueur qui lit l'animal.
- **R32.** Le joueur voit l'annonce, zone comprise, avant de choisir son action au tour N+1. Il peut : changer de dinosaure (la signature frappe le remplaçant, à la zone annoncée), souffler, attaquer ou fuir.
- **R33.** Si l'adversaire est mis K.O. avant le tour N+1, la signature est annulée **et aucune endurance n'est dépensée**.
- **R34.** La signature annoncée ne s'applique **qu'une fois**. L'endurance de 5 est **dépensée au moment de l'exécution** (tour N+1). Si l'adversaire n'a plus l'endurance de 5 au tour N+1, il annule l'annonce.
 
**Comportement de l'adversaire** (règles de priorité fixes, dans les données)
- **R35.** Priorité 1 : si une signature est déjà annoncée, il la garde pour le tour suivant, avec sa zone (R31).
- **R36.** Priorité 2 : si son endurance est **inférieure à 2**, il souffle.
- **R37.** Priorité 3 : si l'adversaire est un animal sauvage, qu'il a moins de **15 %** de ses PV max, qu'il est plus rapide que le joueur et qu'il ne boite pas (R26 bis), il fuit (R9 de la partie 1, sans attaque gratuite). Le rival et l'alpha ne fuient jamais.
- **R38.** Priorité 4 : sinon, il choisit la zone et l'attaque qui maximisent `dégâts espérés × chance de toucher`, en comptant la blessure probable. Il annonce une signature si son endurance est au moins 5 et si la signature est, pour la zone choisie, la meilleure option ; **cette zone devient la zone annoncée** (R31). Il effectue alors une attaque basique dans ce même tour, à la meilleure zone pour une basique (qui peut être différente). Égalité : zone dans l'ordre gorge, flanc, pattes. Pour l'Allosaurus, la zone de la basique est imposée (AL1, données alpha).
- **R39.** L'adversaire ne triche pas : il n'a pas de bonus caché. Son annonce est affichée sous la forme « Le Stégosaure s'apprête à : Fouet épineux, à la gorge » (annonce de la signature et de sa zone uniquement ; le reste n'est pas annoncé).
 
**Fin de combat**
- **R40. Victoire** : tous les dinosaures de l'adversaire sont à 0 PV.
- **R41. Défaite** : tous les dinosaures du joueur sont à 0 PV.
- **R42. K.O.** : un dinosaure à 0 PV est hors de combat et reçoit une **blessure grave** (persistante jusqu'aux soins) : au combat suivant, il démarre à **50 % de ses PV max** jusqu'aux soins.
- **R43. Fuite** : la fuite de la partie 1 (R9) et la Foulée de fuite (R25 ter) terminent le combat sans vainqueur. Aucune conséquence hors blessures déjà subies.
- **R44. Mode Normal (POC).** Une défaite (R41) **n'entraîne aucune mort**. Le joueur revient au camp, chaque dinosaure garde sa blessure grave, et le rapatriement est facturé par le Doc (montant fixé en 1.8). L'animal sauvage **s'en va** : le combat ne se rejoue pas. Contre le **rival** ou l'**alpha**, le joueur peut retenter immédiatement, sans coût supplémentaire.
- **R45. Victoire contre un animal sauvage** : l'animal est **disponible à la capture**, à la fin du combat, selon la fenêtre de dose (1.6). Il ne peut pas être capturé pendant le combat.
 
## 3. Paramètres chiffrés
 
| Paramètre | Valeur (v1.5) | Plage à calibrer (1.4 bis) |
|---|---|---|
| Endurance max | 10 | fixe |
| Régénération par tour | 3 (2 pour un dinosaure qui boite) | 2–4 |
| Souffler | +5 | 4–6 |
| Coût basique / signature / capacité de fuite | 2 / 5 / 5 | fixe |
| Seuil de blessure (basique) | 20 % des PV max | 15–30 % |
| Chance de blessure (basique, si seuil atteint) | 40 % | 25–50 % |
| Bonus de précision de signature | Ornitholestes +15 ; Dryosaurus +10 ; autres 0 | 10–20 pour l'Ornitholestes |
| Précision maximale (signature) | 95 % | fixe |
| Saignement | **4 %** × 3 tours | 3–7 % ; 2–4 tours |
| Saignement profond (Allosaurus) | 10 % × 3 tours | 8–12 % |
| Fracture / boiterie | × 0,75 | 0,7–0,8 |
| Infection | × 0,85, puis × 0,70 | 0,8–0,9 |
| Étourdissement | 1 action perdue | fixe |
| Seuil de fuite des animaux sauvages | 15 % des PV max | 10–25 % |
| Foulée de fuite (Dryosaurus) | coût 5, fuite assurée, 1 par combat | 1 par combat (validé) |
| Puissance de la signature de l'Allosaurus | **7** (D-060) | fixe |
| Zone de la signature annoncée | fixée à l'annonce, conservée à l'exécution (D-063) | fixe |
| Blessure grave (reprise) | 50 % des PV max | 40–60 % |
 
**Données de contrôle (simulateur, réglage 1.4-A) :**
- La signature de l'Allosaurus (puissance 7) met un Ornitholestes à **62 dégâts sur 90 PV** (69 %) et le laisse à **28 PV** ; elle ne le tue pas.
- Contre un Dryosaurus adulte à PV pleins (70 PV), la même signature fait **62 dégâts** et le laisse à 8 PV : elle ne le tue pas (R-031 résolu, D-060).
- Un Stégosaure adulte ne peut plus être tué d'une seule signature. Une bête qui boite fuit moins (fuite bloquée) : la boiterie est désormais une vraie décision.
- **Dryosaurus (réconcilié le 7 décembre) :** en symétrique (politique `ai`), 53 / 20 / 61 % contre Diplodocus / Stégosaure / Ornitholestes ; un joueur réaliste qui utilise la Foulée de fuite gagne 62 % contre le Diplodocus (25,6 % de sorties). Voir `equilibrage_combat.md`, sections 9 quater bis et ter.
- **Zone annoncée fixe (D-063, 9 décembre, 3 000 combats par sens, politique `ai`) :** écart maximal de 2,4 points sur les triangles par rapport à une zone rechoisie à l'exécution (Stégosaure > Ornitholestes : 76,2 → 73,8 %) ; les autres paires bougent de moins d'un point ; aucun effet mesuré contre l'alpha, dont la signature vise toujours la gorge.
 
## 4. Données (schéma JSON, exemple)
 
```json
{
  "endurance": { "max": 10, "regen_par_tour": 3, "souffler_bonus": 5, "cout": { "basique": 2, "signature": 5, "capacite_fuite": 5 }, "regen_boiteux_malus": 1 },
  "blessures": {
    "seuil_basique_pct_pv": 0.20,
    "chance_blessure_basique": 0.40,
    "par_zone": { "gorge": "saignement", "flanc": "fracture", "pattes": "boiterie" },
    "pattes_garanties_basique": true,
    "effets": {
      "saignement": { "pct_pv_par_tour": 0.04, "duree_tours": 3, "max_simultanes": 2 },
      "saignement_profond": { "pct_pv_par_tour": 0.10, "duree_tours": 3 },
      "etourdissement": { "actions_perdues": 1, "immunite_tours": 1 },
      "fracture": { "force_mult": 0.75 },
      "boiterie": { "agilite_mult": 0.75, "bloque_fuite": true },
      "plaie_perforante": { "declenche": "infection_fin_de_combat" },
      "infection": { "pv_max_mult": [0.85, 0.70] }
    },
    "persistance": {
      "fin_de_combat": ["saignement", "etourdissement"],
      "jusqu_aux_soins": ["fracture", "boiterie", "plaie_perforante", "infection", "blessure_grave"]
    }
  },
  "signature_precision": { "bonus_par_espece": { "ornitholestes": 15, "dryosaurus": 10 }, "plafond": 0.95 },
  "capacite_fuite": { "espece": "dryosaurus", "id": "foulee_de_fuite", "cout": 5, "effet": "fuite_assuree", "degats": 0, "limite_par_combat": 1, "interdite_contre": ["rival", "alpha"], "affichage": "liste_actions" },
  "telegraphe": { "mode": "annonce_avec_action_normale", "execution": "tour_suivant", "endurance_depensee_a": "execution", "joueur_annonce": false, "capacite_annoncee": false, "zone_fixee_a_l_annonce": true, "zone_affichee": true },
  "adversaire": {
    "priorites": ["signature_annoncee", "souffler_si_endurance_sous_2", "fuir_si_sauvage_sous_15pct_et_plus_rapide_et_non_boiteux", "meilleur_esperance"],
    "annonce_signature_si_endurance_min": 5,
    "egalite_zones": ["gorge", "flanc", "pattes"]
  },
  "fin_de_combat": { "blessure_grave_pv_reprise_pct": 0.50, "defaite_mode_normal_mort": false, "rival_et_alpha_fuite": false }
}
```
 
L'état d'un dinosaure adverse qui a annoncé porte `annonce: { signature, zone }` jusqu'à l'exécution ou l'annulation. Chaque espèce déclare ses propres valeurs (signature, bonus de précision, saignement profond de l'Allosaurus, capacité de fuite du Dryosaurus) : elles vivent dans les données, pas dans la logique.
 
## 5. États et transitions
 
Un tour passe par : `annonce` (l'adversaire décide une signature et sa zone, R31, et effectue son action normale) → `choix` (le joueur voit l'annonce et choisit une attaque, une capacité, un souffle ou une fuite) → `resolution` (actions de la partie 1 ; signature annoncée exécutée à la zone annoncée et endurance dépensée, R31 et R34 ; capacité de fuite résolue, R25 ter) → `tirage_blessure` (R24 pour les basiques seulement) → `effets` (effet de signature, saignement, étourdissement, régénération) → `verification` (K.O., blessures graves, fin de combat R40/R41) → `choix` ou `fin`.
 
Fin de combat : `fin_victoire`, `fin_defaite` (mode Normal : retour au camp), `fin_fuite` (fuite de partie 1 ou Foulée de fuite). Aucun état `mort` n'existe dans le POC.
 
## 6. Cas limites et situations d'échec
 
- **Signature annoncée, cible changée** : la signature frappe le remplaçant, **à la zone annoncée**, même si cette zone est blindée chez lui (R31, R32). L'annonce n'est pas annulée. C'est une réponse tactique voulue : faire entrer un dinosaure blindé à la zone annoncée.
- **Signature annoncée, adversaire K.O. avant** : annulée, aucune endurance dépensée (R33).
- **Signature annoncée, endurance insuffisante au tour N+1** : annulée (R34). Ce cas ne se produit pas en pratique avec la régénération (R22), mais la règle doit exister.
- **Signature annoncée sur une zone de basique imposée** (Allosaurus, AL1) : la basique du tour N vise les pattes, la signature garde la zone choisie par R38 (en pratique la gorge).
- **Deux saignements en cours et un troisième** : le plus ancien est retiré (R26, max 2).
- **Fracture et infection simultanées** : cumul multiplicatif (R30).
- **Plaie perforante et fracture non soignées** : une seule infection à la fin du combat (R29), pas deux.
- **Stégosaure touché par une signature à 0 dégât** : la plaie perforante s'applique quand même (R25, pas de seuil).
- **Dinosaure en saignement à 0 PV** : K.O. immédiat ; le saignement ne s'applique plus.
- **Dinosaure étourdi qui doit fuir** : l'étourdissement compte, il ne peut donc pas fuir ce tour.
- **Dinosaure qui boite et qui doit fuir** : la fuite de partie 1 est bloquée (R26) ; s'il a la Foulée de fuite, elle reste disponible (R25 ter).
- **Foulée de fuite utilisée une deuxième fois** : grisée, la raison est affichée (R25 ter, limite validée).
- **Foulée de fuite contre le rival ou l'alpha** : grisée, la raison est affichée (R25 ter).
- **Foulée de fuite et annonce en cours** : si le Dryosaurus fuit au tour N+1, la signature annoncée par l'adversaire est annulée sans endurance dépensée, puisque le combat se termine (R33 appliqué par analogie).
- **Équipe entière hors de combat, en mode Normal, un animal sauvage** : il s'en va, pas de rejeu (R44).
- **Blessure grave + défaite contre le rival** : le joueur peut retenter, mais le dinosaure reste à 50 % (R42, R44).
- **Blessure qui ne devrait pas arriver** : contrôle à la validation des données : une basique à 20 % des PV max ne peut pas être le seul effet d'une attaque qui n'a pas touché (R27).
 
## 7. Retours visuels et sonores (UX, ressenti)
 
- Chance de blessure affichée à côté de la chance de toucher (R24), avant confirmation : « touche 67 % · blessure 40 % ». Pour une signature : la chance inclut le bonus de précision (R25 bis), et l'effet est affiché : « blessure à la gorge », « étourdissement », « saignement profond », « plaie perforante ». Pour la Foulée de fuite : « fuite assurée, 5 d'endurance, sans dégâts » ; elle est dans la liste des actions, distincte des attaques. Détail : `ux_ecran_combat.md` (v1.1).
- Télégraphe (R31) : une bannière « Le [dinosaure] s'apprête à [signature], [zone] » avec un repère « dans 1 tour » (pas un chronomètre). Sur mobile, la bannière est au-dessus de la zone de choix, pas uniquement au survol. La capacité de fuite ne déclenche jamais de bannière.
- Blessures : trace de sang (saignement), patte qui boite (boiterie), dessin de la fracture (flanc), plaie visible sur le corps (plaie perforante) : le dessin est mis à jour au moment de la blessure.
- Ressenti : `spec_ressenti_minimal.md` (arrêt sur impact de 80 à 120 ms, pause de 120 ms au K.O., tremblement selon la part des PV, son distinct pour « blessure »).
- Endurance : barre visible sur chaque dinosaure, avec un marqueur pour le coût de la prochaine action.
- Aucune information ne passe uniquement par le survol (D-021).
 
## 8. Critères d'acceptation (testables)
 
1. Étant donné un Stégosaure qui touche la gorge d'un Ornitholestes avec une attaque basique infligeant 27 dégâts (90 PV max, soit 30 %), quand le tirage de blessure réussit (40 %), alors l'Ornitholestes a un saignement de 4 % des PV max par tour pendant 3 tours.
2. Étant donné une attaque basique qui touche le flanc et inflige moins de 20 % des PV max, quand le tour est résolu, alors aucun tirage de blessure n'a lieu.
3. Étant donné un Ornitholestes qui touche avec sa signature à la gorge, quand le tour est résolu, alors la cible reçoit un saignement de la gorge, sans tirage, et la chance de toucher affichée était de **70 %** (55 % + 15, avant esquive nulle).
4. Étant donné un Stégosaure qui touche la pointe de sa signature au flanc, quand le tour est résolu, alors la cible reçoit une fracture **et** une plaie perforante, sans tirage.
5. Étant donné une plaie perforante non soignée à la fin du combat, quand le joueur revient au camp, alors une infection est affichée (× 0,85 des PV max).
6. Étant donné une régénération de 3 et un tour de Souffler, quand le tour est résolu, alors l'endurance augmente de 8 (plafonnée à 10).
7. Étant donné un dinosaure sans endurance suffisante, quand le joueur choisit une signature, alors l'action est grisée avec la raison affichée.
8. Étant donné l'adversaire qui a annoncé une signature au tour N, quand le joueur change de dinosaure au tour N+1, alors la signature frappe le remplaçant.
9. Étant donné un Allosaurus adverse dont l'endurance est à 4, quand il est au tour de choisir, alors il ne peut pas annoncer de signature.
10. Étant donné un animal sauvage plus rapide, à 14 % de ses PV max et qui ne boite pas, quand c'est son tour, alors il fuit et le combat se termine sans vainqueur.
11. Étant donné le rival, à 5 % de ses PV, quand c'est son tour, alors il ne fuit jamais.
12. Étant donné une équipe entière à 0 PV en mode Normal, quand le combat se termine, alors aucun dinosaure n'est supprimé et chaque dinosaure reçoit une blessure grave.
13. Étant donné un Diplodocus qui touche avec sa signature, quand le tour est résolu, alors la cible est étourdie, ne reçoit pas de blessure de zone, et perd son action suivante.
14. Étant donné un Allosaurus qui touche un Stégosaure à la gorge avec sa signature, quand le tour est résolu, alors la cible reçoit un saignement profond (10 % des PV max par tour, 3 tours) et aucune fracture.
15. Étant donné un adversaire qui annonce une signature au tour N, quand le tour N se résout, alors il effectue aussi son action normale ; au tour N+1, la signature frappe, et son endurance de 5 est dépensée à ce moment-là (R31, R34).
16. Étant donné un Ornitholestes qui a 10 d'endurance et qui enchaîne des signatures, alors la première est permise à 10, la deuxième à 8 et la troisième à 6 (chaque tour régénère 3 après la dépense de 5) ; la quatrième, à 4, est refusée (R23).
17. Étant donné un Dryosaurus adulte qui touche avec sa signature (Ruade lourde) à la gorge, quand le tour est résolu, alors la cible reçoit une blessure de zone (saignement), sans tirage, et la chance de toucher affichée vaut 55 % + 10 points, plafonnée à 95 %, multipliée par (1 − esquive).
18. Étant donné un Dryosaurus adulte qui a 5 d'endurance ou plus, quand il choisit la Foulée de fuite contre un animal sauvage, alors le combat se termine sans vainqueur, sans attaque gratuite de l'adversaire, sans dégât ni blessure, et son endurance baisse de 5 ; s'il la choisit une seconde fois dans le même combat, l'action est grisée.
19. Étant donné un Dryosaurus adulte, quand il choisit la Foulée de fuite contre le rival ou l'alpha, alors l'action est grisée et la raison est affichée.
20. Étant donné un Stégosaure qui boite (pattes touchées), quand il tente de fuir un animal sauvage plus rapide, alors la fuite est bloquée et il doit choisir une autre action ; si c'était un Dryosaurus qui boite, la Foulée de fuite reste disponible (R26 bis, R25 ter).
21. Étant donné un Allosaurus qui touche un Dryosaurus adulte à PV pleins à la gorge avec sa signature (puissance 7), quand le tour est résolu, alors les dégâts sont **62**, le Dryosaurus reste à **8 PV** et n'est pas K.O. (R-031 résolu, D-060).
22. Étant donné un adversaire qui annonce sa signature « à la gorge » au tour N, quand le joueur fait entrer un autre dinosaure au tour N+1, alors la signature frappe la **gorge** du remplaçant (pas la meilleure zone recalculée contre lui), et l'annonce affichée au tour N+1 mentionnait la gorge (R31, R32, D-063).
 
## 9. Dépendances avec les autres systèmes
 
- **Spec combat partie 1 (v1.3)** : R1 à R19 ; la règle de fuite (R9), la capacité de fuite (R9 bis), la précision des signatures (R25 bis, qui remplace R10 pour les signatures) et les puissances de R18 (Allosaurus 7, Dryosaurus signature 10 +10) sont liées ici.
- **Données des espèces (`contenu_combat_especes.md` v1.2)** : effets de signature, bonus de précision, capacité de fuite du Dryosaurus, zones de D-049.
- **Écran de combat (`ux_ecran_combat.md` v1.1)** : affichage de l'aperçu, de la bannière avec zone (U14) et de la capacité de fuite.
- **Croissance (1.7)** : les cicatrices et le bonus de vétéran lisent les blessures de cette partie.
- **Économie (1.8)** : soins, rapatriement et vente d'un animal blessé lisent les blessures persistantes, plaie perforante comprise.
- **Capture (1.5–1.6)** : la fenêtre de dose se réduit avec les blessures ; la boiterie bloque la fuite, la Foulée de fuite permet de quitter un combat sans risque ; l'animal est disponible à la capture après victoire (R45).
- **Simulateur** : option `zone_annoncee_fixe` (9 décembre) ; à activer par défaut dans les mesures à venir.
- Aucune dépendance circulaire.
 
## 10. Risques et questions ouvertes
 
- **Décision D-046 et D-043 :** la règle « seul le toucher est aléatoire » est amendée par la blessure à 40 %. À trancher en revue de studio : si les testeurs trouvent les blessures « arbitraires », on remplace le tirage par une blessure déterministe à partir de 35 % des PV max (R-021).
- **Sortie garantie (R-029) :** la Foulée de fuite (R25 ter) garantit la sortie. Limite validée : une fois par combat. Le joueur réaliste (marge de 10 points) la déclenche dans 25,6 % des combats contre le Diplodocus, et jamais contre le Stégosaure ni l'Ornitholestes. À mesurer en P.3.
- **Dryosaurus, triangle (R-030) :** traité (option B, D-059). La cible de 60 à 75 % contre le Diplodocus n'est atteinte qu'avec un joueur qui utilise la capacité (62 %), pas en symétrique (53 %).
- **Télégraphe trop lisible (D-063) :** avec la zone affichée et fixée, le joueur sait exactement où la signature frappera. En combat à un contre un, il ne peut pas l'esquiver ; avec une équipe de trois, il peut toujours faire entrer le dinosaure le mieux protégé à cette zone. À surveiller avec R-027 (alpha trop facile avec un trio).
- **Plaie perforante :** une infection différée peut sembler punir sans prévenir. Elle doit être annoncée à la blessure (« plaie perforante : risque d'infection si non soignée ») et rappelée au retour au camp.
- **Cumul fracture + infection** : à surveiller, le total des malus ne doit pas rendre un dinosaure inutilisable après une seule défaite.
- **Signature de l'Allosaurus (R-031, résolu) :** à 8, elle tuait un Dryosaurus adulte à PV pleins (71 dégâts sur 70 PV) ; à 7 (D-060), elle le laisse à 8 PV.
- **Rapatriement** : le montant est une question d'économie (1.8), pas de combat.
 
## Revue croisée (QA)
 
- **QA :** une blessure à 40 % sur attaque basique ajoute une variance que le critère « pas de malchance cachée » doit encadrer : c'est pourquoi la chance est affichée (R24) et bornée (plage 25–50 %). La boiterie garantie (R26 bis) supprime le tirage des pattes, ce qui renforce la lisibilité. Le critère 22 couvre D-063 ; il doit être testé avec un changement de dinosaure, donc hors du prototype à un contre un, et rejoué au simulateur.
- **Lead développeur :** R22 et R23 sont séparés pour éviter le double comptage. Les effets de signature sont une liste fermée dans les données, et la capacité de fuite est un champ distinct de la signature. Le compteur « une fois par combat » et l'annonce `{ signature, zone }` sont des états, pas des règles en dur.
- **Directeur créatif :** le télégraphe est la signature du combat. Avec la zone affichée, il devient une vraie lecture de l'animal (« il vise la gorge »), cohérente avec le fantasme du traqueur qui connaît la bête. La Foulée de fuite du Dryosaurus n'a pas de fondement fossile : le Dex le dit (D-051).
 