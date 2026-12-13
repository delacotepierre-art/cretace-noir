# Équilibrage du combat — « Crétacé Noir » (POC)

*Version 1.2 (7 décembre 2026). Changements de la v1.2 : Q4 = option B (D-059) et Q5 = signature de l'Allosaurus à 7 (D-060) ; réconciliation des chiffres du Dryosaurus (9 quater bis) et mesure « joueur réaliste » validée (9 quater ter) ; critères 4, 11 et 13 alignés ; réserve sur les mesures de fuite de la v1.1 ; section 15 complétée. Les sections 9 à 9 quinquies gardent leur texte d'origine, avec leurs chiffres de l'époque. La v1.1 (6 décembre 2026) : la v1.0 a été validée par Pierre le 5 décembre (Q1 = B, Q2 = A, Q3 = quatrième espèce conservée). Changements de la v1.1 : section 9 ter mise à jour (signature de fuite, D-056), nouvelles sections 9 quater (mesure de la signature de fuite, R-029) et 9 quinquies (contrôle R-031 : signature de l'Allosaurus à 7, **décision attendue**), sections 6.4, 7, 12, 14 et 15 complétées. Base : spec combat partie 1 (v1.1), partie 2 (v1.3), `contenu_combat_especes.md` (v1.1), fiche v2.5. Simulateur : `outils/simulateur_combat_1-4.py`. Moteur de plaisir servi : « Encore un combat ».*

---

## 1. En bref

- **Les règles actuelles échouent sur trois cibles : triangle, zones, durées.** Le triangle est trop fort (81 à 93 % de victoires pour l'avantage de type, cible 60 à 75 %), la gorge est choisie 70 % du temps, les pattes 0 %, les combats de l'Ornitholestes durent 3 tours et le duel Diplodocus–Diplodocus 16.
- **Le réglage proposé « 1.4-A » règle le triangle et les zones** : triangle 70 / 75 / 76 %, gorge 43 %, flanc 39 %, pattes 18 %, signature 31 % des attaques, jeu adaptatif nettement meilleur que toute stratégie fixe (54 % contre 33 % au mieux). **Les durées restent hors cible pour 4 paires sur 9** : plus de combat en 3 tours, mais le miroir de l'Ornitholestes dure 4 tours et les duels de « tanks » 11 à 12 (cible 5 à 10).
- **Il touche 12 valeurs**, dont 5 hors des plages prévues : triangle 1,25 / 0,80, pattes × 0,8, boiterie renforcée, Ornitholestes et Diplodocus rééquilibrés.
- **Trois alertes de 1.3 traitées.** R-024 : signature de l'Allosaurus à 8 (71 dégâts sur 90 PV, plus de K.O. en un coup). R-023 : la gorge reste la bonne réponse contre le Stégosaure (74 à 80 % des choix) mais plus au global ; on l'assume comme faiblesse lisible. Durée Stégosaure–Diplodocus : 11 tours (contre 20 estimés en 1.1).
- **Quatre découvertes :** une contradiction dans le télégraphe (Q1), une phrase fausse dans R23, la fuite des animaux sauvages qui empêchait de capturer (jusqu'à 73 % de fuites), et « Souffler » jamais utile (0 % des actions).

---

## 2. Méthode

**Simulateur.** Script Python qui applique R1 à R45, AL1 à AL3 et les données de 1.3. Il est vérifié sur les 9 exemples chiffrés des specs (dégâts et chances de toucher identiques), sur le déterminisme (même graine, même résultat) et sur le critère 14 de la spec 1.1 (chance 42,9 %, fréquence mesurée 43,3 % sur 10 000 tirages).

**Politiques simulées**

| Politique | Description |
|---|---|
| Adversaire (R35–R38) | Signature annoncée gardée ; souffle sous 2 d'endurance ; fuit s'il est sauvage, sous 15 % et plus rapide ; sinon choisit zone et attaque qui maximisent « dégâts espérés + valeur de la blessure probable » |
| Joueur « glouton » | Même calcul que l'adversaire, signature immédiate (pas de télégraphe pour le joueur), change de dinosaure si une signature annoncée est mortelle ou retire plus de 50 % des PV |
| Stratégies fixes | « Toujours gorge », « toujours flanc », « toujours pattes » (signature dès que possible), « au hasard » : servent à détecter une stratégie dominante |

**Deux mesures distinctes**
1. **Équilibre des espèces (symétrique)** : les deux camps suivent la politique de l'adversaire, résultats moyennés dans les deux sens (le joueur agit en premier à égalité d'Agilité, ce qui fausserait les paires miroirs). C'est la mesure des cibles « 60 à 75 % » et « durée ».
2. **Expérience du joueur** : joueur glouton contre un animal sauvage.

**Volume.** 2 000 à 4 000 combats par paire (marge d'environ ± 1,5 point), plus une recherche sur 500 combinaisons de réglages. Chaque changement retenu a été testé seul (retirer une valeur et mesurer la perte).

**Limites (à dire franchement).** L'adversaire et le joueur simulés calculent un coup d'avance, pas plus. Un humain jouera mieux ou moins bien, et surtout différemment (attachement, peur de perdre son dinosaure). La valeur donnée aux blessures dans le calcul de l'adversaire est une estimation (section 10). Les chiffres valident la structure ; le playtest P.3 valide le plaisir.

---

## 3. État actuel (règles de 1.1 à 1.3)

Télégraphe lu comme en Q1, option B (voir section 8). Adultes, mesure symétrique.

| Cible (plan, 1.4) | Mesure | Verdict |
|---|---|---|
| 60–75 % de victoires avec l'avantage de type | Rapide > Colosse 81 %, Colosse > Cuirassé 85 %, Cuirassé > Rapide **93 %** | Échec |
| Médiane de 5 à 10 tours par paire | 3 tours pour trois paires de l'Ornitholestes, **16** pour Diplodocus–Diplodocus ; 5 paires sur 9 dans la cible | Échec |
| Aucune zone à plus de 60 % | Gorge **70 %**, flanc 30 %, pattes **0 %** | Échec |
| Pas de stratégie dominante | « Toujours gorge » gagne 50 %, le jeu adaptatif 61 % : écart faible ; « toujours pattes » 14 % | Limite |
| Aucun coup basique au-dessus de 70 % des PV max | Maximum 49 % | Réussi |

Juvéniles : même profil (triangle 73 / 96 / 96 %, pattes 0 %).

**Joueur contre animal sauvage :** avec l'avantage de type, le joueur gagne 90 à 96 % ; avec le désavantage, 15 à 32 %. Le Diplodocus contre un Stégosaure ne gagne que 46 % : **43 % des Stégosaures fuient** à 15 % de PV parce qu'ils sont plus rapides.

**Allosaurus (alpha) :** trio d'adultes 82 %, trio de juvéniles 30 %, un Ornitholestes seul 21 %.

---

## 4. Diagnostic

| # | Problème | Cause |
|---|---|---|
| 1 | Triangle trop décisif | L'écart entre avantage (× 1,5) et désavantage (× 0,67) est de × 2,24 ; il s'ajoute aux profils de stats (le Stégosaure encaisse ce que l'Ornitholestes n'esquive pas assez) |
| 2 | Gorge dominante | Les trois espèces capturables ont une gorge vulnérable ; la gorge cumule × 1,5, saignement et Carapace réduite. Le cas du Stégosaure (R-023) n'est que le plus visible |
| 3 | Pattes inutiles | Valeur moyenne 0,48 contre 0,90 ; la boiterie (Agilité × 0,75) ne change presque rien, sauf contre l'Ornitholestes |
| 4 | Durées extrêmes | Ornitholestes à 70 PV, abattu en 2 signatures ; Diplodocus à 180 PV et Force 30, qui ne finit pas ses combats |
| 5 | Fuite contre capture | Un animal sauvage plus rapide fuit à 15 % (R37), or la capture exige la victoire (R45) : un joueur lent ne peut pas capturer une espèce plus rapide |

---

## 5. Réglage proposé « 1.4-A »

| # | Valeur | Actuelle | Proposée | Dans la plage prévue ? | Effet mesuré (en la retirant seule) |
|---|---|---|---|---|---|
| 1 | Télégraphe de l'adversaire | Ambigu | **Annonce en même temps qu'une action normale** ; signature au tour suivant (Q1) | Clarification | Sans elle : adversaire passif un tour sur deux, combats plus longs, signature à 100 % |
| 2 | Avantage / désavantage de type | 1,5 / 0,67 | **1,25 / 0,80** | **Non** (1,4–1,6) | Triangle 92 / 92 / 85 % |
| 3 | Puissance basique | 6 | **5** | Oui (5–7) | Triangle 64 / 75 / 76 % |
| 4 | Précision de la gorge | 60 % | **55 %** | Oui (55–65) | Gorge choisie 60 % (limite) |
| 5 | Carapace d'une zone vulnérable | × 0,75 | **× 0,85** | Oui (0,6–0,9) | Colosse > Cuirassé 78 % |
| 6 | Saignement | 5 % × 3 tours | **4 % × 3 tours** | Oui (3–7 %) | Colosse > Cuirassé 81 % |
| 7 | Multiplicateur de zone des pattes | × 0,6 | **× 0,8** | **Non** (fixe) | Cuirassé > Rapide 76 %, durées + 1 tour |
| 8 | Boiterie | Agilité × 0,75, tirage comme les autres zones | **Garantie dès que les pattes sont touchées** (sans seuil ni tirage), Agilité × 0,75, **régénération d'endurance − 1**, **empêche la fuite** | **Non** (règle nouvelle) | Pattes 0 %, fuites jusqu'à 73 % |
| 9 | Ornitholestes (Vig. / For. / Agi. / Car.) | 35 / 45 / 95 / 25 | **45 / 45 / 85 / 25** (PV 90) | **Non** (données 1.3) | Rapide > Colosse 53 % |
| 10 | Diplodocus | 90 / 30 / 20 / 60 | **80 / 40 / 20 / 60** (PV 160) | **Non** (données 1.3) | Rapide > Colosse 87 %, Diplodocus–Diplodocus 19 tours |
| 11 | Signature de l'Allosaurus | Puissance 10 | **8** | Oui (8–12) | R-024 : 89 dégâts sur 90 PV, le saignement profond achève |
| 12 | Plafond d'esquive | 30 % | **30 % (inchangé)** | — | Testé à 35 % : aucun effet |

*Colonne « effet » : mesurée en retirant la valeur seule d'une variante voisine du réglage (qui avait aussi un Stégosaure à 65 / 35 / 35 / 65, écarté ensuite car son apport était faible) ; précision d'environ ± 3 points.*

**Budgets :** Ornitholestes 45 + 45 + 85 + 25 = 200 ; Diplodocus 80 + 40 + 20 + 60 = 200. Conformes (D-013).

**Inchangé :** régénération 3, Souffler + 5, coûts 2 et 5, signature 10 pour les capturables, seuil de blessure à 20 % et tirage à 40 % pour la gorge et le flanc (D-046), plafond × 2,0, esquive 0,4 % par point, fuite à 15 %, frénésie, zones des espèces (D-049), Stégosaure et Allosaurus (stats).

**Réalisme.** Un Ornitholestes un peu plus robuste et un peu moins vif reste de loin le plus agile ; un Diplodocus de 12 à 15 tonnes qui frappe plus fort est plus crédible qu'à Force 30. Une bête qui boite ne peut pas distancer un poursuivant : la règle 8 est cohérente avec Big Al (orteil infecté qui gênait sa marche).

---

## 6. Résultats du réglage 1.4-A

### 6.1 Équilibre des espèces (symétrique, 4 000 combats par paire)

| Mesure | Adultes | Juvéniles |
|---|---|---|
| Rapide > Colosse | **70 %** | 60 % |
| Colosse > Cuirassé | **75 %** | 75 % |
| Cuirassé > Rapide | **76 %** | 83 % |
| Zones gorge / flanc / pattes | **43 / 39 / 18 %** | 45 / 34 / 21 % |
| Part des signatures | 31 % | 36 % |
| Part de « Souffler » | 0 % | 0 % |

**Durée médiane (10e – 90e centile), adultes**

| | Ornitholestes | Stégosaure | Diplodocus |
|---|---|---|---|
| **Ornitholestes** | 4 (4–6) | 6 (4–8) | 6 (4–8) |
| **Stégosaure** | 6 (4–8) | 8 (5–13) | 11 (8–16) |
| **Diplodocus** | 6 (4–8) | 11 (8–16) | 12 (11–14) |

5 paires sur 9 dans la cible, comme aujourd'hui, mais les extrêmes se resserrent : de 3 et 16 tours à 4 et 12. Hors cible : le miroir de l'Ornitholestes (4) et les duels de tanks (11–12). Les leviers essayés (Diplodocus 75 / 45, régénération 2) raccourcissent d'un tour mais cassent le triangle (79–80 %).

### 6.2 Joueur contre animal sauvage (3 000 combats par paire)

Victoire / défaite / fuite de l'animal.

| Joueur → animal | Adultes | Juvéniles |
|---|---|---|
| Ornitholestes → Diplodocus (avantage) | 78 / 22 / 0 % | 75 / 25 / 0 % |
| Stégosaure → Ornitholestes (avantage) | 75 / 25 / 0 % | 84 / 16 / 0 % |
| Diplodocus → Stégosaure (avantage) | 74 / 26 / 0 % | 76 / 24 / 0 % |
| Ornitholestes → Stégosaure (désavantage) | 34 / 66 / 0 % | 27 / 73 / 0 % |
| Stégosaure → Diplodocus (désavantage) | 29 / 71 / 0 % | 27 / 73 / 0 % |
| Diplodocus → Ornitholestes (désavantage) | 25 / 68 / 7 % | 31 / 59 / 10 % |
| Miroirs | 45 à 64 % | 46 à 78 % |

Un combat désavantagé se gagne une fois sur trois ou quatre : il reste tentant. Les fuites tombent de 73 % au plus à 10 % au plus.

### 6.3 Stratégie dominante (joueur, 9 paires adultes)

| Politique | Victoires moyennes (actuel) | Victoires moyennes (1.4-A) |
|---|---|---|
| Jeu adaptatif (glouton) | 61 % | **54 %** |
| Toujours gorge | 50 % | 33 % |
| Toujours flanc | 49 % | 27 % |
| Toujours pattes | 14 % | 23 % |
| Au hasard | 42 % | 41 % |
| Paires où le jeu adaptatif est le meilleur | 5 sur 9 | **8 sur 9** |

Avec 1.4-A, réfléchir rapporte 21 points de plus que la meilleure habitude, contre 11 aujourd'hui. Aucune zone n'est une réponse universelle.

### 6.4 Coups extrêmes (adultes, toutes paires)

- Coup basique le plus fort : 33 % des PV max (Allosaurus). Critère 13 de la spec 1.1 (≤ 70 %) : réussi.
- Signature la plus forte : Allosaurus sur Ornitholestes, 71 sur 90 PV (79 %). **Aucune signature ne met un adulte à PV pleins K.O.** (critère proposé en 1.3) : réussi avec trois capturables. **Avec le Dryosaurus (1.4 bis), il échoue** : 71 dégâts sur 70 PV (R-031, section 9 quinquies).
- Gorge contre le Stégosaure : 74 à 80 % des choix des attaquants. C'est sa faiblesse, enseignée par le Dex ; au global la gorge ne domine plus (43 %).

### 6.5 Allosaurus (alpha, 2 000 combats par équipe, signature 8)

| Équipe du joueur | Actuel | 1.4-A |
|---|---|---|
| Ornitholestes seul | 21 % | 39 % |
| Stégosaure ou Diplodocus seul | 0–1 % | 0 % |
| Ornitholestes + Stégosaure | 58 % | **53 %** |
| Ornitholestes + Diplodocus | 73 % | 84 % |
| Stégosaure + Diplodocus | 6 % | 17 % |
| Trio d'adultes | 82 % | **96 %** |
| Trio : 1 adulte, 2 juvéniles | 28 % | **43 %** |
| Trio de juvéniles | 30 % | 14 % |

Lecture : **sans Rapide, l'alpha est presque imbattable** (c'est voulu : Rapide > Colosse, et viser ses pattes). **Avec un trio d'adultes, il est trop facile.** La cible « 40 à 60 % au premier essai » n'a de sens que pour une équipe de référence. Proposition : l'équipe de référence est **un trio avec 1 ou 2 adultes, dont un Rapide** (43 à 53 %), et la croissance (1.7) doit faire arriver le joueur à l'alpha dans cet état. Le Doc doit suggérer d'emmener un Rapide (contenu 2.4).

---

## 7. Cibles : bilan

| Cible | Actuel | 1.4-A |
|---|---|---|
| Triangle 60–75 % (adultes) | 81 / 85 / 93 % | 70 / 75 / 76 % (une valeur à + 1 point) |
| Médiane 5–10 tours | 5 paires sur 9, extrêmes 3 et 16 | 5 sur 9, extrêmes 4 et 12 |
| Aucune zone > 60 % ; pattes ≥ 10 % | 70 % / 0 % | 43 % / 18 % |
| Jeu adaptatif meilleur que toute stratégie fixe | 5 paires sur 9 | 8 sur 9 |
| Alpha 40–60 % au premier essai | 28–82 % selon l'équipe | 43–53 % pour l'équipe de référence ; 96 % avec 3 adultes |
| Aucune signature ne tue un adulte à PV pleins | Non (Allosaurus → Ornitholestes) | Oui avec trois capturables ; **non avec le Dryosaurus** (71 sur 70) ; oui si la signature de l'Allosaurus passe à 7 (9 quinquies) |

---

## 8. Ambiguïtés et erreurs trouvées dans les specs

| # | Où | Constat | Proposition |
|---|---|---|---|
| A1 | Spec 1.2, R31 à R34 | On ne sait pas si l'annonce **occupe** le tour de l'adversaire (option A) ou **s'ajoute** à son action (option B). R33 (« endurance perdue ») suppose une dépense à l'annonce, R34 une dépense à l'exécution | **Q1.** Option B ; l'endurance se dépense à l'exécution ; R33 devient « annulée, aucune endurance dépensée » |
| A2 | Spec 1.2, R23 | « Le joueur ne peut pas utiliser deux fois de suite une signature » est faux : 10 → 5 + 3 = 8 → 3 + 3 = 6 → 1 + 3 = 4. Trois signatures de suite passent depuis une endurance pleine | Corriger : « au plus trois signatures de suite depuis une endurance pleine, puis il faut alterner » |
| A3 | Spec 1.2, R31 | Rien ne dit si les signatures **du joueur** sont annoncées | Préciser : non. Le joueur frappe tout de suite ; l'avantage est volontaire (le joueur lit l'animal, l'animal ne lit pas le joueur) |
| A4 | Plan, cible 1.4 | « 60–75 % » et « aucune action à plus de 60 % » ne disent pas comment mesurer | Mesure symétrique moyennée dans les deux sens ; « zone » plutôt qu'« action » ; ajouter « pattes ≥ 10 % » et « jeu adaptatif meilleur que toute stratégie fixe » |
| A5 | Spec 1.2, R37 et R45 | Un animal plus rapide fuit à 15 %, et la capture exige la victoire : un joueur lent ne capture jamais une espèce rapide | Réglé par la boiterie qui empêche la fuite (règle 8) |
| A6 | Spec 1.2, R36 | « Souffler » n'est jamais choisi : la régénération (3) couvre toujours la basique (2) | Laisser en l'état pour le prototype et observer en P.3 (levier : régénération 2, qui casse aujourd'hui le triangle). Voir R-026 |
| A7 | Plan, ambiguïté 8 | Juvéniles contre le rival et l'alpha | Rival : le joueur gagne 27 à 31 % au premier essai avec un juvénile désavantagé (retentable). Alpha : équipe de référence (6.5). À trancher en 1.7 et 2.4 |

---

## 9. Décisions (tranchées par Pierre le 5 décembre 2026)

**Décidé :** Q1 = B (télégraphe : annonce avec action normale, signature au tour suivant). Q2 = A (réglage 1.4-A complet). Q3 : **la quatrième espèce est conservée** ; Pierre prévoit d'élargir le nombre d'espèces après le POC. Le choix de l'espèce et son intégration au POC restent à trancher (voir section 9 bis).

**Historique des options (pour mémoire)**

**Q1. Télégraphe de l'adversaire.**
- A. L'annonce est son action du tour : il ne fait rien d'autre. Combats plus longs, adversaire passif un tour sur deux, signature choisie dès qu'elle est possible.
- **B (recommandée).** Il annonce en attaquant normalement ; la signature frappe au tour suivant. L'adversaire garde la pression, le joueur garde un tour pour réagir.

**Q2. Réglage 1.4-A.**
- **A (recommandée).** Adopter les 12 valeurs de la section 5, y compris les 5 hors plage (triangle 1,25 / 0,80, pattes × 0,8, boiterie renforcée, Ornitholestes et Diplodocus).
- B. N'adopter que les valeurs dans les plages prévues (règles 1, 3 à 6 et 11). Résultat mesuré : triangle 85 / 91 / 88 %, pattes 0 %, Diplodocus–Diplodocus 19 tours ; les cibles ne sont pas atteintes.
- C. Option A sans toucher aux stats des espèces (règles 9 et 10 retirées, données 1.3 intactes). Résultat mesuré : triangle 67 / 74 / 77 % (bon), gorge 53 %, pattes 16 %, mais Diplodocus–Diplodocus **20 tours** et Stégosaure–Diplodocus 12. **Alternative crédible** si tu préfères ne pas rouvrir les données validées ce matin ; on la paie en durée.

**Q3. Quatrième espèce (D-025).**
- **Non (recommandé).** Le triangle tient à 70–76 % avec trois espèces ; une quatrième ajouterait une fiche, des sprites et une passe d'équilibrage sans problème à résoudre.
- Oui, un deuxième Rapide : utile seulement si le playtest montre que l'Ornitholestes est indispensable contre l'alpha au point d'être frustrant.

**Décisions provisoires (par défaut si tu ne dis rien) :** équipe de référence de l'alpha (trio avec 1 ou 2 adultes dont un Rapide, à verrouiller en 1.7) ; durée des duels de tanks acceptée à 12 tours au plus, à observer en P.3.

---

## 9 bis. Quatrième espèce : points à trancher

La recommandation « non » est remplacée par la décision de Pierre. Conséquences : une fiche de contenu, des données (budget 200 ou 260), des sprites et une passe d'équilibrage. Le triangle doit rester à 60 à 75 % avec quatre espèces : à vérifier en simulation avant la porte de 1.4.

- **Rôle à privilégier :** un Rapide, pour que l'équipe de référence contre l'alpha puisse en contenir un (section 6.5).
- **Espèce du Morrison à vérifier sur le web** (à faire à l'étape 1.3 bis ou 1.5) : Dryosaurus (petit ornithopode, Rapide plausible) ou Camptosaurus.
- **Question ouverte :** l'espèce est-elle jouable dans le POC (capturable, avec sa signature) ou seulement présente dans le Dex ? Pierre tranchera.

## 9 ter. Quatrième espèce : Dryosaurus (1.4 bis)

**Décisions de Pierre :** Dryosaurus retenu ; **jouable et capturable dans le POC** ; triangle à 52 % accepté (option A, D-055) ; signature remplacée par la **fuite améliorée** (D-056). **Attention : le tableau ci-dessous a été mesuré avec l'ancienne signature (dégâts). Avec la signature de fuite, le Dryosaurus tombe à 31 % contre le Diplodocus (section 9 quater).**

**Faits (recherche web du 5 décembre 2026, à vérifier en 1.3 bis) :** Dryosaurus altus est un ornithopode herbivore du Jurassique supérieur (Morrison, Tithonien). Aucun adulte complet n'est connu : la taille adulte reste inconnue. Estimations courantes : environ 3 à 4 m de long et 90 kg ; certaines sources donnent jusqu'à 100 kg. Il marchait sur deux pattes, avec de longues pattes arrière et des bras courts. Son régime était une végétation basse. Des nids et des juvéniles sont attestés. **Aucune attaque ni trace de combat connue** : la signature ci-dessous est donc un choix de jeu, pas une trace fossile.

**Stats proposées (budget Rapide 200) :** Vigueur 35, Force 45, Agilité 95, Carapace 25 (PV max 70). Zones : gorge vulnérable, flanc et pattes normaux. Signature « Foulée de fuite » : *dans les essais du tableau*, puissance 10, bonus de précision +10, effet blessure de zone. **Remplacée par D-056** : fuite assurée, sans dégâts (section 9 quater).

| Essai | Dryosaurus | Triangle Rapide > Colosse (Dryo > Diplo) | Dryo > Orni | Dryo > Allo | Alpha, équipe Dryo + Stégosaure + Orni |
|---|---|---|---|---|---|
| 40 / 35 / 95 / 30 | 40/35/95/30 | 45 % | 36 % | 7 % | — |
| **35 / 45 / 95 / 25** (proposé) | 35/45/95/25 | **52 %** | 61 % | 14 % | 96 % |
| 30 / 50 / 95 / 25 | 30/50/95/25 | 37 % | 33 % | 15 % | 95 % |
| 35 / 45 / 95 / 25 avec Diplodocus 75 / 45 | idem | 45 % | 61 % | — | — |

**Constat :** un Rapide à faible Force n'arrive pas à entamer les 160 PV du Diplodocus ; à Force plus haute, il devient fragile et perd contre l'Ornitholestes. Le triangle Rapide > Colosse n'atteint donc pas 60 % pour Dryosaurus (52 %). Pris comme type entier (moyenne des deux Rapides : (69 + 52) / 2 ≈ 60 %), il tient à la limite basse. **À décider par Pierre :** accepter 52 % pour Dryosaurus, ou revoir le Diplodocus (tous les essais ont montré que baisser ses PV ne suffit pas).

**Réserves :** la signature est sans fondement fossile ; la forme du Dryosaurus (gracile, herbivore) justifie la Vitesse mais pas une Force élevée ; l'Ornitholestes et le Dryosaurus sont désormais deux Rapides proches, ce qui réduit la variété du roster.

## 9 quater. Signature de fuite (D-056) : mesures du 6 décembre

**Règle simulée :** coût 5, fuite assurée, sans attaque gratuite, impossible contre le rival et l'alpha. Le joueur simulé l'utilise contre un animal sauvage dès que son Dryosaurus passe sous 30 % de ses PV max (seuil de comportement, pas une règle de jeu). Joueur « glouton », 3 000 combats par paire, adultes.

> **Tableau retiré le 7 décembre 2026.** Les chiffres de la v1.1 (87 %, 9 %, 52 % de fuites) mesuraient une version où la fuite était une signature, supprimée par D-059. Ils ne se reproduisent pas. Mesures valables : section 9 quater bis (fuite sous 30 %) et section 9 quater ter (joueur réaliste).

**Lecture (R-029, reformulée le 7 décembre) :** la fuite n'a d'effet mesurable que contre le Diplodocus. Le joueur réaliste fuit dans 25,6 % des combats et gagne 62,1 % des combats contre lui. Contre le Stégosaure et l'Ornitholestes, elle n'est pratiquement jamais utilisée. La limite « une fois par combat » ne change rien à ces chiffres (la fuite termine le combat). **Elle reste donc une règle de garde-fou, pas un levier d'équilibrage.**

**Découverte, plus grave (R-030) : sans signature de dégâts, le Dryosaurus n'a que son attaque basique.** Mesure symétrique (2 × 3 000 combats par paire) :

| Dryosaurus contre | Avec l'ancienne signature (dégâts) | Avec la signature de fuite | Cible |
|---|---|---|---|
| Diplodocus (avantage de type) | 53 % | **31 %** | 60 à 75 % |
| Stégosaure (désavantage) | 20 % | **4 %** | 25 à 40 % |
| Ornitholestes (miroir de type) | 61 % | 55 % | 40 à 60 % |

Le 52 % accepté par Pierre en D-055 a été mesuré **avant** D-056. Avec la fuite, le Dryosaurus devient le plus faible combattant du POC, et il perd son avantage de type. Ce point n'avait pas été vu en session 1.4 bis : c'est une erreur du studio.

**Leviers essayés (mesure symétrique, 2 × 1 500 à 2 × 2 000 combats, marge ± 2,5 points) :**

| Levier | Contre Diplodocus | Contre Stégosaure | Contre Ornitholestes | Verdict |
|---|---|---|---|---|
| Statistiques seules : 64 combinaisons au budget 200 | 28 à 58 % | 2 à 17 % | 6 à 58 % | Aucune ne tient les trois cibles |
| Meilleure combinaison équilibrée : 50 / 45 / 90 / 15 (PV 100) | 46 % | 7 % | 58 % | Mieux, sans atteindre la cible. Règle aussi R-031 (71 < 100 PV) |
| Basique propre au Dryosaurus, puissance 6 (stats 50 / 45 / 90 / 15) | 50 % | 8 % | 60 % | Une règle d'espèce de plus, gain faible |
| Basique propre, puissance 7 | 56 % | 12 % | 70 % | Casse le miroir contre l'Ornitholestes |
| **Fuite en capacité, signature de dégâts rétablie** (blessure de zone, puissance 10, précision + 10) | **53 %** | **20 %** | 61 % | Retrouve le niveau accepté en D-055 |

**Options pour Pierre (Q4) :**
- **A. Assumer un Dryosaurus « fuyard ».** Il garde la fuite comme signature et devient un dinosaure utilitaire (sortir d'un combat perdu, protéger une capture), pas un combattant. Le triangle Rapide > Colosse repose sur l'Ornitholestes. Coût : nul. Risque : un joueur qui l'aligne en combat perd sans comprendre pourquoi (mitigé : il n'est pas proposé au départ, D-058 ; le Dex et le Doc doivent le dire).
- **B (recommandée). Fuite assurée en capacité, signature de dégâts rétablie.** La « Foulée de fuite » devient une action propre au Dryosaurus (mêmes règles : 5 d'endurance, une fois par combat, impossible contre le rival et l'alpha) ; il retrouve une signature d'attaque (blessure de zone, précision + 10). Ton intention (« il fuit sans risque à 100 % ») est conservée, et le triangle revient à 53 %. Coût : une action de plus sur l'écran de combat du Dryosaurus, un champ de données (`capacite`). Risque : le Dryosaurus devient plus fort qu'aujourd'hui en combat et garde sa sortie ; R-029 à surveiller.
- **C. Statistiques 50 / 45 / 90 / 15 (PV 100), fuite conservée comme signature.** Il gagne 46 % contre le Diplodocus et règle R-031 sans toucher l'Allosaurus. Coût : données seulement. Risque : un Dryosaurus de 100 PV plus robuste que l'Ornitholestes, peu crédible pour un herbivore gracile de 90 kg ; triangle toujours sous la cible.

## 9 quater bis. Réconciliation des chiffres du Dryosaurus (7 décembre 2026)

**Constat :** la relance du 7 décembre donnait 49 / 23 / 55 % (contre Diplodocus, Stégosaure, Ornitholestes), contre 53 / 20 / 61 % annoncés pour l'option B. **Cause : la politique du joueur simulé, pas le moteur.** Les valeurs 53 / 20 / 61 % sont celles de la mesure symétrique de la section 15 (politique `ai`, moyenne des deux sens). La relance « glouton » de la section 9 quater utilise une autre politique, qui fuit sous 30 % de PV.

**Mesure symétrique reproduite (politique `ai`, 4 000 combats par sens) :**

| Dryosaurus contre | Joueur Dryosaurus (V) | Dryosaurus en IA (V) | Symétrique | Annoncé |
|---|---|---|---|---|
| Diplodocus | 52,3 % | 52,8 % | **52,6 %** | 53 % |
| Stégosaure | 18,6 % | 20,7 % | **19,6 %** | 20 % |
| Ornitholestes | 61,4 % | 62,4 % | **61,9 %** | 61 % |

La politique `ai` n'utilise jamais la Foulée de fuite : ces chiffres mesurent donc le Dryosaurus **sans** sa capacité. L'effet de la capacité se lit avec la politique `glouton`, dont le seuil de fuite change le résultat :

| Seuil de fuite du joueur (glouton, 2 000 combats) | Contre Diplodocus (V / fuites) | Contre Stégosaure (V) | Contre Ornitholestes (V) |
|---|---|---|---|
| Aucune fuite | 67 % | 23 % | 54 % |
| Sous 10 % de PV | 66 % / 2 % | 24 % | 54 % |
| Sous 15 % | 63 % / 9 % | 24 % | 54 % |
| Sous 20 % | 59 % / 18 % | 24 % | 54 % |
| Sous 25 % | 53 % / 32 % | 24 % | 54 % |
| Sous 30 % | 49 % / 37 % | 24 % | 54 % |

**Lecture :**
- La fuite n'a d'effet que contre le Diplodocus, seule espèce contre laquelle le Dryosaurus se retrouve en difficulté en fin de combat. Contre le Stégosaure et l'Ornitholestes, le Dryosaurus n'atteint jamais le seuil.
- **Une politique qui fuit dès qu'elle le peut fait perdre des combats gagnables :** 67 % de victoires sans fuite, 49 % avec une fuite sous 30 %. Le bouton de sortie n'est donc utile que si le joueur sait quand il est en train de perdre (R-029).
- Les écarts du tableau précédent (49 % contre 53 %) venaient de ce seuil, pas d'une erreur de données.

**Conséquence pour les critères :** le critère 13 de la section 12 précise désormais « mesure symétrique, politique `ai` » (fait le 7 décembre). Le choix de politique du joueur (`ai` ou glouton avec fuite réaliste) est tranché en 9 quater ter.

**Vérification de la v1.1 (7 décembre 2026, 3 000 combats par paire, joueur Dryosaurus, animal sauvage) :** les chiffres du tableau ci-dessus **ne se reproduisent pas**. Ils mesuraient une version où la fuite était une signature (`effet='fuite'`), supprimée par D-059. Avec le simulateur actuel :

| Dryosaurus contre | Sans fuite (V) | Fuite sous 30 % (V / D / fuite) | Joueur réaliste, marge 10 pts (V / fuite) |
|---|---|---|---|
| Ornitholestes | 54,3 % | 54,3 % / 0 % | 54,2 % / 0 % |
| Stégosaure | 23,1 % | 23,1 % / 0 % | 23,1 % / 0 % |
| Diplodocus | 66,7 % | 49,1 % / 15,0 % / **35,9 %** | 62,1 % / **25,6 %** |

**Retirés :** les mesures 87 %, 9 % et 52 % de la v1.1 ne sont plus citées nulle part. La seule mesure de fuite retenue est la mesure « joueur réaliste » de 9 quater ter. Les fiches n'ont jamais repris les anciens chiffres. Conséquence : R-029 ne repose que sur le Diplodocus (25,6 % de sorties), et la fuite n'a d'effet mesurable que contre lui.

## 9 quater ter. Mesure « joueur réaliste » de la Foulée de fuite (7 décembre 2026)

Validée par Pierre le 7 décembre : la politique `ai` reste la référence des équilibres ; la mesure « joueur réaliste » sert à juger la capacité de fuite.

**Règle simulée (politique `greedy` avec `fuite_realiste`) :** le Dryosaurus utilise la Foulée de fuite contre un animal sauvage **si** ses PV sont sous 50 % **et** s'il a perdu une part de ses PV max supérieure d'au moins **10 points** à celle de l'animal. C'est une règle de lecture du combat, pas une règle de jeu : un joueur voit ses PV et ceux de l'animal. Une première version (comparer les tours avant la mort) fuyait dès le tour 1 et a été écartée.

**Mesure (3 000 combats par paire, animal sauvage, adultes) :**

| Dryosaurus contre | Sans fuite | Joueur réaliste (marge 10 pts) : victoire / fuite | Utilisations de la capacité par combat | Cible |
|---|---|---|---|---|
| Diplodocus | 66,5 % | **62,1 % / 25,6 %** | 0,26 | 60 à 75 % |
| Stégosaure | 23,2 % | 23,1 % / 0 % | 0 | 25 à 40 % |
| Ornitholestes | 54,4 % | 54,2 % / 0 % | 0 | 40 à 60 % |

**Lecture :**
- Avec une fuite réaliste, le Dryosaurus atteint la cible contre le Diplodocus (62 %). Le bouton de sortie ne le fait plus perdre : il sort surtout des combats qu'il aurait perdus (26 % de fuites).
- Contre le Stégosaure et l'Ornitholestes, la capacité n'est pratiquement jamais utilisée : le Dryosaurus ne se retrouve pas en perte nette, ou meurt trop vite pour fuir. L'effet de la capacité est donc limité à une seule matchup.
- Marge 0 : 55 % contre le Diplodocus, fuite 41 %. Marge 20 : 63 %, fuite 24 %. La marge de 10 points est retenue comme valeur de référence, à valider en P.3.
- R-029 reste à surveiller : 26 % de fuites contre le Diplodocus est une sortie fréquente.

**Conséquence :** les 53 / 20 / 61 % de la section 9 quater bis restent valables comme équilibre symétrique. Pour le Dryosaurus joué réalistement, le chiffre contre le Diplodocus est 62 %, dans la cible.

## 9 quinquies. Contrôle R-031 : signature de l'Allosaurus à 7

**Constat :** la signature de l'Allosaurus (puissance 8) inflige 71 dégâts à la gorge d'un Dryosaurus adulte de 70 PV. Le simulateur n'a enregistré aucun K.O. depuis des PV pleins : avec le télégraphe B, l'Allosaurus attaque les pattes le tour de l'annonce, donc la cible est déjà touchée quand la signature frappe. **Le cas réel est un piège tactique :** le joueur qui fait entrer un Dryosaurus intact pour encaisser une signature annoncée le perd d'un coup (46 % de chance de toucher).

**Mesure (joueur glouton, 2 000 combats par équipe, adultes sauf mention) :**

| Équipe contre l'Allosaurus | Signature 8 | Signature 7 |
|---|---|---|
| Ornitholestes seul | 39 % | 39 % |
| Dryosaurus seul | 3 % | 4 % |
| Ornitholestes + Stégosaure | 53 % | 53 % |
| Dryosaurus + Stégosaure | 11 % | 14 % |
| Ornitholestes + Diplodocus | 84 % | 87 % |
| Dryosaurus + Diplodocus | 50 % | 66 % |
| Stégosaure + Diplodocus | 17 % | 22 % |
| Trio d'adultes (Orni, Stégo, Diplo) | 96 % | 95 % |
| Trio Dryo, Orni, Stégo (adultes) | 71 % | 73 % |
| Ornitholestes adulte + 2 juvéniles | 66 % | 61 % |
| **Stégosaure adulte + Ornitholestes et Diplodocus juvéniles** (référence de 6.5) | **43 %** | **54 %** |
| Dryosaurus adulte + 2 juvéniles | 23 % | 21 % |
| Trio de juvéniles | 14 % | 15 % |

**Dégâts maximaux de la signature (gorge) :** Ornitholestes 71 → 62 sur 90 ; Dryosaurus **71 → 62 sur 70** ; Stégosaure 85 → 74 sur 130 ; Diplodocus 72 → 63 sur 160.

**Lecture :**
- À 7, **aucune signature ne tue un adulte à PV pleins** : le critère de 1.3 est rétabli. Le Dryosaurus survit à 8 PV.
- L'équipe de référence reste dans la cible 40 à 60 % (53 % et 54 %) ; une seule composition la dépasse légèrement (61 %).
- L'alpha reste trivial avec un trio d'adultes (R-027) et quasi imbattable sans Ornitholestes (R-028). **Le Dryosaurus ne remplace pas l'Ornitholestes contre l'alpha** (21 à 23 % comme Rapide de l'équipe de référence) : R-028 se précise, c'est l'Ornitholestes qu'il faut.
- Effet de bord positif : les équipes sans Ornitholestes gagnent quelques points (Stégosaure + Diplodocus 17 → 22 %).

**Décision (Q5, 7 décembre 2026) : signature de l'Allosaurus à 7 (D-060).** Si tu choisis l'option C de la section 9 quater, R-031 est réglé autrement et la signature peut rester à 8 ; cette option n'est pas retenue.

## 10. Données (extraits, valeurs du réglage 1.4-A)

```json
{
  "regles_combat": {
    "precision_zone": { "gorge": 0.55, "flanc": 0.90, "pattes": 0.80 },
    "multiplicateur_zone": { "gorge": 1.5, "flanc": 1.0, "pattes": 0.8 },
    "multiplicateur_type": { "avantage": 1.25, "desavantage": 0.80, "neutre": 1.0 },
    "carapace_zone": { "blindee": 1.5, "vulnerable": 0.85, "normale": 1.0 },
    "puissance": { "basique": 5, "signature": 10 },
    "telegraphe": { "mode": "annonce_avec_action", "endurance_depensee_a": "execution" }
  },
  "blessures": {
    "effets": {
      "saignement": { "pct_pv_par_tour": 0.04, "duree_tours": 3, "max_simultanes": 2 },
      "boiterie": { "agilite_mult": 0.75, "regen_endurance_malus": 1, "empeche_fuite": true, "garantie_si_touche": true }
    }
  },
  "especes_modifiees": {
    "ornitholestes": { "vigueur": 45, "force": 45, "agilite": 85, "carapace": 25 },
    "diplodocus": { "vigueur": 80, "force": 40, "agilite": 20, "carapace": 60 },
    "allosaurus": { "signature": { "puissance": 8 } }
  },
  "ia_valeur_blessure": {
    "saignement": "pct × durée × PV max de la cible",
    "fracture": "0,25 × dégâts espérés de la cible × 4 tours",
    "boiterie": "0,6 × (signature − basique de la cible) + 0,04 × PV max, + 0,15 × PV max si la cible est plus rapide",
    "etourdissement": "dégâts espérés d'une basique de la cible",
    "saignement_profond": "pct × durée × PV max de la cible"
  }
}
```

La puissance de signature par espèce devient un champ (`attaques.signature.puissance`, déjà prévu en 1.3). La valeur des blessures pour l'adversaire vit dans les données : c'est un réglage de comportement, pas une règle de jeu.

---

## 11. Changements induits (après validation)

- **Spec combat partie 1 → v1.1 :** R13 (1,25 / 0,80), R14 (pattes × 0,8), R16 (vulnérable × 0,85), R10 (gorge 55 %), R18 (basique 5 ; signature par espèce) ; exemples et critères 1 à 3 recalculés.
- **Spec combat partie 2 → v1.2 :** R23 corrigée (A2) ; R24 et R26 (boiterie garantie aux pattes) ; table des effets (saignement 4 %, boiterie) ; R31 à R34 (télégraphe, Q1) ; R37 (pas de fuite en boitant) ; précision que le joueur n'annonce pas (A3).
- **Données des espèces → v1.1 :** Ornitholestes, Diplodocus, signature de l'Allosaurus ; tableaux de contrôle recalculés.
- **Fiche → v2.5 :** sections 6.1, 6.3, 6.4 (boiterie), 10, 12.1.
- **Plan → v1.6 :** cibles de 1.4 reformulées (A4), équipe de référence de l'alpha portée en 1.7 et 2.4.
- **Changements du 7 décembre (v1.2) :** spec 1 → v1.2 (R9 bis capacité de fuite, R18 Allosaurus 7 et Dryosaurus signature 10 +10) ; spec 2 → v1.4 (R21, R25 bis, R25 ter, exemple corrigé à 62 dégâts, critères 17 à 21) ; données → v1.2 ; fiche → v2.6 ; plan → v1.7 ; critères 4, 11 et 13 de la section 12 alignés.

---

## 12. Critères d'acceptation (pour le prototype et les tests automatiques)

1. Étant donné le réglage 1.4-A et 4 000 combats symétriques par paire adulte, quand on mesure l'avantage de type, alors chaque côté avantagé gagne entre 60 et 77 %.
2. Étant donné les mêmes combats, quand on compte les zones visées, alors aucune zone ne dépasse 60 % et les pattes dépassent 10 %.
3. Étant donné les 9 paires adultes, quand on compare le jeu adaptatif aux stratégies « toujours gorge », « toujours flanc », « toujours pattes », alors le jeu adaptatif gagne plus souvent dans au moins 7 paires sur 9.
4. Étant donné un Allosaurus adulte et un Ornitholestes adulte à PV pleins, quand la signature de l'Allosaurus (puissance 7, D-060) touche à la meilleure zone, alors les dégâts sont **62** et l'Ornitholestes reste à 28 PV.
5. Étant donné un animal sauvage plus rapide qui boite, sous 15 % de ses PV max, quand c'est son tour, alors il ne fuit pas.
6. Étant donné une attaque basique qui touche les pattes, quand le tour est résolu, alors la cible boite, sans tirage, quels que soient les dégâts.
7. Étant donné un dinosaure qui boite, quand la régénération s'applique, alors il récupère 2 d'endurance au lieu de 3.
8. Étant donné un adversaire qui annonce sa signature au tour N, quand le tour N se résout, alors il effectue aussi son action normale ; au tour N+1, la signature frappe et son endurance est dépensée à ce moment-là.
9. Étant donné l'équipe de référence (trio avec 1 adulte dont un Rapide), quand on simule 2 000 combats contre l'Allosaurus, alors le joueur gagne entre 40 et 60 %.
10. Étant donné un Ornitholestes adulte avec 10 d'endurance et sans boiterie, quand il enchaîne des signatures, alors la troisième est permise (6 ≥ 5) et la quatrième ne l'est pas (4 < 5) (A2).
11. Étant donné chaque espèce capturable adulte à PV pleins, quand la signature de l'Allosaurus la touche à la meilleure zone, alors elle n'est pas K.O. (R-031, résolu par la puissance 7, D-060).
12. Étant donné un Dryosaurus adulte face à un animal sauvage, quand il utilise la fuite assurée, alors le combat se termine sans vainqueur et sans attaque gratuite, dans 100 % des 3 000 combats simulés.
13. Étant donné le réglage retenu pour le Dryosaurus (Q4 = option B, D-059), quand on mesure Dryosaurus contre Diplodocus en symétrique (politique `ai`, moyenne des deux sens), alors le résultat est de 53 % (52,6 % mesuré au 7 décembre), et la version « joueur réaliste » (9 quater ter) donne 62 %.

---

## 13. Revue croisée

- **QA et équilibrage :** le réglage ne vaut que pour une IA qui voit un coup d'avance ; un joueur humain pourrait trouver ce que le script ne voit pas (par exemple, garder un Ornitholestes au banc jusqu'à la frénésie de l'Allosaurus). Il faut rejouer la simulation à chaque changement de données : on la branche sur les tests automatiques (critères 1 à 3). La marge est faible sur Cuirassé > Rapide (76 %, cible 75 %) : un point de plus sur la Carapace du Stégosaure la fait sortir.
- **Lead développeur :** aucune règle n'est propre à une espèce dans le code : la boiterie gagne trois champs, la puissance de signature devient un champ par espèce, le télégraphe un mode dans les données. Le simulateur doit être réécrit en JavaScript à partir du moteur pur de P.2 ; ce script Python sert de référence pour vérifier que le moteur JS donne les mêmes chiffres sur les mêmes graines.
- **Game designer systèmes :** la boiterie devient une vraie décision (ralentir l'adversaire, l'empêcher de fuir, lui retirer un point d'endurance). Elle relie combat et capture : on vise les pattes pour garder sa proie. « Souffler » reste mort : c'est la faiblesse restante du système.
- **Directeur créatif :** le triangle à 1,25 / 0,80 rend notre combat moins « pierre-feuille-ciseaux » que la franchise de référence, où l'avantage de type décide presque tout. C'est un argument de distance, et la zone visée compte autant que le type. L'alpha « qui exige un Rapide » est un bon moment de jeu, à condition que le Doc le dise.
- **Producteur :** ce réglage touche 4 documents validés (specs 1.1 et 1.2, données 1.3, fiche). Coût : une demi-session de mise à jour, sans nouveau contenu. Pas de dérive de périmètre : la quatrième espèce reste exclue.

---

## 14. Risques (proposés pour le registre)

| ID | Risque | Parade |
|---|---|---|
| R-025 | La durée des duels de tanks (11–12 tours) lasse en playtest | Mesurer en P.3 ; leviers : Force du Diplodocus + 5, puissance basique 6 pour les Colosses |
| R-026 | « Souffler » ne sert jamais : action morte à l'écran | Observer en P.3 ; levier : régénération 2 avec retouche du triangle |
| R-027 | L'alpha devient trivial avec un trio d'adultes (96 %) | Équipe de référence, cadencée par la croissance (1.7) ; sinon, seconde mécanique d'alpha |
| R-028 | Sans Ornitholestes dans l'équipe, l'alpha est quasi imbattable (0 à 22 %) ; le Dryosaurus ne le remplace pas (21 à 23 %) | Le Doc oriente le joueur (2.4) ; un Ornitholestes capturable avant l'alpha est garanti par la zone |
| R-029 | La capacité de fuite (Foulée de fuite) devient un bouton de sortie : le joueur réaliste fuit dans 25,6 % des combats contre le Diplodocus | Une fois par combat (garde-fou) ; mesurer en P.3 si le Dryosaurus est dans le prototype, sinon à l'étape 4 |
| R-030 | Le Dryosaurus ne tient pas le triangle : 52 % avec une signature de dégâts, **31 % avec la signature de fuite** | Décision Q4 (section 9 quater) |
| R-031 | La signature de l'Allosaurus tue un Dryosaurus adulte à PV pleins (71 sur 70) | **Résolu le 7 décembre** : signature à 7 (D-060, section 9 quinquies), le Dryosaurus reste à 8 PV |

---

## 15. Reproduire

Script : `outils/simulateur_combat_1-4.py` (fichier du projet). Python 3, sans dépendance. Fonctions principales : `params(...)` (réglages), `run(equipe_joueur, equipe_adverse, P, n, ...)`, `fight(...)`. Graine : `100003 × graine + i` pour le combat i. Les valeurs du réglage 1.4-A sont dans la fonction `reglage_1_4_A()` ; lancer le script affiche les 9 paires.

**Ajout du 9 décembre (D-063) :** option `zone_annoncee_fixe` (`reglage_1_4_A(zone_annoncee_fixe=True)`) : l'adversaire garde la zone choisie à l'annonce de sa signature (spec 2 v1.5, R31). Valeur par défaut `False` pour garder les mesures historiques reproductibles ; **à mettre à `True` pour toute nouvelle mesure**. Contrôle (3 000 combats par sens, politique `ai`) : Ornitholestes > Diplodocus 70,2 → 70,3 % ; Diplodocus > Stégosaure 74,2 → 74,2 % ; Stégosaure > Ornitholestes 76,2 → **73,8 %** ; Dryosaurus contre Diplodocus 52,8 → 53,2 %, contre Stégosaure 19,6 → 19,0 %, contre Ornitholestes 61,5 → 60,6 % ; trio d'adultes contre l'Allosaurus identique (sa signature vise toujours la gorge). Écart maximal : 2,4 points, et le triangle passe entièrement dans la cible 60–75 %.

**Ajouts du 7 décembre (v1.2) :** fonction de politique `fuite_realiste` (politique `greedy` avec les options `fuite_realiste` et `marge` = 0,10, section 9 quater ter) ; réglage retenu : signature de l'Allosaurus à 7 (`sig_pow_override={'allo': 7}`, D-060) ; Dryosaurus avec capacité (`cap`) et signature de dégâts (`sig`, puissance 10, précision + 10, D-059). La mesure symétrique de référence utilise `{'kind': 'ai'}`, sans capacité.

**Ajouts du 6 décembre (v1.1) :** espèce `'dryo'` (signature `effet='fuite'`) ; action `('flee_sig',)` du joueur, déclenchée par la politique `{'kind': 'greedy', 'fuite_seuil': 0.3}` ; contrôle R-031 avec `reglage_1_4_A(sig_pow_override={'allo': 7})`. Une stat d'espèce se change par `P['species_override']['dryo'] = dict(V=50, F=45, A=90, C=15)`. Les mesures des sections 9 quater et 9 quinquies utilisent `run([...], [...], P, n=2000 à 3000, policy=...)` ; mesure symétrique = moyenne de A contre B et de B contre A avec la politique `{'kind': 'ai'}`.
