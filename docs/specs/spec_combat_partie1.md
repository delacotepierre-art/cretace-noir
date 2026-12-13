# Spec combat, partie 1 : tour, actions, dégâts — « Crétacé Noir » (POC)
 
*Version 1.3 (9 décembre 2026, session P.1). Changements par rapport à la v1.2 : **section 10 corrigée** (les mesures de fuite de la v1.1, 87 % et 37 à 52 %, ne se reproduisent pas et sont retirées, D-061 ; la réserve de réconciliation du Dryosaurus est levée) ; R10 et R13 débarrassés de renvois périmés ; §7 renvoie à l'écran de combat et au ressenti minimal (P.1, D-062 à D-065) ; renvois de version mis à jour. Aucune règle de jeu ne change. Changements de la v1.2 conservés : capacité de fuite distincte de la signature (R9 bis, D-059), signature de dégâts du Dryosaurus (R18), signature de l'Allosaurus à 7 (D-060). Base : fiche v2.6, plan v1.9, `equilibrage_combat.md` (v1.2), `contenu_combat_especes.md` (v1.2), spec partie 2 (v1.5), `ux_ecran_combat.md` (v1.1). Décisions liées : D-001, D-013, D-015, D-021, D-042 à D-045, D-053, D-055, D-056, D-059 à D-062, D-064.*
 
## 1. Objectif du joueur et moteur de plaisir servi
 
À chaque tour, le joueur fait un choix lisible dont il voit le risque avant de confirmer : quelle zone viser, avec quelle attaque, ou s'il vaut mieux souffler, changer ou fuir. Il sert « Encore un combat » : un combat court (4 à 12 tours selon les paires, cible 5 à 10 en médiane), où une défaite s'explique toujours par un choix ou par un pourcentage affiché, jamais par un tirage caché.
 
## 2. Règles (numérotées)
 
**Équipe et déroulé**
- **R1.** Chaque camp aligne une équipe de **3 dinosaures au plus** (D-042). Un seul est actif à la fois. Le prototype P.3 utilise 1 dinosaure par camp.
- **R2.** Un combat est une suite de **tours**. Un tour = chaque camp choisit une action, puis les actions se résolvent dans l'ordre de R3. Les choix sont faits sans connaître l'action adverse du même tour (pas de blocage ni de réaction instantanée).
- **R3. Ordre de résolution.** (a) Les actions *Changer* et *Objet*, puis (b) les actions *Attaquer*, *Souffler*, *Fuir* et *Foulée de fuite* (capacité du Dryosaurus) par **Agilité effective décroissante**. En cas d'égalité d'Agilité effective : le joueur agit en premier. Si les deux camps changent ou utilisent un objet, le joueur passe en premier.
- **R4. Stats effectives.** Les stats utilisées sont celles du stade (juvénile × 0,6 ; adulte × 1) puis modifiées par les blessures (partie 2). Elles sont arrondies à l'entier le plus proche une seule fois, à la création de l'état. Les PV maximums valent **Vigueur effective × 2**.
 
**Actions** (une seule par tour)
- **R5. Attaquer.** Le joueur choisit **une zone** (gorge, flanc, pattes) puis **une attaque** (basique ou signature). L'attaque est impossible si l'endurance est insuffisante (coûts : basique 2, signature 5, détails en partie 2). À l'écran, le choix de l'attaque confirme l'action (deux touchers, D-064).
- **R6. Souffler.** Passe le tour et récupère de l'endurance (valeur et cumul avec la régénération : partie 2, R23).
- **R7. Changer.** Le dinosaure actif est remplacé par un autre dinosaure de l'équipe qui n'est pas hors de combat. Cela **consomme le tour** : le remplaçant entre en jeu avant les attaques (R3) et peut donc être visé par l'attaque adverse du même tour. Après un K.O. (dinosaure à 0 PV), le remplacement est **gratuit** et n'ouvre pas de tour adverse.
- **R8. Objet.** Utilise un objet de l'inventaire (soin, tranquillisant, appât ; effets en phase 1B et 2). Résolu avant les attaques (R3).
- **R9. Fuir.** **Jamais tirée au hasard.** Le combat se termine sans vainqueur, **sauf** si le dinosaure actif est mis K.O. par l'attaque gratuite décrite ci-dessous. Si le dinosaure actif du joueur est **moins agile** que l'adversaire (Agilité effective strictement inférieure), l'adversaire lui porte avant la fuite **une attaque basique gratuite** à une zone choisie par l'adversaire (sans coût d'endurance, avec les règles normales de touche et de dégâts). La fuite est **impossible** contre le rival et l'alpha. La boiterie (partie 2) empêche la fuite (D-053).
- **R9 bis. Foulée de fuite (capacité du Dryosaurus, D-059 ; nom provisoire).** Le Dryosaurus dispose d'une **capacité** distincte de sa signature de dégâts (R18) : elle coûte **5 d'endurance**, termine le combat **sans vainqueur, à coup sûr** (100 % du temps) et **ne fait aucun dégât**. Elle **ne donne pas** d'attaque gratuite, même si le Dryosaurus est plus lent. Elle est **impossible** contre le rival et l'alpha (règle de R9). **Limite : une fois par combat** (D-056, validée ; risque R-029). La boiterie (R26 bis) ne la bloque pas. Elle n'est pas annoncée (le télégraphe ne concerne que les signatures de l'adversaire, partie 2) et elle s'exécute dans l'ordre de R3. Elle termine le combat pour toute l'équipe, mais seulement si le Dryosaurus est actif (D-065). Un compteur d'état enregistre l'usage ; ce n'est pas une règle en dur.
 
**Touche et dégâts d'une attaque**
- **R10. Chance de toucher** = précision de la zone (plus le bonus de précision de la signature, s'il y a lieu) × (1 − esquive), avec les précisions : **gorge 55 %**, flanc 90 %, pattes 80 % (réglage 1.4-A, fiche §6.3). Le total est plafonné à 95 % pour une signature.
- **R11. Esquive** du défenseur = `min(30 %, max(0, Agilité effective du défenseur − Agilité effective de l'attaquant) × 0,4 %)`. Elle vaut 0 si l'attaquant est au moins aussi agile.
- **R12. Un seul tirage.** Le seul aléa du combat est le tirage du toucher : un nombre pseudo-aléatoire à graine (de 0 à 100) comparé à la chance de toucher (R10). Il n'y a **ni coup critique, ni variation aléatoire des dégâts** (D-043). La chance de toucher en pourcentage **et les dégâts exacts** sont **affichés avant la confirmation** de l'attaque (D-062).
- **R13. Multiplicateur de type** : × **1,25** si l'attaquant a l'avantage, × **0,80** s'il a le désavantage, × 1,0 sinon (triangle Rapide > Colosse > Cuirassé > Rapide ; D-053). Le détail par espèce et les mesures (dont le Dryosaurus) sont dans `equilibrage_combat.md`.
- **R14. Multiplicateur de zone** : gorge × 1,5 ; flanc × 1,0 ; pattes × **0,8**.
- **R15. Plafond (D-044).** Le produit `type × zone` est **plafonné à × 2,0**. Il n'est pas plafonné vers le bas. *Note : avec les valeurs de R13 et R14, le produit maximal est 1,25 × 1,5 = 1,875 : le plafond ne se déclenche plus dans le roster actuel. Il est conservé comme garde-fou pour les espèces futures.*
- **R16. Carapace effective de la zone visée.** `Carapace effective = Carapace du défenseur × k`, avec k = **1,5** si la zone est **blindée** pour l'espèce, **0,85** si elle est **vulnérable**, **1,0** sinon. Une zone ne peut pas être à la fois blindée et vulnérable.
- **R17. Formule des dégâts** (valeur décimale, arrondie une seule fois à la fin) :
  `dégâts = Force × puissance ÷ 10 × min(2,0 ; type × zone) × 100 ÷ (100 + Carapace effective)`
  puis arrondi à l'**entier le plus proche** ; **au minimum 1** si l'attaque touche. Les PV ne descendent pas sous 0.
- **R18. Puissance.** Attaque basique : **5**. Attaque signature : **10** par défaut ; **7** pour la signature de l'Allosaurus (D-060, remplace 8 de la v1.1 ; R-024 et R-031). La signature du **Dryosaurus** fait des dégâts : puissance **10**, blessure de zone, **bonus de précision + 10** (D-059). La Foulée de fuite (R9 bis) ne fait pas de dégâts. Les puissances sont dans les données par espèce (`contenu_combat_especes.md`, v1.2).
- **R19. Attaque ratée.** Aucun dégât, aucune blessure ; l'endurance est quand même dépensée.
 
## 3. Paramètres chiffrés
 
| Paramètre | Valeur (v1.3) | Plage à calibrer |
|---|---|---|
| Taille d'équipe | 3 (prototype : 1) | fixe (D-042) |
| Précision gorge / flanc / pattes | **55 %** / 90 % / 80 % | 55–65 / 85–95 / 75–85 |
| Bonus de précision de signature | Ornitholestes +15 ; **Dryosaurus +10** ; autres 0 | 0–15 |
| Esquive par point d'Agilité d'écart | 0,4 % | 0,3–0,5 % |
| Plafond d'esquive | 30 % | 25–35 % |
| Multiplicateurs de zone | **1,5 / 1,0 / 0,8** | fixes |
| Avantage / désavantage de type | **1,25 / 0,80** | 1,2–1,3 / 0,75–0,85 |
| Plafond type × zone | 2,0 | fixe (garde-fou) |
| Zone blindée / vulnérable (Carapace) | × 1,5 / **× 0,85** | 0,8–0,9 pour la vulnérable |
| Puissance basique / signature | **5** / 10 (Allosaurus : **7**) | 5–6 / 8–12 |
| Foulée de fuite (Dryosaurus, R9 bis) | coût 5, fuite assurée, pas de dégâts, **une fois par combat** | fixe (D-056) |
| Attaque gratuite lors d'une fuite (R9) | basique, sans endurance | fixe |
| Durée cible d'un combat | 5 à 10 tours en médiane | 4 à 12 tours observés (R-025) |
 
**Valeur moyenne de chaque zone** (multiplicateur de type × multiplicateur de zone × précision, hors Carapace) : avec avantage de type, gorge 1,25 × 1,5 × 0,55 = **1,03** ; flanc 1,25 × 1,0 × 0,90 = **1,13** ; pattes 1,25 × 0,8 × 0,80 = **0,80**. Sans avantage : gorge 0,83 ; flanc 0,90 ; pattes 0,64. Le flanc reste la zone la plus rentable avec avantage de type ; la gorge reste la meilleure contre un flanc blindé et sert au saignement (partie 2). Le choix réel des joueurs simulés est gorge 43 %, flanc 39 %, pattes 18 % (`equilibrage_combat.md`, section 6.1).
 
**Exemples chiffrés (adultes, attaque basique, puissance 5, calculs vérifiés par simulateur le 5 décembre et au script le 9 décembre)**
 
| Attaquant → défenseur | Zone | Dégâts | PV du défenseur | Chance de toucher |
|---|---|---|---|---|
| Stégosaure → Ornitholestes | flanc | **18** | 90 | 90 % × (1 − 22 %) = **70 %** |
| Stégosaure → Ornitholestes | gorge | **27** | 90 | 55 % × (1 − 22 %) = **43 %** |
| Stégosaure → Ornitholestes | pattes | 14 | 90 | 80 % × (1 − 22 %) = **62 %** |
| Allosaurus → Stégosaure | gorge | **53** | 130 | 55 % × (1 − 0 %) = **55 %** (l'Allosaurus est plus agile) |
| Allosaurus → Stégosaure | flanc (blindé) | 27 | 130 | 90 % = 90 % |
| Diplodocus → Stégosaure | gorge | 24 | 130 | 55 % × (1 − 4 %) ≈ **53 %** |
| Ornitholestes → Diplodocus | flanc | 18 | 160 | 90 % (l'attaquant est plus agile : pas d'esquive) |
| Ornitholestes → Stégosaure | gorge | 17 | 130 | 55 % (pas d'esquive) |
| Allosaurus → Ornitholestes | gorge | 45 | 90 | 55 % × (1 − 12 %) ≈ **48 %** |
 
Le coup le plus fort en basique du roster est l'Allosaurus sur l'Ornitholestes à la gorge : 45 sur 90 PV, soit 50 %. **Aucun coup basique ne met un adulte K.O. d'un seul coup.** La signature de l'Allosaurus, à puissance 7 (D-060), inflige **62 dégâts** à la gorge d'un Ornitholestes adulte de 90 PV (69 %) avec une chance de toucher de 48 % (pas de K.O. à PV pleins). À puissance 8 (ancienne valeur), elle en infligeait 71 : c'est ce qui tuait un Dryosaurus à 70 PV (R-031).
 
## 4. Données (schéma JSON, exemple)
 
```json
{
  "regles_combat": {
    "equipe_max": 3,
    "precision_zone": { "gorge": 0.55, "flanc": 0.90, "pattes": 0.80 },
    "multiplicateur_zone": { "gorge": 1.5, "flanc": 1.0, "pattes": 0.8 },
    "multiplicateur_type": { "avantage": 1.25, "desavantage": 0.80, "neutre": 1.0 },
    "plafond_type_zone": 2.0,
    "carapace_zone": { "blindee": 1.5, "vulnerable": 0.85, "normale": 1.0 },
    "esquive": { "par_point_agilite": 0.004, "plafond": 0.30 },
    "puissance": { "basique": 5, "signature": 10 },
    "fuite": { "attaque_gratuite_si_plus_lent": true, "interdite_contre": ["rival", "alpha"], "bloquee_par_boiterie": true }
  },
  "espece_exemple": {
    "id": "stegosaurus", "type": "cuirasse",
    "stats": { "vigueur": 65, "force": 35, "agilite": 30, "carapace": 70 },
    "zones": { "gorge": "vulnerable", "flanc": "blindee", "pattes": "vulnerable" },
    "signature": { "effet": "blessure_zone", "plaie_perforante": true, "puissance": 10 }
  },
  "espece_fuite": {
    "id": "dryosaurus", "type": "rapide",
    "stats": { "vigueur": 35, "force": 45, "agilite": 95, "carapace": 25 },
    "zones": { "gorge": "vulnerable", "flanc": "normale", "pattes": "normale" },
    "signature": { "effet": "blessure_zone", "puissance": 10, "bonus_precision": 10 },
    "capacite": { "effet": "fuite_assuree", "cout_endurance": 5, "degats": 0, "limite_par_combat": 1, "bloquee_contre": ["rival", "alpha"] }
  }
}
```
 
Aucune de ces valeurs n'est écrite dans la logique du moteur (principe « piloté par les données »). La liste des effets (`blessure_zone`, `fuite_assuree`, `etourdissement`, `saignement_profond`) est fermée et contrôlée à la validation des données.
 
## 5. États et transitions
 
États d'un combat : `choix` (les deux camps choisissent) → `resolution` (actions résolues dans l'ordre de R3, une à une, avec journal) → `verification` (K.O., fin de combat, remplacement) → retour à `choix`, ou `fin`. Le remplacement gratuit après un K.O. est un état `remplacement` intermédiaire. Les règles de fin de combat et les blessures sont en partie 2.
 
Signatures du moteur (fonctions pures, sans effet de bord) :
`resoudreTour(etat, actionJoueur, actionAdversaire, graine) → { nouvelEtat, evenements[] }`
`apercuAttaque(etat, zone, attaque) → { chance, degats, effet, cout }` (utilise la même fonction de dégâts que `resoudreTour`, `ux_ecran_combat.md` critère 17)
 
## 6. Cas limites et situations d'échec
 
- **Égalité d'Agilité** : le joueur agit en premier (R3). Si un dinosaure est mis K.O. avant d'agir, son action est annulée.
- **Défenseur K.O. au milieu du tour** : l'attaquant plus lent n'agit pas ; son endurance n'est pas dépensée.
- **Attaque sur un dinosaure remplacé le même tour** : elle vise le remplaçant (R7).
- **Zone blindée et zone vulnérable** : jamais sur la même zone d'une espèce (contrôle à la validation des données).
- **Plafond atteint** : jamais dans le roster actuel (R15).
- **Fuite d'un dinosaure plus lent et à PV faibles** : si l'attaque gratuite le met K.O., la fuite ne se produit pas : le K.O. s'applique, le remplacement est gratuit (R7) et le combat continue. Le joueur est prévenu avant la confirmation (« fuite coûteuse ») lorsque les dégâts maximums possibles de l'attaque gratuite atteignent ses PV restants ; la fuite demande alors un deuxième toucher (`ux_ecran_combat.md`, U10).
- **Foulée de fuite sans endurance** : l'option est grisée avec la raison affichée (R9 bis).
- **Foulée de fuite utilisée une deuxième fois dans le même combat** : l'option est grisée avec la raison affichée (limite D-056).
- **Dryosaurus en boiterie** : la Foulée de fuite reste disponible (la boiterie bloque la fuite de R9, pas la capacité de R9 bis).
- **Dryosaurus sur le banc** : la Foulée de fuite n'est pas proposée ; il faut d'abord le faire entrer (D-065).
- **Attaque impossible faute d'endurance** : l'option est grisée avec la raison affichée.
- **Aucun dinosaure disponible pour changer** : l'action *Changer* est grisée.
- **Graine** : le même état, les mêmes actions et la même graine donnent toujours le même résultat (test d'équilibrage et de rejeu).
 
## 7. Retours visuels et sonores (UX, ressenti)
 
- **Écran de combat** : `ux_ecran_combat.md` (v1.1, validé). Sélection en deux temps (zone, puis attaque qui confirme, D-064) ; aperçu avec chance de toucher, dégâts exacts, effet de blessure et coût (D-062) ; mention « avantage », « désavantage » ou « neutre » (R13) ; Foulée de fuite dans la liste des actions, sans pourcentage ; barre d'ordre du tour avec l'Agilité effective ; journal d'une ligne par événement ; avertissement « fuite coûteuse ».
- **Ressenti** : `spec_ressenti_minimal.md` (v1.0, validé). Arrêt sur impact de 80 à 120 ms et tremblement proportionnels à la part des PV retirés ; quatre sons (touche, manqué, blessure, K.O.). Le son « coup très efficace » prévu dans la v1.2 est retiré : le plafond qui le déclencherait n'est jamais atteint (R15).
- Aucune information ne passe uniquement par le survol (D-021).
 
## 8. Critères d'acceptation (testables)
 
1. Étant donné un Stégosaure et un Ornitholestes adultes, quand le Stégosaure vise le flanc avec une attaque basique et que le tirage touche, alors les dégâts sont **18** et la chance de toucher affichée est **70 %**.
2. Étant donné les mêmes dinosaures, quand le Stégosaure vise la gorge, alors les dégâts sont **27** et la chance de toucher affichée est **43 %**.
3. Étant donné l'Allosaurus adulte et le Stégosaure adulte, quand l'Allosaurus vise la gorge avec une attaque basique et touche, alors les dégâts sont **53** et la chance de toucher affichée est **55 %**.
4. Étant donné une attaque dont le calcul donne moins de 1, quand elle touche, alors les dégâts sont **1**.
5. Étant donné deux dinosaures de même Agilité effective, quand le tour est résolu, alors celui du joueur agit en premier.
6. Étant donné un dinosaure joueur plus lent que l'adversaire, quand le joueur choisit *Fuir* et que son dinosaure survit à l'attaque gratuite, alors le combat se termine sans vainqueur, **dans 100 % des cas** pour la même entrée.
7. Étant donné un dinosaure joueur plus lent dont les PV sont inférieurs aux dégâts de l'attaque gratuite, quand il choisit *Fuir* et que l'attaque touche, alors il est K.O., le combat continue et le remplacement est gratuit.
8. Étant donné le même état, les mêmes actions et la même graine, quand le tour est résolu deux fois, alors les deux résultats sont identiques (**déterminisme**).
9. Étant donné un défenseur dont la zone est blindée, quand on calcule les dégâts, alors la Carapace effective vaut Carapace × 1,5 pour cette zone uniquement.
10. Étant donné un joueur qui change de dinosaure et un adversaire qui attaque, quand le tour est résolu, alors le remplaçant encaisse l'attaque.
11. Étant donné un dinosaure mis K.O. avant son action, quand le tour se poursuit, alors son action est annulée et son endurance intacte.
12. Étant donné une fuite impossible (rival ou alpha), quand le joueur ouvre le menu, alors l'action est grisée et la raison est affichée.
13. Étant donné 10 000 combats simulés (1.4), quand on mesure les coups d'un dinosaure adulte sur un adversaire adulte, alors **aucun coup basique n'inflige plus de 70 % des PV max de la cible** (maximum mesuré : 50 %).
14. Étant donné une chance de toucher affichée de X %, quand 10 000 tirages sont simulés, alors la fréquence de touche est dans ± 1 point de X %.
15. Étant donné un Dryosaurus adulte actif avec 5 d'endurance ou plus, quand le joueur utilise la Foulée de fuite contre un animal sauvage, alors le combat se termine sans vainqueur, sans attaque gratuite de l'adversaire, et l'endurance baisse de 5 ; quand il tente de la réutiliser dans le même combat, alors l'option est grisée avec la raison affichée.
16. Étant donné un Dryosaurus adulte, quand la Foulée de fuite est demandée contre le rival ou l'alpha, alors l'option est grisée et la raison est affichée.
17. Étant donné un Dryosaurus adulte, quand il utilise sa signature de dégâts contre une zone, alors la signature inflige des dégâts (blessure de zone), et la chance de toucher affichée vaut la précision de la zone + 10 points, plafonnée à 95 %, × (1 − esquive).
18. Étant donné l'Allosaurus adulte et l'Ornitholestes adulte, quand l'Allosaurus utilise sa signature sur la gorge et touche, alors les dégâts sont **62** (sur 90 PV), la chance de toucher affichée est **48 %**, et l'Ornitholestes n'est pas K.O.
19. Étant donné n'importe quel état, zone et attaque, quand on compare `apercuAttaque` aux dégâts infligés par `resoudreTour` sur une touche, alors ils sont identiques (D-062).
 
## 9. Dépendances avec les autres systèmes
 
- **Combat partie 2 (v1.5)** : endurance, blessures (dont la boiterie qui bloque la fuite de R9 mais pas la capacité de R9 bis), télégraphe (annonce adverse un tour avant, avec sa zone fixée, D-063 ; endurance dépensée à l'exécution), fin de combat.
- **Données des espèces (`contenu_combat_especes.md` v1.2)** : stats, puissance, signature et capacité par espèce ; quatre capturables dont le Dryosaurus.
- **Équilibrage (`equilibrage_combat.md` v1.2)** : justification des valeurs des sections 2 et 3.
- **Écran et ressenti (P.1)** : `ux_ecran_combat.md` (v1.1), `spec_ressenti_minimal.md` (v1.0).
- **Capture (1.5–1.6)** : la capacité de fuite et la boiterie influent sur la capture (un animal sauvage ne s'enfuit pas quand on le blesse aux pattes ; le Dryosaurus peut quitter un combat perdu sans risque).
- Aucune dépendance circulaire détectée.
 
## 10. Risques et questions ouvertes
 
- **Sortie garantie (R-029) :** la Foulée de fuite garantit la sortie. Mesure reproduite (joueur réaliste, marge de 10 points) : le Dryosaurus fuit dans **25,6 %** des combats contre le Diplodocus et **jamais** contre le Stégosaure ni l'Ornitholestes. Les chiffres de la v1.1 (87 % contre l'Ornitholestes, 37 à 52 % contre le Diplodocus) ne se reproduisent pas et sont retirés (D-061). Parade en place : **une fois par combat** (D-056) ; à mesurer en P.3.
- **Triangle du Dryosaurus (R-030, traité) :** option B (D-059). Mesure symétrique (politique `ai`) : 53 % contre le Diplodocus, 20 % contre le Stégosaure, 61 % contre l'Ornitholestes. Avec un joueur réaliste qui utilise la capacité : 62 % contre le Diplodocus, dans la cible de 60 à 75 %.
- **Durée des duels de tanks (R-025) :** Stégosaure–Diplodocus et Diplodocus–Diplodocus durent 11 à 12 tours en médiane. À observer en P.3.
- **Alpha et trio (R-027) :** un trio d'adultes bat largement l'Allosaurus à puissance 7 (90 à 95 % selon la mesure). À traiter avant le playtest de l'alpha.
- **Plafond de type inactif (D-044) :** garde-fou sans effet dans le roster actuel ; ne pas le supprimer, il protège les espèces futures.
- **Stratégie dominante :** le jeu adaptatif bat les politiques fixes dans 8 paires sur 9 (`equilibrage_combat.md`, section 6.3). L'aperçu chiffré (D-062) rend le meilleur coup plus facile à trouver : à surveiller en playtest.
- **Ressemblance avec la franchise de référence :** le changement avant les attaques est une convention de genre ; la zone, l'endurance, l'aperçu chiffré et la fuite déterministe nous distinguent, ainsi que la capacité de fuite.
 
## Revue croisée (QA et lead développeur)
 
- **QA :** les exemples ajoutés le 9 décembre (Stégosaure aux pattes, Ornitholestes à la gorge) sont ceux de l'écran de combat, vérifiés au script. Le critère 19 garantit que l'aperçu ne ment jamais. La Foulée de fuite est couverte par les critères 15 et 16 ; la signature de dégâts du Dryosaurus par le critère 17.
- **Lead développeur :** la capacité de fuite est un type d'effet distinct de la signature dans la liste fermée des données (`fuite_assuree`, dans un champ `capacite`). La limite par combat est un compteur d'état, pas une règle en dur. `apercuAttaque` est une fonction pure du moteur, pas de l'interface. La spec reste implémentable sans question.
 