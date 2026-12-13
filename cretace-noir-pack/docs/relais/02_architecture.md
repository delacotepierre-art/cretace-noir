# Architecture du prototype de combat — « Crétacé Noir »

*Version 1.0 (10 décembre 2026, session P.2 ; corrigée le même jour : départage des égalités de l'adversaire, §3.2 ; annonce acceptée pour les deux camps, §2.2). Base : spec combat partie 1 (v1.3), partie 2 (v1.5), `ux_ecran_combat.md` (v1.1), `spec_ressenti_minimal.md` (v1.0), protocole v1.4 (§6), simulateur `outils/simulateur_combat_1-4.py` (réglage 1.4-A, option `zone_annoncee_fixe`).*

---

## 1. Structure du dépôt

```
cretace-noir-prototype/
├── CLAUDE.md
├── package.json            # vite, vitest, eslint, prettier, @playwright/test
├── index.html
├── donnees/                # toutes les valeurs réglables (03_donnees.md)
│   ├── regles_combat.json
│   ├── especes.json
│   ├── ia.json
│   ├── prototype.json
│   ├── ecran_combat.json
│   ├── ressenti.json
│   └── textes_combat.json
├── src/
│   ├── moteur/             # PUR : aucune API du navigateur
│   │   ├── alea.js         # mulberry32 à graine
│   │   ├── donnees.js      # chargement + validation des JSON
│   │   ├── calculs.js      # stats effectives, esquive, chance, dégâts
│   │   ├── apercu.js       # apercuAttaque, apercuFuite, actionsPossibles
│   │   ├── blessures.js    # seuil, tirage, application, effets
│   │   ├── ia.js           # choisirActionIA (R35 à R38)
│   │   ├── tour.js         # resoudreTour
│   │   └── combat.js       # creerCombat, estTermine
│   ├── interface/          # vues HTML/CSS, aucune règle de jeu
│   │   ├── accueil.js
│   │   ├── choix.js
│   │   ├── ecranCombat.js
│   │   ├── ecranFin.js
│   │   └── styles.css
│   ├── ressenti/           # file d'animation, sons, mouvement réduit
│   │   ├── file.js
│   │   └── sons.js
│   ├── journal/            # journal de partie, export JSON
│   │   └── journal.js
│   └── main.js             # orchestration des écrans
├── public/
│   ├── dessins/            # silhouettes provisoires (SVG)
│   └── sons/               # 4 sons MP3 + sources.md
├── outils/
│   └── simulation.js       # simulateur JS sans interface (parité, B8)
├── tests/                  # Vitest (moteur, ressenti) + e2e Playwright
└── docs/
    ├── specs/              # specs validées (copie)
    ├── relais/             # ce pack
    └── questions.md        # ambiguïtés trouvées pendant le développement
```

---

## 2. Le moteur : état, actions, événements

### 2.1 État d'un combat (exemple)

```json
{
  "tour": 3,
  "alea": 2873416112,
  "joueur": {
    "espece": "stegosaurus", "stade": "adulte", "camp": "joueur", "sauvage": false,
    "stats": { "vigueur": 65, "force": 35, "agilite": 30, "carapace": 70 },
    "pvMax": 130, "pv": 118, "endurance": 5,
    "blessures": { "saignements": [], "fracture": false, "boiterie": false, "plaiePerforante": false },
    "annonce": null
  },
  "adversaire": {
    "espece": "ornitholestes", "stade": "adulte", "camp": "adversaire", "sauvage": true,
    "stats": { "vigueur": 45, "force": 45, "agilite": 85, "carapace": 25 },
    "pvMax": 90, "pv": 63, "endurance": 6,
    "blessures": { "saignements": [{ "pct": 0.04, "toursRestants": 2 }], "fracture": false, "boiterie": false, "plaiePerforante": false },
    "annonce": { "signature": "griffe_eclair", "zone": "gorge" }
  },
  "fin": null
}
```

`alea` est l'état du générateur mulberry32 (entier non signé sur 32 bits). Le combat ne lit jamais l'heure ni `Math.random`.

### 2.2 Fonctions publiques (toutes pures)

| Fonction | Rôle |
|---|---|
| `creerCombat(donnees, especeJoueur, especeAdversaire, graine) → etat` | État initial : stats adultes, PV et endurance pleins, aucune blessure |
| `actionsPossibles(etat, donnees) → [{ type, zone?, attaque?, possible, raison? }]` | Actions du joueur avec leur disponibilité et la raison d'un grisé (U13) |
| `apercuAttaque(etat, donnees, zone, attaque) → { cout, chance, degats, effet, relationType, etatZone }` | Aperçu d'une attaque du joueur (U7, D-062) |
| `apercuFuite(etat, donnees) → { possible, raison?, coupGratuit, degatsMax, couteuse }` | Avertissement de fuite (U10) |
| `choisirActionIA(etat, donnees, camp = "adversaire") → action` | Action d'un camp contrôlé par l'ordinateur (R35 à R38, section 3) |
| `resoudreTour(etat, donnees, actionJoueur, actionAdversaire) → { etat, evenements }` | Résout un tour complet (section 2.4) |

**Précision par rapport à la spec 1 (§5) :** la graine n'est pas passée à chaque tour ; elle est donnée une fois à `creerCombat` et l'état du générateur voyage dans l'état. C'est équivalent et plus simple à tester.

**Actions** : `{ type: "attaquer", zone: "gorge", attaque: "basique" | "signature" }`, `{ type: "souffler" }`, `{ type: "fuir" }`. S'ajoutent : `{ type: "attaquer", zone, attaque: "basique", annonce: { zone } }` (basique avec annonce de signature, R31) et `{ type: "executerSignature" }`. **Le moteur accepte ces deux dernières pour les deux camps**, parce que le simulateur fait jouer l'IA des deux côtés (B8) ; l'interface ne les envoie jamais pour le joueur (R31 bis).

### 2.3 Calculs (rappel des formules, valeurs dans `regles_combat.json`)

- `Force effective = arrondi(Force × 0,75 si fracture)` ; `Agilité effective = arrondi(Agilité × 0,75 si boiterie)`.
- `esquive = min(0,30 ; max(0, Agi_def − Agi_att) × 0,004)`.
- `chance = précision_zone × (1 − esquive)` pour une basique ; `min(0,95 ; précision_zone + bonus) × (1 − esquive)` pour une signature.
- `dégâts = max(1, arrondi(Force_eff × puissance ÷ 10 × min(2,0 ; type × zone) × 100 ÷ (100 + Carapace × k_zone)))`.
- `arrondi(x) = Math.floor(x + 0.5)`.

### 2.4 Résolution d'un tour (pseudo-code, fait foi pour le prototype)

```
resoudreTour(etat, donnees, actionJ, actionA):
  e = copie(etat); evts = []; e.tour += 1; evts.push(debut_tour)
  ordre = trier([joueur, adversaire], par Agilité effective décroissante, égalité : joueur d'abord)   # R3
  for acteur in ordre:
    if acteur est K.O. : continue                     # action annulée, endurance intacte
    cible = l'autre
    action = (acteur == joueur) ? actionJ : actionA
    switch action.type:
      "souffler":   acteur.endurance = min(10, acteur.endurance + 5); evts.push(souffle)
      "fuir":       if acteur est le joueur et Agi_eff(joueur) < Agi_eff(adversaire):       # R9
                       coup gratuit : basique de l'adversaire, sans coût, à la zone de meilleure valeur (section 3.2)
                       tirage de toucher, dégâts, tirage de blessure (R24) comme une basique normale
                       if joueur K.O. : evts.push(ko); continue           # pas de fuite ; prototype à 1 contre 1 = défaite
                    evts.push(fuite); e.fin = "fuite"; return
      "attaquer":   attaque(acteur, cible, action.zone, action.attaque)
                    if action.annonce et acteur vivant : acteur.annonce = { signature, zone: action.annonce.zone }; evts.push(annonce)
      "executerSignature":
                    z = acteur.annonce.zone; acteur.annonce = null                      # zone fixée à l'annonce (D-063)
                    if acteur.endurance < 5 : evts.push(annonce_annulee); continue      # R34
                    attaque(acteur, cible, z, "signature")
    if cible est K.O. : l'action de la cible, si elle n'a pas encore agi, est annulée
  # fin de tour (pour chaque dinosaure vivant)
  saignements : pv -= arrondi(pct × pvMax) ; toursRestants -= 1 ; retirer ceux à 0      # R26, 3 ticks dont le tour d'application
  régénération : endurance = min(10, endurance + 3 − (1 si boiterie))                  # R22
  K.O. : un dinosaure K.O. qui avait une annonce la perd (annonce_annulee, R33)
  fin : joueur K.O. → "defaite" ; adversaire K.O. → "victoire" ; tour ≥ 60 → "nul" (sécurité)
  return { etat: e, evenements: evts }

attaque(att, def, zone, attaque):
  att.endurance -= cout(attaque)                        # dépensée même si l'attaque rate (R19)
  chance = chanceToucher(att, def, zone, attaque)
  u = tirer(e.alea)
  if u >= chance : evts.push(attaque {touche: false}); return
  d = degats(att, def, zone, attaque)
  pvAvant = def.pv; def.pv = max(0, def.pv − d)
  evts.push(attaque {touche: true, degats: d, degatsInfliges: pvAvant − def.pv, pvMax: def.pvMax})
  if attaque == "basique":
     if zone == "pattes" : appliquer boiterie                                           # R26 bis, sans seuil ni tirage
     elif d >= 0,20 × def.pvMax et tirer(e.alea) < 0,40 : appliquer blessure de zone    # R24
  else:                                                                                  # signature (R25)
     appliquer blessure de zone (effet "blessure_zone")
     if espèce de att porte la plaie perforante : def.plaiePerforante = true            # Stégosaure
  if def.pv == 0 : evts.push(ko)

appliquer blessure de zone(def, zone):
  gorge  → ajouter saignement {pct 0,04, toursRestants 3} ; au plus 2, le plus ancien retiré
  flanc  → fracture = true (pas de cumul)
  pattes → boiterie = true (pas de cumul)
```

**Points d'attention (lus dans la spec, à appliquer tels quels) :**
- **Fuite d'un joueur plus lent** : l'adversaire, plus rapide, a déjà agi dans le tour ; le coup gratuit s'ajoute (R9 « avant la fuite »). Le joueur peut donc encaisser deux coups. C'est la lecture littérale de la spec ; si le playtest la trouve punitive, Pierre tranchera.
- **Fuite d'un animal sauvage** (R37) : immédiate, sans coup gratuit, quand vient son tour dans l'ordre.
- **Plaie perforante** : affichée (icône, journal, écran de fin : « risque d'infection si non soignée ») ; l'infection n'existe pas dans le prototype (combats indépendants).

### 2.5 Événements (liste fermée)

| Type | Champs principaux | Lu par |
|---|---|---|
| `debut_tour` | `tour` | journal |
| `annonce` | `acteur`, `signature`, `zone` | bannière, ressenti F9 |
| `annonce_annulee` | `acteur`, `raison` | bannière |
| `attaque` | `acteur`, `zone`, `attaque`, `chance`, `touche`, `degats`, `degatsInfliges`, `pvAvant`, `pvApres`, `pvMax` | journal, ressenti F1 à F5, F8 |
| `blessure` | `cible`, `type` (`saignement`, `fracture`, `boiterie`, `plaie_perforante`), `tirage` (vrai si issu de R24) | icônes, ressenti F6 |
| `souffle` | `acteur`, `gain` | journal |
| `coup_gratuit` | mêmes champs qu'`attaque` | journal, ressenti |
| `fuite` | `acteur` | écran de fin |
| `saignement` | `cible`, `degats` | journal, barre de PV |
| `regeneration` | `acteur`, `gain` | barre d'endurance (sans ligne de journal) |
| `ko` | `cible` | ressenti F7 |
| `fin` | `issue` (`victoire`, `defaite`, `fuite_joueur`, `fuite_adversaire`, `nul`) | écran de fin, journal de partie |

---

## 3. L'adversaire (R35 à R38), fidèle au simulateur

### 3.1 Choix de l'action

```
choisirActionIA(etat, camp):
  a = dinosaure du camp ; j = dinosaure de l'autre camp
  if a.annonce : return { type: "executerSignature" }                                    # R35
  if a.endurance < 2 : return { type: "souffler" }                                       # R36
  if a.sauvage et a.pv < 0,15 × a.pvMax et Agi_eff(a) > Agi_eff(j) et non a.boiterie :
      return { type: "fuir" }                                                            # R37
  options = evaluer(a, j, signaturePermise = a.endurance >= 5)                           # R38
  meilleure = options[0]
  if meilleure.attaque == "signature":
      b = meilleure option de type "basique"
      if a.endurance − 2 + 3 >= 5 :
          return { type: "attaquer", zone: b.zone, attaque: "basique", annonce: { zone: meilleure.zone } }
      return { type: "attaquer", zone: b.zone, attaque: "basique" }
  return { type: "attaquer", zone: meilleure.zone, attaque: meilleure.attaque }
```

### 3.2 Évaluation des options

```
evaluer(att, def, signaturePermise):
  pour attaque in [basique, signature si permise] ; pour zone in [gorge, flanc, pattes] :
      d = degats(att, def, zone, attaque) ; c = chanceToucher(att, def, zone, attaque)
      valeur = c × (min(d, def.pv) + valeurBlessure(att, def, zone, attaque, d))
  trier par valeur décroissante ;
  à valeur égale : d'abord la zone, dans l'ordre gorge, flanc, pattes ;
  à valeur et zone égales : la basique avant la signature (tri stable sur l'ordre de création)

valeurBlessure(att, def, zone, attaque, d):
  if attaque == "basique":
      if zone == "pattes" : return valeurZone(zone)
      if d < 0,20 × def.pvMax : return 0
      return 0,40 × valeurZone(zone)
  return valeurZone(zone)                                     # signature à blessure de zone

valeurZone(zone):
  gorge  : 0,04 × 3 × def.pvMax
  flanc  : 0 si def.fracture ; sinon (1 − 0,75) × dptBasique(def, att) × 4
  pattes : 0 si def.boiterie ; sinon
           (0,15 × def.pvMax si Agi_eff(def) > Agi_eff(att) sinon 0)
           + 0,6 × max(0, degats(def, att, flanc, signature) − degats(def, att, flanc, basique))
           + 0,04 × def.pvMax

dptBasique(x, y) = max sur les zones de degats(x, y, zone, basique) × chanceToucher(x, y, zone, basique)
```

Tous les coefficients (0,15 ; 0,6 ; 0,04 ; 4) sont dans `ia.json` : ce sont des réglages de comportement, pas des règles de jeu. **Le coup gratuit de R9** utilise la même évaluation, restreinte aux basiques.

---

## 4. L'interface

### 4.1 Flux des écrans

```
Accueil (avertissement de ton, « J'ai compris » débloque le son)
  → Choix du dinosaure (Stégosaure ou Ornitholestes, une ligne de description chacun)
  → Rencontre (« Un Ornitholestes sauvage surgit. » ; adversaire tiré au sort, Q3)
  → Combat (états de ux v1.1 §4.3)
  → Fin (récapitulatif U20 ; « Nouveau combat » ou « Arrêter »)
       Nouveau combat → Choix du dinosaure (lance_par = joueur)
       Arrêter → Accueil (bouton « Exporter le journal » visible pour l'observateur)
```

### 4.2 Règles de mise en œuvre

- Une seule page, écrans affichés et masqués ; mise en page en grille CSS, colonne sous 600 px de large.
- Tailles et durées lues dans `ecran_combat.json` et `ressenti.json` (variables CSS alimentées au chargement).
- Les dessins sont des SVG provisoires (silhouettes avec trois zones repérées : gorge, flanc, pattes) ; leur remplacement ne change pas le code.
- La file d'animation (`ressenti/file.js`) reçoit `evenements` et joue une animation par événement ; un toucher pendant la file accélère tout × 3 (U17).

---

## 5. Générateur aléatoire

mulberry32, état 32 bits dans `etat.alea`. `tirer(etat)` renvoie `u` dans [0, 1) et l'état suivant. **Graine de combat** = mélange de la graine de session et du numéro de combat ; **graine de session** = paramètre `?graine=` s'il existe, sinon tirée à l'ouverture de la page (l'interface a le droit d'utiliser l'heure, pas le moteur). Les deux graines sont écrites dans le journal de partie : un combat de playtest peut être rejoué à l'identique.

Le **tirage au sort de l'adversaire** (Q3) utilise un générateur séparé, à graine de session, pour ne pas décaler les tirages du combat.

---

## 6. Journal de partie (protocole v1.4, §6)

- Un enregistrement par combat, gardé dans `localStorage` (clé `cretace_journal_v1`), exportable en un fichier JSON (`journal_T1_2026-12-14.json`).
- Champs : `testeur_id`, `appareil`, `combat_id`, `debut`, `fin`, `lance_par`, `tours`, `actions`, `temps_visee_s`, `erreurs_visee`, `temps_decision_s`, `blessures`, `issue`, `delai_relance_s`, plus `espece_joueur`, `espece_adversaire`, `graine_session`, `graine_combat` (ajouts du prototype, pour l'analyse et le rejeu).
- `testeur_id` et `appareil` viennent de l'adresse : `…/?testeur=T3&appareil=mobile`. Sans paramètre : `testeur_id = "inconnu"`, `appareil` déduit du pointeur (`pointer: coarse` → `mobile`).
- Mesures de visée : définitions de `ux_ecran_combat.md`, U28 (premier toucher de zone → confirmation ; changements de zone et « Retour » ; début du choix → confirmation).
- `lance_par = "premier"` pour le premier combat de la session, `"joueur"` pour chaque « Nouveau combat ».
- Bouton « Exporter le journal » : sur l'accueil après « Arrêter », ou partout avec `?observateur=1`. Bouton « Effacer le journal » seulement avec `?observateur=1`, avec confirmation.
- Aucune donnée personnelle : pas de nom, pas d'adresse IP, pas d'identifiant d'appareil.

---

## 7. Déploiement

- `npm run build` produit un site statique dans `dist/`.
- Publication par GitHub Pages, via une action GitHub qui construit et publie à chaque fusion sur `main`.
- Le lien de playtest est `https://<compte>.github.io/cretace-noir-prototype/?testeur=Tn&appareil=…`.
- Tester sur de vrais téléphones avant P.3 : un iPhone (Safari) et un Android (Chrome) au minimum.
