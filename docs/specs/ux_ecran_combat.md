# Écran de combat, ordinateur et mobile — « Crétacé Noir » (POC)
 
*Version 1.1 (9 décembre 2026), session P.1. Statut : **validé par Pierre le 9 décembre** (D-065). Changements par rapport à la v1.0 : les trois choix provisoires sont tranchés (D-062 : dégâts exacts dans l'aperçu ; D-063 : zone de la signature annoncée fixée et affichée ; D-064 : deux touchers par attaque) ; critère 18 ajouté ; `temps_decision_s` intégré au protocole (v1.4). Base : spec combat partie 1 (v1.3), partie 2 (v1.5), `contenu_combat_especes.md` (v1.2), fiche v2.6 (§6, §13), protocole de playtest (v1.4). Décisions liées : D-021, D-023, D-041, D-043, D-046, D-052, D-056, D-059, D-062 à D-065. Complément : `spec_ressenti_minimal.md` (impact, tremblement, sons).*
 
---
 
## 1. Objectif du joueur et moteur de plaisir servi
 
À chaque tour, le joueur voit tout ce qui compte (PV, endurance, ordre du tour, blessures, annonce adverse), choisit une zone, lit le risque et confirme. Après une défaite, il sait pourquoi il a perdu. Moteur servi : **« Encore un combat »** (décision rapide, lisible, qui claque). Second moteur : **« Mon dinosaure a une histoire »** (les blessures se voient sur l'écran et restent après le combat).
 
Contraintes : même écran sur ordinateur et sur mobile (D-021), aucune information réservée au survol, aucune malchance cachée (D-043), aucun enchaînement automatique des combats (protocole §6).
 
---
 
## 2. Règles d'écran (numérotées)
 
**Ce qui est toujours visible**
- **U1. Un seul écran, sans défilement pendant le choix.** Sur mobile, tout tient dans 360 × 640 px (portrait). Sur ordinateur, à partir de 1024 × 640 px.
- **U2. Fiche de chaque camp** : nom de l'espèce, « sauvage » / « rival » / « alpha » ou « ton », stade (juvénile / adulte), type (Rapide, Colosse, Cuirassé), **PV en nombre et en barre**, **endurance en 10 crans** avec la valeur, blessures en cours (icône **et** mot, avec durée restante pour le saignement).
- **U3. Barre d'ordre du tour** : qui agit en premier ce tour, avec l'Agilité effective (« ① Ornitholestes 85 · ② Ton Stégosaure 30 »). Elle se met à jour dès qu'une boiterie change l'Agilité. Changer et Objet passent toujours en premier (R3) : la barre l'indique quand le joueur choisit l'une de ces actions.
- **U4. Indicateur de type** : à côté des zones, « Avantage de type (× 1,25) », « Désavantage (× 0,80) » ou « Neutre ». Texte, pas seulement une couleur.
 
**Attaquer : sélection en deux temps** (R-019, ambiguïté 13, D-064)
- **U5. Temps 1, la zone.** Trois boutons **Gorge**, **Flanc**, **Pattes**, chacun avec la chance de toucher de l'attaque basique et l'état de la zone pour cette espèce (« blindée », « vulnérable »). Toucher un bouton **sélectionne** la zone et ouvre l'aperçu ; **rien n'est joué**. La zone se surligne aussi sur le dessin de l'adversaire. Retoucher une autre zone change la sélection, sans pénalité.
- **U6. Temps 2, l'attaque.** Deux grands boutons, **Basique** et **Signature** (avec son nom), affichent l'aperçu complet (U7). **Toucher l'un de ces boutons confirme l'attaque** (D-064). Un bouton « Retour » annule la sélection de zone.
- **U7. Aperçu d'une attaque** (une ligne par bouton, D-062) : coût d'endurance ; chance de toucher en % (bonus de signature compris, plafond 95 %) ; **dégâts exacts si l'attaque touche** ; effet de blessure :
  - basique sous le seuil : « pas de blessure (moins de 20 % des PV) » ;
  - basique au-dessus du seuil : « blessure 40 % : saignement » (ou fracture) ;
  - basique aux pattes : « boiterie garantie » ;
  - signature : l'effet garanti de l'espèce (« saignement + plaie perforante », « étourdissement », « saignement profond »…).
- **U8. Avant le temps 1**, la zone des attaques affiche « Choisis une zone à viser ». Aucune attaque ne peut partir sans zone.
 
**Les autres actions**
- **U9. Souffler** : bouton qui affiche le gain réel, plafond compris (« Souffler : + 5 → 10 »). Il ne passe par aucun aperçu : un toucher le confirme.
- **U10. Fuir** : bouton toujours présent. Si le dinosaure du joueur est plus lent, l'avertissement est écrit **sur le bouton** : « Coup gratuit avant la fuite : jusqu'à 17 dégâts ». Si ces dégâts maximaux atteignent ses PV restants : « Fuite coûteuse : tu peux être mis K.O. ». La fuite demande alors une **confirmation** (deuxième toucher), car elle peut coûter un K.O.
- **U11. Foulée de fuite (Dryosaurus, R9 bis)** : bouton à part dans les actions, **pas dans les attaques**, sans zone ni pourcentage : « Foulée de fuite : fuite assurée, 5 d'endurance, une fois par combat ». Un toucher la confirme. Elle n'apparaît que si le **Dryosaurus est actif**.
- **U12. Changer** et **Objet** suivent les règles R7 et R8. **Dans le prototype, ils sont masqués** (1 dinosaure par camp, pas d'inventaire) : un bouton qui ne sert à rien serait une action morte de plus (R-026).
- **U13. Action impossible = grisée, avec la raison écrite sous le bouton** : « 5 d'endurance requis, tu en as 4 », « Fuite impossible : tu boites », « Fuite impossible contre le rival », « Foulée de fuite déjà utilisée », « Aucun dinosaure disponible ». Jamais d'infobulle.
 
**L'annonce adverse (télégraphe, D-052, D-063)**
- **U14.** Dès qu'un adversaire annonce sa signature, une **bannière** s'affiche entre les fiches et les actions, **avec la zone visée** : « L'Ornitholestes s'apprête à : Griffe-éclair. Elle frappera au prochain tour, à la gorge. Effet : saignement garanti. » La zone est fixée à l'annonce et ne change pas, même si tu changes de dinosaure (spec 2, R31). Le dessin de l'adversaire prend une posture de préparation.
- **U15.** La « barre de temps » demandée par la spec 2 (§7) est un **repère de tours** (« dans 1 tour »), pas un chronomètre : le jeu est au tour par tour, aucune action n'est pressée par le temps.
- **U16.** La bannière reste visible pendant tout le choix du joueur, puis disparaît quand la signature frappe ou est annulée (« Griffe-éclair annulée : l'Ornitholestes est hors de combat »).
 
**Résolution et journal**
- **U17. Pendant la résolution**, les entrées sont verrouillées. Les actions se jouent **une par une, dans l'ordre de R3**, avec leur ressenti (`spec_ressenti_minimal.md`). Un toucher n'importe où **accélère** la séquence (× 3) ; il ne la saute jamais entièrement, pour que le joueur voie ce qui s'est passé.
- **U18. Journal** : les **3 dernières lignes** sont visibles sous les actions (ordinateur) ou s'affichent une à une pendant la résolution (mobile). Le journal complet s'ouvre par un bouton « Journal ». Une ligne par événement, factuelle et chiffrée : « Ton Stégosaure vise la gorge : touché (43 %). 27 dégâts. Saignement (4 % par tour, 3 tours). » ; « L'Ornitholestes vise les pattes : manqué (80 %). »
- **U19. Fin de tour** : les effets de fin de tour (saignement, régénération) s'affichent avec leur propre ligne de journal (« Saignement : − 4 PV »).
 
**Fin de combat**
- **U20. Écran de fin** : issue (victoire, défaite, fuite, l'animal s'enfuit) ; nombre de tours ; dégâts infligés et subis ; **attaques touchées sur tentées, avec la chance moyenne affichée** (« 3 sur 5, chance moyenne affichée 58 % ») ; blessures qui restent après le combat. Ce récapitulatif répond à « pourquoi j'ai perdu » sans parler de chance.
- **U21. Pas d'enchaînement automatique** : deux boutons, « Nouveau combat » et « Arrêter ». Pas de compte à rebours, pas de relance proposée par une fenêtre (protocole §6, `lance_par`).
- **U22. Remplacement après K.O.** (hors prototype) : écran de choix obligatoire parmi les dinosaures restants, sans tour adverse (R7).
 
**Tactile, ordinateur et accessibilité**
- **U23. Cibles tactiles** (ambiguïté 13) : au moins **48 × 48 px CSS**, espacées d'au moins **8 px**. Boutons d'attaque : pleine largeur, **56 px** de haut. Le panneau d'actions occupe le **bas de l'écran** sur mobile (zone du pouce).
- **U24. Dessin de l'adversaire** : les zones s'y surlignent quand on sélectionne un bouton. **Sur ordinateur seulement**, un clic sur une zone du dessin équivaut au bouton de zone (raccourci). Sur mobile, le dessin n'est pas une cible : les zones d'un Ornitholestes y feraient moins de 20 px.
- **U25.** Aucune information au survol (D-021). Aucune information par la couleur seule : chaque état a un mot ou une icône.
- **U26.** Texte minimal : 16 px sur mobile (14 px pour les mentions secondaires).
 
**Données et mesures**
- **U27.** Tous les textes de l'écran sont dans les données (`textes_combat.json`), avec des variables (`{espece}`, `{signature}`, `{pct}`). Les textes de cette spec sont provisoires ; leur voix définitive vient en 2.2 et 2.3.
- **U28. Mesures du journal de partie** (protocole v1.4, §6), définies par l'écran :
  - `temps_visee_s` : du **premier toucher d'une zone** dans le tour à la **confirmation** de l'attaque ;
  - `erreurs_visee` : nombre de **changements de zone et de « Retour »** avant confirmation, dans le tour ;
  - `temps_decision_s` (D-065) : du début du choix (panneau déverrouillé) à la confirmation de n'importe quelle action. Il sépare le temps de réflexion du temps de visée (biais « ergonomie jugée à la place du jeu », protocole §10).
 
**Capacité de fuite et équipe** (ambiguïté 16, D-065)
- **U29.** La Foulée de fuite termine le combat **pour toute l'équipe** : un Dryosaurus actif peut donc sortir ses coéquipiers d'un combat perdu. Elle n'est utilisable que si le Dryosaurus est **actif** ; s'il est sur le banc, il faut d'abord le faire entrer (Changer, qui coûte un tour). La question « peut-on la donner à une autre espèce ? » reste en 2.2.
 
---
 
## 3. Paramètres chiffrés
 
| Paramètre | Valeur | Plage |
|---|---|---|
| Écran minimal mobile / ordinateur | 360 × 640 / 1024 × 640 px | fixe |
| Cible tactile minimale | 48 × 48 px CSS, espacement 8 px | 44–56 px |
| Hauteur des boutons d'attaque (mobile) | 56 px | 48–64 px |
| Lignes de journal visibles (ordinateur) | 3 | 2–4 |
| Accélération de la résolution | × 3 par toucher | × 2 à × 4 |
| Durée maximale d'un tour animé (sans accélération) | 2,5 s | 1,5–3 s |
| Taille de texte (mobile) | 16 px, 14 px secondaire | fixe |
| Touchers par attaque | 2 (zone, puis attaque) | fixe (D-064) |
 
**Repères de taille tactile** (pour mémoire) : les recommandations d'Apple (44 points) et de Material Design (48 dp) encadrent la valeur retenue. Le playtest P.3 tranche par les mesures `temps_visee_s` et `erreurs_visee`.
 
**Budget de temps :** un combat cible dure 5 à 10 tours en 2 à 4 minutes (vision). Avec 2,5 s d'animation au plus par tour, il reste au moins 10 s de décision par tour pour un combat de 10 tours en 2 minutes.
 
---
 
## 4. Maquettes textuelles
 
**Situation d'exemple** (prototype recommandé) : ton Stégosaure adulte (PV 118/130, endurance 5/10) contre un Ornitholestes sauvage adulte (PV 63/90, endurance 6/10, saignement 2 tours). L'Ornitholestes a annoncé Griffe-éclair à la gorge. Tu as sélectionné la **gorge**. Les chiffres sont ceux du moteur (vérifiés au script le 9 décembre, R10 à R18).
 
### 4.1 Ordinateur (paysage, ≥ 1024 × 640)
 
```
┌────────────────────────────────────────────────────────────────────────────────┐
│ Tour 3     Ordre : ① Ornitholestes (Agi 85)  ② Ton Stégosaure (Agi 30)  [Journal] [Son] │
├────────────────────────────────────────────────────────────────────────────────┤
│  ORNITHOLESTES sauvage · adulte · Rapide                    ┌──────────────────┐ │
│  PV  ██████████████░░░░░░░░  63 / 90                         │ dessin adverse   │ │
│  Endurance ■■■■■■□□□□  6 / 10                                │ gorge surlignée  │ │
│  Blessures : 🩸 saignement (encore 2 tours)                  │ « posture »      │ │
│                                                              └──────────────────┘ │
│  ┌──────────────────┐            TON STÉGOSAURE · adulte · Cuirassé               │
│  │ dessin joueur    │            PV  ██████████████████░░  118 / 130              │
│  └──────────────────┘            Endurance ■■■■■□□□□□  5 / 10   Blessures : aucune │
├────────────────────────────────────────────────────────────────────────────────┤
│ ⚠ L'Ornitholestes s'apprête à : GRIFFE-ÉCLAIR · dans 1 tour · à la gorge · saignement garanti │
├────────────────────────────────────────────────────────────────────────────────┤
│ VISER   [■ Gorge · vulnérable · 43 %]  [ Flanc · vulnérable · 70 %]  [ Pattes · vulnérable · 62 %] │
│         Avantage de type (× 1,25)                                       [Retour] │
│ ATTAQUER à la gorge                                                              │
│  [ Basique · 2 end · touche 43 % · 27 dégâts · blessure 40 % : saignement      ] │
│  [ Fouet épineux · 5 end · touche 43 % · 54 dégâts · saignement + plaie perforante ] │
│ AUTRES  [ Souffler : + 5 → 10 ]   [ Fuir · coup gratuit avant la fuite : jusqu'à 17 dégâts ] │
│ ─ Ton Stégosaure vise le flanc : touché (70 %). 18 dégâts. Blessure : non (40 %). │
│ ─ L'Ornitholestes vise les pattes : manqué (80 %).                                │
│ ─ Saignement : − 4 PV (Ornitholestes).                                            │
└────────────────────────────────────────────────────────────────────────────────┘
```
 
### 4.2 Mobile (portrait, 360 × 640)
 
```
┌────────────────────────────────────┐
│ Tour 3  ① Orni 85 ② Stégo 30  ☰ 🔊 │  44 px
├────────────────────────────────────┤
│ ORNITHOLESTES · sauvage · Rapide    │
│ PV ███████░░░ 63/90      [dessin]   │  130 px
│ End ■■■■■■□□□□ 6   🩸 saign. (2)    │
├────────────────────────────────────┤
│ [dessin]  TON STÉGOSAURE · Cuirassé │
│ PV █████████░ 118/130               │  120 px
│ End ■■■■■□□□□□ 5   Blessures : —    │
├────────────────────────────────────┤
│ ⚠ Griffe-éclair, gorge, dans 1 tour │  40 px
├────────────────────────────────────┤
│ [Gorge 43 %][Flanc 70 %][Pattes 62 %]│  56 px
│ Avantage × 1,25         [Retour]    │  24 px
│ [ Basique · 27 dég. · 43 % · 2 end ]│  56 px
│ [  bless. 40 % : saignement       ] │
│ [ Fouet épineux · 54 dég. · 43 %   ]│  56 px
│ [  5 end · saign. + plaie perf.   ] │
│ [ Souffler +5 ]  [ Fuir ⚠ 17 max ]  │  48 px
└────────────────────────────────────┘
```
 
Total ≈ 630 px avec les espacements. Le journal est dans le menu ☰ ; pendant la résolution, chaque ligne s'affiche par-dessus la bannière, une à la fois.
 
### 4.3 États de l'écran
 
| État | Ce qui change |
|---|---|
| `choix` | Panneau actif ; zones affichées ; attaques en attente (« Choisis une zone à viser ») |
| `zone_selectionnee` | Zone surlignée (bouton et dessin) ; aperçu des deux attaques ; bouton Retour |
| `confirmation_fuite` | Uniquement si « fuite coûteuse » : le bouton Fuir devient « Confirmer la fuite » ; tout autre toucher annule |
| `resolution` | Entrées verrouillées ; séquence d'actions et de ressenti ; un toucher accélère |
| `remplacement` | Hors prototype : choix obligatoire d'un remplaçant après K.O. |
| `fin` | Écran récapitulatif (U20) ; « Nouveau combat » / « Arrêter » |
 
---
 
## 5. Données (schéma JSON, exemple)
 
```json
{
  "ecran_combat": {
    "mobile_min_px": [360, 640],
    "ordinateur_min_px": [1024, 640],
    "cible_tactile_min_px": 48,
    "espacement_min_px": 8,
    "bouton_attaque_hauteur_px": 56,
    "journal_lignes_visibles": 3,
    "acceleration_resolution": 3,
    "duree_tour_anime_max_ms": 2500,
    "prototype": { "masquer_changer": true, "masquer_objet": true },
    "apercu": { "afficher_degats": true, "afficher_zone_signature_annoncee": true },
    "confirmation": { "attaque": "deuxieme_toucher_sur_attaque", "fuite_couteuse": "deuxieme_toucher" },
    "clic_dessin_ordinateur": true
  },
  "textes_combat": {
    "zone_a_choisir": "Choisis une zone à viser",
    "telegraphe": "L'{espece} s'apprête à : {signature}. Elle frappera au prochain tour, {zone}. Effet : {effet}.",
    "fuite_coup_gratuit": "Coup gratuit avant la fuite : jusqu'à {degats_max} dégâts",
    "fuite_couteuse": "Fuite coûteuse : tu peux être mis K.O.",
    "grise_endurance": "{cout} d'endurance requis, tu en as {endurance}",
    "grise_boiterie": "Fuite impossible : tu boites",
    "grise_rival": "Fuite impossible contre le rival",
    "grise_alpha": "Fuite impossible contre l'alpha",
    "grise_foulee": "Foulée de fuite déjà utilisée",
    "blessure_sous_seuil": "pas de blessure (moins de 20 % des PV)",
    "journal_touche": "{attaquant} vise {zone} : touché ({pct} %). {degats} dégâts.",
    "journal_manque": "{attaquant} vise {zone} : manqué ({pct} %)."
  }
}
```
 
Les drapeaux `apercu.*` et le mode de `confirmation.attaque` portent les décisions D-062 à D-064 : on les change sans toucher au code si le playtest le demande.
 
---
 
## 6. États et transitions
 
`choix` → (toucher une zone) `zone_selectionnee` → (toucher une attaque) `resolution`
`zone_selectionnee` → (Retour, ou autre zone) `choix` / `zone_selectionnee`
`choix` → (Souffler, Foulée de fuite, Fuir sans risque de K.O.) `resolution`
`choix` → (Fuir avec « fuite coûteuse ») `confirmation_fuite` → (confirmer) `resolution` / (autre toucher) `choix`
`resolution` → (K.O. avec remplaçant) `remplacement` → `choix`
`resolution` → (fin de combat, spec 2 R40 à R43) `fin` → (Nouveau combat) nouveau `choix` / (Arrêter) écran d'accueil du prototype
 
L'écran ne calcule rien : il affiche ce que renvoie le moteur pur (`resoudreTour`, spec 1 §5) et une fonction d'aperçu pure (`apercuAttaque(etat, zone, attaque) → { chance, degats, effet, cout }`), tirée des mêmes données.
 
---
 
## 7. Cas limites et situations d'échec
 
- **Endurance à 4 avec une signature annoncée par l'adversaire** : la Signature est grisée (« 5 d'endurance requis, tu en as 4 ») ; Souffler montre « + 5 → 9 ».
- **Dégâts de la basique pile à 20 % des PV max** (ton Stégosaure au flanc d'un Ornitholestes : 18 sur 90) : l'aperçu affiche « blessure 40 % : fracture » (le seuil est « au moins 20 % »).
- **Zone sélectionnée, puis l'état change** : impossible pendant le choix, rien ne bouge ; l'aperçu est recalculé au début de chaque tour.
- **Signature annoncée, puis changement de dinosaure** (hors prototype) : la bannière garde la même zone ; l'aperçu du remplaçant n'est pas modifié par l'annonce.
- **Adversaire plus rapide qui fuit** (R37) : ligne de journal « L'Ornitholestes s'enfuit », écran de fin « L'animal s'est enfui ».
- **Adversaire K.O. avant sa signature** : bannière remplacée par « Griffe-éclair annulée ».
- **Foulée de fuite sous boiterie** : disponible (R26 bis) ; la Fuite normale est grisée avec la raison.
- **Fuite coûteuse et K.O. par le coup gratuit** : le combat continue (R9) ; en prototype à 1 dinosaure, c'est une défaite ; l'écran de fin l'écrit : « Mis K.O. pendant la fuite ».
- **Écran plus petit que 360 × 640** : le panneau d'actions reste entier, les fiches se réduisent (dessins masqués) ; aucun bouton ne passe sous 48 px.
- **Rotation du téléphone pendant le choix** : la sélection en cours est conservée.
- **Double toucher rapide sur une attaque** : une seule confirmation est prise en compte.
- **Son bloqué par le navigateur** (règle de lecture automatique) : le premier toucher de l'écran débloque le son ; aucun message d'erreur.
 
---
 
## 8. Retours visuels et sonores
 
Le détail (durées, amplitudes, sons, séquence) est dans `spec_ressenti_minimal.md`. Ce que l'écran doit afficher en plus :
- Les blessures sur le dessin : trace de sang (saignement), dessin qui penche (boiterie), marque sur le flanc (fracture), plaie (plaie perforante). Icônes provisoires dans le prototype.
- La barre de PV baisse avec une « barre fantôme » qui rattrape la valeur, pour qu'on voie la perte.
- Le nombre de dégâts s'affiche au-dessus du dinosaure touché.
 
---
 
## 9. Critères d'acceptation (testables)
 
1. Étant donné ton Stégosaure adulte contre un Ornitholestes adulte, quand tu touches la zone Gorge, alors l'aperçu affiche pour la basique « 2 end · touche 43 % · 27 dégâts · blessure 40 % : saignement », et **aucune action n'est jouée**.
2. Étant donné la même situation, quand tu touches Flanc puis Gorge puis la basique, alors une seule attaque part (à la gorge), et le journal de partie enregistre `erreurs_visee = 1`.
3. Étant donné la gorge sélectionnée, quand tu touches le bouton de la signature, alors l'attaque Fouet épineux est confirmée et la résolution commence.
4. Étant donné ton Stégosaure au flanc d'un Ornitholestes (18 dégâts sur 90 PV), quand l'aperçu s'affiche, alors il indique « blessure 40 % : fracture ».
5. Étant donné une basique aux pattes, quand l'aperçu s'affiche, alors il indique « boiterie garantie », sans pourcentage de blessure.
6. Étant donné 4 d'endurance, quand le panneau s'affiche, alors la signature est grisée avec « 5 d'endurance requis, tu en as 4 ».
7. Étant donné ton dinosaure plus lent que l'adversaire, quand le panneau s'affiche, alors le bouton Fuir indique les dégâts maximaux du coup gratuit ; si ces dégâts atteignent tes PV, alors la fuite demande une confirmation.
8. Étant donné un dinosaure qui boite, quand le panneau s'affiche, alors Fuir est grisé avec « Fuite impossible : tu boites ».
9. Étant donné un Dryosaurus actif contre un animal sauvage, quand le panneau s'affiche, alors la Foulée de fuite apparaît parmi les actions (pas parmi les attaques), sans zone ni pourcentage ; après usage dans un combat, elle est grisée avec « Foulée de fuite déjà utilisée ».
10. Étant donné un Dryosaurus sur le banc, quand le panneau s'affiche, alors la Foulée de fuite n'apparaît pas.
11. Étant donné un adversaire qui annonce sa signature au tour N, quand le tour N+1 commence, alors la bannière est visible pendant tout le choix, avec le nom de la signature, **la zone visée**, son effet et « dans 1 tour ».
12. Étant donné une résolution en cours, quand tu touches l'écran, alors la séquence s'accélère (× 3) et chaque événement s'affiche quand même dans le journal.
13. Étant donné la fin d'un combat, quand l'écran de fin s'affiche, alors il montre l'issue, les tours, les dégâts infligés et subis, les attaques touchées sur tentées avec la chance moyenne affichée, et aucun nouveau combat ne démarre sans un toucher sur « Nouveau combat ».
14. Étant donné un écran de 360 × 640, quand le panneau d'actions est affiché, alors aucun bouton ne mesure moins de 48 × 48 px et aucun défilement n'est nécessaire pour atteindre une action.
15. Étant donné un écran tactile, quand on cherche une information (chance, dégâts, raison d'un grisé), alors elle est lisible sans survol.
16. Étant donné un toucher sur une zone puis la confirmation 2,4 s plus tard, quand le combat se termine, alors le journal de partie enregistre `temps_visee_s = 2,4` pour ce tour.
17. Étant donné le même état et la même graine, quand on affiche l'aperçu deux fois, alors il est identique, et il correspond aux dégâts réellement infligés si l'attaque touche.
18. Étant donné une signature annoncée « à la gorge », quand elle frappe au tour suivant, alors elle vise la gorge du dinosaure actif à ce moment-là, même si c'est un remplaçant (D-063).
 
---
 
## 10. Dépendances
 
- **Spec combat 1 (v1.3) et 2 (v1.5)** : toutes les valeurs affichées ; l'écran n'en calcule aucune. Zone de la signature annoncée : spec 2, R31 et R38 (D-063).
- **Moteur pur (P.2)** : `resoudreTour` et `apercuAttaque` ; l'aperçu doit utiliser la même fonction de dégâts que la résolution (critère 17).
- **Ressenti minimal** (`spec_ressenti_minimal.md`) : séquence de résolution.
- **Protocole de playtest (v1.4)** : champs `temps_visee_s`, `erreurs_visee`, `temps_decision_s`, `lance_par`.
- **Contenu 2.2 et 2.3** : textes définitifs, noms des signatures, voix du Doc (absente du prototype).
- **UX 3.3** : reprend cette spec pour le combat avec équipe de 3 (Changer, remplacement).
- Aucune dépendance circulaire.
 
---
 
## 11. Décisions et risques
 
**Décisions prises (9 décembre, Pierre)**
- **D-062 :** l'aperçu affiche les dégâts exacts. Risque accepté : un combat plus « calculatoire ». Levier si le playtest le montre : drapeau `apercu.afficher_degats` à `false`, remplacé par une part des PV.
- **D-063 :** la zone d'une signature annoncée est fixée à l'annonce, affichée et conservée à l'exécution. Contrôle au simulateur : écart maximal de 2,4 points sur les triangles, aucun effet sur l'alpha.
- **D-064 :** deux touchers par attaque, le second confirme.
 
**Risques**
- **R-019 (visée tactile)** : traité par U5, U6, U23 et U24 ; mesuré en P.3 (`temps_visee_s`, `erreurs_visee`).
- **Écran chargé sur mobile** : six blocs d'information dans 640 px. Levier si le playtest montre une surcharge : endurance de l'adversaire réduite à un chiffre, journal masqué.
- **Télégraphe trop lisible** (D-063) : avec une équipe de trois, le joueur peut toujours esquiver la signature annoncée en changeant de dinosaure ; à surveiller avec R-027 (alpha trop facile).
- **Souffler sans intérêt (R-026)** : le bouton affiche le gain réel ; s'il n'est jamais touché en P.3, ce n'est pas un problème d'interface.
- **Ressemblance avec la franchise de référence** : un panneau d'actions sous les fiches est une convention du genre. Ce qui nous distingue à l'écran : le choix de zone, l'aperçu chiffré, le télégraphe et les blessures sur le dessin.
 
---
 
## Revue croisée
 
- **QA :** les critères 1, 4 et 5 reprennent les chiffres du moteur (vérifiés au script) ; le critère 17 garantit que l'aperçu ne ment jamais ; le critère 18 couvre D-063. Point faible : le critère 14 dépend de la police réelle ; à tester sur un vrai téléphone, pas seulement dans un navigateur réduit.
- **Lead développeur :** l'écran est une vue sans logique de jeu ; `apercuAttaque` doit réutiliser la fonction de dégâts du moteur. Les drapeaux de D-062 à D-064 sont dans les données. Le masquage de Changer et Objet est un drapeau de prototype, pas une branche de code. Le simulateur garde désormais la zone annoncée (option `zone_annoncee_fixe`).
- **Directeur créatif :** l'aperçu chiffré assume le parti pris « pas de malchance cachée ». Le danger est un écran de tableur : les chiffres restent sur les boutons, jamais dans une grille. Le dessin et le ressenti doivent porter l'émotion.
- **Game designer systèmes :** avec D-063, le joueur peut contrer une signature par un changement de dinosaure ; c'est voulu (R32), mais cela rendra l'alpha plus facile avec une équipe de 3 (R-027).
 