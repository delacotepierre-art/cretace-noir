# Ressenti minimal du combat (game feel et son) — « Crétacé Noir » (prototype)
 
*Version 1.0 (9 décembre 2026), session P.1. Statut : **validé par Pierre le 9 décembre** (D-065). Base : fiche v2.6 (§6.6), spec combat partie 1 (v1.3, §7), partie 2 (v1.5, §7), `ux_ecran_combat.md` (v1.1). Décision liée : D-015 (ressenti dès le premier prototype). La spec complète du ressenti et la banque de sons viennent en 4.3 ; celle-ci fixe le minimum pour P.3.*
 
---
 
## 1. Objectif et moteur de plaisir servi
 
Avec des dessins provisoires, le plaisir du coup vient du **temps** (une pause à l'impact), du **mouvement** (un tremblement à la mesure du coup) et du **son**. Le joueur doit sentir la différence entre un coup qui effleure, un coup qui porte et un coup qui met à terre, sans lire le journal. Moteur servi : **« Encore un combat »** (« est-ce que ça claque quand on mord ? »).
 
Règle de studio : le ressenti suit **la part des PV retirés**, pas le nombre brut de dégâts. Un coup de 17 sur un Stégosaure de 130 PV doit sembler plus léger qu'un coup de 27 sur un Ornitholestes de 90 PV.
 
---
 
## 2. Règles (numérotées)
 
**Impact**
- **F1. Arrêt sur impact** (hit-stop) : quand une attaque touche, toute l'animation s'arrête pendant
  `durée = 80 + 40 × min(1 ; dégâts ÷ (0,5 × PV max de la cible))` ms, soit de **80 à 120 ms** (fiche §6.6). Les deux dessins restent figés ; le son d'impact part au début de l'arrêt.
- **F2. Tremblement** de l'écran de combat (zone des dessins, pas le panneau d'actions) après l'arrêt :
  `amplitude = min(12 ; 2 + 20 × dégâts ÷ PV max de la cible)` px, durée **180 ms**, décroissance linéaire jusqu'à 0. Le panneau d'actions ne tremble jamais (lisibilité).
- **F3. Nombre de dégâts** au-dessus de la cible, pendant **600 ms**, taille de **16 à 28 px** selon la part des PV retirés (même rapport que F2).
- **F4. Barre de PV** : la valeur baisse aussitôt ; une **barre fantôme** claire rattrape la nouvelle valeur en **400 ms**, pour qu'on voie la perte.
 
**Les autres événements**
- **F5. Manqué** : pas d'arrêt, pas de tremblement. La cible glisse de **12 px** en arrière puis revient (**150 ms**) ; texte « Manqué » à la place du nombre ; son « manqué ».
- **F6. Blessure** (saignement, fracture, boiterie, plaie perforante, étourdissement) : la cible clignote en **rouge sombre** pendant **100 ms**, l'icône de la blessure apparaît sur sa fiche ; son « blessure », lancé **60 ms** après le son d'impact pour qu'on entende les deux.
- **F7. K.O.** : **pause supplémentaire de 120 ms** après l'arrêt d'impact (spec 2 §7, blessure grave) ; le dessin bascule de 15° et s'efface en **400 ms** ; son « K.O. ».
- **F8. Signature** : un **zoom** de **× 1,08** sur l'attaquant pendant **250 ms** avant l'impact (fiche §6.6). Le tremblement de la signature suit F2 (pas de bonus : sa part de PV est déjà plus forte).
- **F9. Annonce adverse** (télégraphe) : le dessin de l'adversaire se tasse (hauteur × 0,96) et garde cette posture jusqu'à l'exécution ; la bannière entre en **200 ms**. Pas de son (les 4 sons sont réservés au coup, F11).
- **F10. Respiration** au repos : chaque dessin s'étire en hauteur de × 1,00 à × 1,02, période **2,4 s**, décalée d'une demi-période entre les deux camps, pour qu'ils semblent vivants.
 
**Son**
- **F11. Quatre sons provisoires** : **touche** (impact sourd de morsure), **manqué** (souffle d'air), **blessure** (craquement), **K.O.** (cri bref et chute lourde). Le saignement de fin de tour ne fait pas de son (trop fréquent).
- **F12. Lecture** : au plus **2 sons en même temps** ; le même son ne se relance pas avant **80 ms**. Volume par défaut **0,8**.
- **F13. Bouton son** visible en haut de l'écran (ordinateur et mobile) ; l'état (activé ou coupé) est gardé dans la sauvegarde locale du navigateur.
- **F14. Déblocage** : les navigateurs bloquent le son avant une action de l'utilisateur. Le premier toucher ou clic de l'écran d'accueil du prototype débloque le son ; aucun message d'erreur n'est affiché.
- **F15. Droits** : sons provisoires pris dans une banque libre sous licence CC0 (aucune attribution requise), ou enregistrés par l'équipe. La source et la licence de chaque fichier sont notées dans un fichier `sons/sources.md` (R-014 ; le studio n'est pas juriste).
 
**Séquence et durée**
- **F16. Séquence d'une attaque** : anticipation (l'attaquant recule de 8 px, **150 ms**) → zoom si signature (**250 ms**) → impact et arrêt (**80 à 120 ms**) → tremblement (**180 ms**) ; le nombre et la barre fantôme se jouent pendant le tremblement. Total : **430 à 700 ms** par attaque, plus 120 ms et 400 ms en cas de K.O.
- **F17. Un tour animé** (deux actions, effets de fin de tour à **300 ms** chacun) dure au plus **2,5 s** (`ux_ecran_combat.md`, U17). Un toucher accélère tout × 3.
 
**Accessibilité et déterminisme**
- **F18. Mouvement réduit** : si le système de l'appareil demande moins d'animations (préférence « réduire les animations »), le tremblement, le zoom et la respiration sont désactivés ; l'arrêt sur impact, le clignotement (réduit à 50 % d'opacité) et les sons sont conservés. Ce n'est pas un réglage d'intensité (D-023) : il ne change ni le ton ni la violence, seulement le mouvement.
- **F19. Aléa visuel séparé** : le tremblement peut utiliser un aléa (direction des secousses), mais **jamais le générateur à graine du combat**. Le ressenti ne doit pas changer les résultats d'un combat rejoué avec la même graine.
 
---
 
## 3. Paramètres chiffrés
 
| Paramètre | Valeur | Plage à calibrer en P.3 |
|---|---|---|
| Arrêt sur impact | 80 + 40 × min(1 ; dégâts ÷ 50 % des PV max) ms | 60–140 ms |
| Tremblement : amplitude | min(12 ; 2 + 20 × part des PV) px | plafond 8–16 px |
| Tremblement : durée | 180 ms | 120–250 ms |
| Nombre de dégâts | 600 ms, 16 à 28 px | 400–800 ms |
| Barre fantôme | 400 ms | 250–600 ms |
| Manqué : recul | 12 px, 150 ms | fixe |
| Blessure : clignotement | 100 ms, rouge sombre | 80–150 ms |
| K.O. : pause en plus | 120 ms | 80–200 ms |
| Zoom de signature | × 1,08, 250 ms | × 1,05–1,12 |
| Respiration | × 1,02, période 2,4 s | fixe |
| Sons simultanés / délai de relance | 2 / 80 ms | fixe |
| Tour animé maximal | 2,5 s | 1,5–3 s |
 
**Exemples (moteur réel, vérifiés au script le 9 décembre)**
 
| Coup | Dégâts / PV max | Arrêt | Tremblement |
|---|---|---|---|
| Ornitholestes → Stégosaure, basique à la gorge | 17 / 130 (13 %) | 90 ms | 5 px |
| Ton Stégosaure → Ornitholestes, basique au flanc | 18 / 90 (20 %) | 96 ms | 6 px |
| Ton Stégosaure → Ornitholestes, basique à la gorge | 27 / 90 (30 %) | 104 ms | 8 px |
| Ton Stégosaure → Ornitholestes, signature à la gorge | 54 / 90 (60 %) | 120 ms | 12 px (plafond) |
 
Les arrondis se font à la milliseconde et au pixel les plus proches.
 
---
 
## 4. Données (schéma JSON, exemple)
 
```json
{
  "ressenti": {
    "arret_impact": { "base_ms": 80, "bonus_ms": 40, "part_pv_pleine": 0.5 },
    "tremblement": { "base_px": 2, "facteur_px": 20, "plafond_px": 12, "duree_ms": 180, "aleatoire": "visuel_separe" },
    "nombre_degats": { "duree_ms": 600, "taille_min_px": 16, "taille_max_px": 28 },
    "barre_fantome_ms": 400,
    "manque": { "recul_px": 12, "duree_ms": 150 },
    "blessure": { "clignotement_ms": 100, "couleur": "#5a0f0f", "decalage_son_ms": 60 },
    "ko": { "pause_ms": 120, "bascule_deg": 15, "effacement_ms": 400 },
    "signature": { "zoom": 1.08, "zoom_ms": 250 },
    "annonce": { "tassement": 0.96, "banniere_ms": 200 },
    "respiration": { "amplitude": 0.02, "periode_ms": 2400 },
    "anticipation": { "recul_px": 8, "duree_ms": 150 },
    "effet_fin_tour_ms": 300,
    "tour_anime_max_ms": 2500,
    "acceleration": 3,
    "mouvement_reduit": { "tremblement": false, "zoom": false, "respiration": false, "clignotement_opacite": 0.5 }
  },
  "sons": {
    "touche": "sons/touche.mp3",
    "manque": "sons/manque.mp3",
    "blessure": "sons/blessure.mp3",
    "ko": "sons/ko.mp3",
    "volume": 0.8, "max_simultanes": 2, "delai_relance_ms": 80
  }
}
```
 
Format MP3, lu par tous les navigateurs visés. Aucune valeur de ressenti n'est écrite dans le code.
 
---
 
## 5. États et transitions
 
Le ressenti ne crée pas d'état de jeu. Il lit la liste d'événements renvoyée par le moteur (`resoudreTour → evenements[]`, spec 1 §5) et joue une animation par événement, dans l'ordre : `annonce`, `attaque_touche`, `attaque_manque`, `blessure`, `ko`, `fuite`, `effet_fin_tour`. Une file d'animation verrouille les entrées (`ux_ecran_combat.md`, état `resolution`) et se vide en accéléré si le joueur touche l'écran.
 
---
 
## 6. Cas limites et situations d'échec
 
- **Coup à 1 dégât** : arrêt 80 ms, tremblement 2 px ; il se sent quand même.
- **Coup qui dépasse les PV restants** : le calcul utilise les dégâts infligés réellement (PV restants), pas les dégâts théoriques, pour ne pas surjouer un coup de grâce sur une bête à 3 PV. Le K.O. ajoute son propre ressenti (F7).
- **Blessure sans dégâts** (plaie perforante sur une signature à faibles dégâts, étourdissement) : clignotement et son « blessure » quand même.
- **Plusieurs événements au même instant** (impact, blessure, K.O.) : ils s'enchaînent dans cet ordre, jamais en même temps.
- **Accélération pendant un K.O.** : la pause de 120 ms est divisée comme le reste ; le son « K.O. » est joué en entier.
- **Son coupé ou bloqué** : toutes les animations restent ; aucun événement ne dépend du son.
- **Onglet en arrière-plan** : la file d'animation est mise en pause et reprend au retour, sans sauter d'événement.
 
---
 
## 7. Retours visuels et sonores
 
Cette spec est elle-même le retour visuel et sonore du combat. L'écran (`ux_ecran_combat.md`) fixe ce qui est affiché ; cette spec fixe comment ça bouge et comment ça sonne.
 
---
 
## 8. Critères d'acceptation (testables)
 
1. Étant donné ton Stégosaure qui touche un Ornitholestes adulte à la gorge pour 27 dégâts, quand l'impact est joué, alors l'arrêt dure **104 ms** (à une image près, 16 ms) et le tremblement atteint **8 px**.
2. Étant donné une signature qui inflige 54 dégâts à un Ornitholestes, quand l'impact est joué, alors l'arrêt dure **120 ms**, le tremblement **12 px**, et un zoom de × 1,08 précède l'impact.
3. Étant donné un Ornitholestes qui touche un Stégosaure à la gorge pour 17 dégâts, quand l'impact est joué, alors l'arrêt dure **90 ms** et le tremblement **5 px**.
4. Étant donné une attaque manquée, quand elle est jouée, alors il n'y a ni arrêt ni tremblement, la cible recule de 12 px, « Manqué » s'affiche et le son « manqué » part.
5. Étant donné une attaque qui touche et blesse, quand elle est jouée, alors le son « touche » puis, 60 ms plus tard, le son « blessure » sont joués, et l'icône de blessure apparaît sur la fiche.
6. Étant donné un coup qui met K.O., quand il est joué, alors une pause de 120 ms s'ajoute à l'arrêt, le dessin bascule et s'efface en 400 ms, et le son « K.O. » part.
7. Étant donné un appareil réglé sur « réduire les animations », quand un coup est joué, alors il n'y a ni tremblement, ni zoom, ni respiration, mais l'arrêt sur impact et les sons sont conservés.
8. Étant donné le son coupé par le bouton, quand on recharge la page, alors le son reste coupé.
9. Étant donné un tour sans accélération, quand il est joué, alors sa séquence dure au plus 2,5 s ; avec un toucher, au plus 0,9 s.
10. Étant donné un combat rejoué avec la même graine et les mêmes actions, quand on compare les résultats, alors ils sont identiques, avec ou sans animation (le ressenti ne touche pas au générateur du combat).
11. Étant donné le dossier `sons/`, quand on le contrôle, alors chacun des 4 sons a une source et une licence notées dans `sons/sources.md`.
 
---
 
## 9. Dépendances
 
- **Moteur pur (P.2)** : la liste `evenements[]` doit contenir les dégâts réellement infligés, les PV max de la cible, le type d'attaque (basique ou signature) et les blessures appliquées.
- **Écran de combat** (`ux_ecran_combat.md`) : état `resolution`, accélération, bouton son.
- **Direction artistique (4.1)** : la couleur du clignotement et le style des icônes de blessure sont provisoires.
- **Ressenti complet et banque de sons (4.3)** : étend cette spec (cris par espèce, musique, sons de signature, retour haptique).
- Aucune dépendance circulaire.
 
---
 
## 10. Hors du prototype (après P.3 ou en 4.3)
 
- **Vibration du téléphone** : l'API Vibration n'est pas prise en charge par Safari sur iPhone (à vérifier en 4.3) ; la proposer sur une moitié des téléphones fausserait le playtest. Reportée en 4.3.
- Particules (poussière, sang en éclaboussures), musique, cris propres à chaque espèce, son de télégraphe, sons de signature distincts : 4.3.
- Le son « coup très efficace » prévu par la spec 1 (§7) est **retiré** du minimum : il correspond au plafond × 2,0, qui ne se déclenche jamais dans le roster actuel (D-044).
 
---
 
## 11. Risques et questions ouvertes
 
- **Sons provisoires médiocres** : un mauvais son fait plus de mal que pas de son. Si les 4 sons ne conviennent pas, le prototype part en P.3 avec le son coupé par défaut, et le bilan le note.
- **Trop de mouvement sur mobile** : 12 px sur un écran de 360 px, c'est 3 % de la largeur. À observer en P.3 ; levier : plafond à 8 px sur mobile.
- **Durées des tours** : 2,5 s par tour sur 10 tours, c'est 25 s d'animation par combat : compatible avec 2 à 4 minutes, mais à mesurer (`temps_decision_s`, protocole v1.4).
- **Ton** : le cri du K.O. ne doit pas être une plainte prolongée (D-023, pas de réglage d'intensité ; R-007). Cri bref, puis chute.
 
---
 
## Revue croisée
 
- **Designer du ressenti :** la formule à la part des PV évite qu'un Stégosaure encaisse « fort » à chaque coup alors qu'il ne perd presque rien. Le minimum tient en 4 sons et 6 effets ; c'est assez pour sentir la différence entre 13 % et 60 % des PV, à confirmer en playtest.
- **Lead développeur :** tout passe par une file d'animation qui lit `evenements[]` ; aucune animation n'agit sur l'état du jeu (F19). Les valeurs sont dans `ressenti.json`. Test automatique possible sur les durées calculées (critères 1 à 3), pas sur le rendu.
- **QA :** les critères 1 à 3 reprennent les dégâts du moteur ; le critère 10 protège le déterminisme. À tester sur un vrai téléphone : la précision d'une pause de 80 ms dépend de la fréquence d'affichage (une image = 16 ms à 60 Hz).
- **Directeur artistique :** le clignotement rouge et la bascule au K.O. doivent rester stylisés (fiche §2) ; pas de sang qui gicle dans le prototype.
 