# Données du prototype de combat — « Crétacé Noir »

*Version 1.0 (10 décembre 2026, session P.2). Valeurs reprises des specs validées : spec combat 1 (v1.3), spec combat 2 (v1.5), `contenu_combat_especes.md` (v1.2), `ux_ecran_combat.md` (v1.1), `spec_ressenti_minimal.md` (v1.0). Aucune valeur n'est nouvelle, sauf `ia.json` (coefficients du simulateur, rendus explicites) et `prototype.json` (format, Q3). Les textes sont provisoires : leur voix définitive vient en 2.2 et 2.3.*

---

## 1. `regles_combat.json`

```json
{
  "version": "1.4-A",
  "arrondi": "plus_proche",
  "precision_zone": { "gorge": 0.55, "flanc": 0.90, "pattes": 0.80 },
  "multiplicateur_zone": { "gorge": 1.5, "flanc": 1.0, "pattes": 0.8 },
  "triangle": { "rapide": "colosse", "colosse": "cuirasse", "cuirasse": "rapide" },
  "multiplicateur_type": { "avantage": 1.25, "desavantage": 0.80, "neutre": 1.0 },
  "plafond_type_zone": 2.0,
  "carapace_zone": { "blindee": 1.5, "vulnerable": 0.85, "normale": 1.0 },
  "esquive": { "par_point_agilite": 0.004, "plafond": 0.30 },
  "precision_max_signature": 0.95,
  "puissance": { "basique": 5, "signature_defaut": 10 },
  "pv_par_vigueur": 2,
  "endurance": { "max": 10, "regen_par_tour": 3, "souffler_bonus": 5, "cout": { "basique": 2, "signature": 5 } },
  "blessures": {
    "seuil_basique_pct_pv": 0.20,
    "chance_blessure_basique": 0.40,
    "par_zone": { "gorge": "saignement", "flanc": "fracture", "pattes": "boiterie" },
    "pattes_garanties_basique": true,
    "saignement": { "pct_pv_par_tour": 0.04, "duree_tours": 3, "max_simultanes": 2 },
    "fracture": { "force_mult": 0.75 },
    "boiterie": { "agilite_mult": 0.75, "regen_malus": 1, "bloque_fuite": true }
  },
  "telegraphe": { "mode": "annonce_avec_action_normale", "endurance_depensee_a": "execution", "zone_fixee_a_l_annonce": true, "joueur_annonce": false },
  "fuite": { "attaque_gratuite_si_plus_lent": true, "sauvage_seuil_pct_pv": 0.15 },
  "tours_max": 60
}
```

## 2. `especes.json` (2 espèces du prototype)

```json
{
  "especes": [
    {
      "id": "stegosaurus", "nom": "Stégosaure", "nom_defini": "le Stégosaure", "nom_defini_maj": "Le Stégosaure", "type": "cuirasse", "rang": "commun",
      "stats": { "vigueur": 65, "force": 35, "agilite": 30, "carapace": 70 },
      "zones": { "gorge": "vulnerable", "flanc": "blindee", "pattes": "vulnerable" },
      "basique": { "id": "bousculade", "nom": "Bousculade" },
      "signature": { "id": "fouet_epineux", "nom": "Fouet épineux", "puissance": 10, "bonus_precision": 0,
                     "effet": "blessure_zone", "plaie_perforante": true },
      "dessin": "dessins/stegosaurus.svg"
    },
    {
      "id": "ornitholestes", "nom": "Ornitholestes", "nom_defini": "l'Ornitholestes", "nom_defini_maj": "L'Ornitholestes", "type": "rapide", "rang": "commun",
      "stats": { "vigueur": 45, "force": 45, "agilite": 85, "carapace": 25 },
      "zones": { "gorge": "vulnerable", "flanc": "vulnerable", "pattes": "vulnerable" },
      "basique": { "id": "morsure", "nom": "Morsure" },
      "signature": { "id": "griffe_eclair", "nom": "Griffe-éclair", "puissance": 10, "bonus_precision": 15,
                     "effet": "blessure_zone", "plaie_perforante": false },
      "dessin": "dessins/ornitholestes.svg"
    }
  ],
  "effets_pris_en_charge": ["blessure_zone"]
}
```

**Validation au chargement** (erreur explicite si un point échoue) : somme des stats = 200 pour un commun ; une zone n'est jamais à la fois blindée et vulnérable ; `type` appartient au triangle ; `signature.effet` appartient à `effets_pris_en_charge` (le moteur du prototype ne sait pas appliquer `etourdissement`, `saignement_profond` ni une capacité) ; `bonus_precision` entre 0 et 20.

## 3. `ia.json` (comportement de l'adversaire, simulateur)

```json
{
  "priorites": ["executer_signature_annoncee", "souffler_si_endurance_sous", "fuir_si_sauvage", "meilleure_valeur"],
  "souffler_si_endurance_sous": 2,
  "egalite": { "zones": ["gorge", "flanc", "pattes"], "puis": ["basique", "signature"] },
  "valeur_blessure": {
    "saignement": { "facteur_pv_max": "pct × duree" },
    "fracture": { "tours_equivalents": 4 },
    "boiterie": { "bonus_fuite_bloquee_pct_pv": 0.15, "facteur_ecart_signature": 0.6, "bonus_pct_pv": 0.04 }
  },
  "annonce_si_endurance_suffisante_au_tour_suivant": true
}
```

## 4. `prototype.json` (format des combats, Q3)

```json
{
  "especes_jouables": ["stegosaurus", "ornitholestes"],
  "stade": "adulte",
  "adversaire": { "tirage": "uniforme", "parmi": ["stegosaurus", "ornitholestes"], "sauvage": true, "annonce_avant_combat": true },
  "combats_independants": true,
  "masquer_actions": ["changer", "objet"],
  "journal": { "cle_stockage": "cretace_journal_v1" },
  "parametres_adresse": ["testeur", "appareil", "graine", "observateur"]
}
```

## 5. `ecran_combat.json`

Repris de `ux_ecran_combat.md` (v1.1, §5) :

```json
{
  "mobile_min_px": [360, 640],
  "ordinateur_min_px": [1024, 640],
  "point_rupture_colonne_px": 600,
  "cible_tactile_min_px": 48,
  "espacement_min_px": 8,
  "bouton_attaque_hauteur_px": 56,
  "texte_px": { "mobile": 16, "secondaire": 14 },
  "journal_lignes_visibles": 3,
  "acceleration_resolution": 3,
  "duree_tour_anime_max_ms": 2500,
  "apercu": { "afficher_degats": true, "afficher_zone_signature_annoncee": true },
  "confirmation": { "attaque": "deuxieme_toucher_sur_attaque", "fuite_couteuse": "deuxieme_toucher" },
  "clic_dessin_ordinateur": true
}
```

## 6. `ressenti.json`

Repris de `spec_ressenti_minimal.md` (v1.0, §4), sans changement :

```json
{
  "arret_impact": { "base_ms": 80, "bonus_ms": 40, "part_pv_pleine": 0.5 },
  "tremblement": { "base_px": 2, "facteur_px": 20, "plafond_px": 12, "duree_ms": 180 },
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
  "mouvement_reduit": { "tremblement": false, "zoom": false, "respiration": false, "clignotement_opacite": 0.5 },
  "sons": { "touche": "sons/touche.mp3", "manque": "sons/manque.mp3", "blessure": "sons/blessure.mp3", "ko": "sons/ko.mp3",
            "volume": 0.8, "max_simultanes": 2, "delai_relance_ms": 80 }
}
```

## 7. `textes_combat.json` (provisoires)

Textes **destinés au jeu** (voix factuelle du prototype ; la voix du Doc viendra en 2.1 à 2.3). Variables entre accolades.

```json
{
  "accueil": {
    "titre": "Crétacé Noir — prototype de combat",
    "avertissement": "Jeu réservé aux adultes. Humour noir et violence animale réaliste, représentée de façon stylisée. Graphismes provisoires.",
    "bouton": "J'ai compris",
    "exporter_journal": "Exporter le journal",
    "effacer_journal": "Effacer le journal"
  },
  "choix": {
    "titre": "Choisis ton dinosaure",
    "stegosaurus": "Stégosaure · Cuirassé. Encaisse, frappe lentement. Flanc blindé, gorge exposée.",
    "ornitholestes": "Ornitholestes · Rapide. Esquive, harcèle. Rien ne le protège, sauf ses jambes."
  },
  "rencontre": "Un {espece} sauvage surgit.",
  "ordre": "Ordre : ① {premier} ({agi1}) · ② {second} ({agi2})",
  "type": { "avantage": "Avantage de type (× 1,25)", "desavantage": "Désavantage (× 0,80)", "neutre": "Neutre" },
  "zone_etat": { "blindee": "blindée", "vulnerable": "vulnérable", "normale": "" },
  "zone_a_choisir": "Choisis une zone à viser",
  "apercu": "{cout} end · touche {pct} % · {degats} dégâts · {effet}",
  "effets": {
    "sous_seuil": "pas de blessure (moins de 20 % des PV)",
    "tirage": "blessure 40 % : {blessure}",
    "boiterie_garantie": "boiterie garantie",
    "deja_present": "{blessure} déjà présente : sans effet",
    "signature_zone": { "saignement": "saignement garanti", "fracture": "fracture garantie", "boiterie": "boiterie garantie" },
    "plaie": " + plaie perforante"
  },
  "souffler": "Souffler : + {gain} → {total}",
  "fuir": "Fuir",
  "fuite_coup_gratuit": "Coup gratuit avant la fuite : jusqu'à {degats_max} dégâts",
  "fuite_couteuse": "Fuite coûteuse : tu peux être mis K.O.",
  "confirmer_fuite": "Confirmer la fuite",
  "retour": "Retour",
  "grise": {
    "endurance": "{cout} d'endurance requis, tu en as {endurance}",
    "boiterie": "Fuite impossible : tu boites"
  },
  "telegraphe": "{espece_defini_maj} s'apprête à : {signature}. Elle frappera au prochain tour, {zone_a}. Effet : {effet}.",
  "telegraphe_court": "{signature}, {zone}, dans 1 tour",
  "annonce_annulee": "{signature} annulée : {raison}",
  "journal": {
    "touche": "{attaquant} vise {zone} : touché ({pct} %). {degats} dégâts.",
    "manque": "{attaquant} vise {zone} : manqué ({pct} %).",
    "blessure": "{cible} : {blessure}.",
    "souffle": "{acteur} souffle (+ {gain} d'endurance).",
    "saignement": "Saignement : − {degats} PV ({cible}).",
    "fuite_joueur": "Tu prends la fuite.",
    "fuite_adversaire": "{espece_defini_maj} s'enfuit.",
    "ko": "{cible} est hors de combat."
  },
  "fin": {
    "victoire": "Victoire",
    "defaite": "Défaite",
    "fuite_joueur": "Tu as fui",
    "fuite_adversaire": "L'animal s'est enfui",
    "ko_fuite": "Mis K.O. pendant la fuite",
    "recap": "{tours} tours · dégâts infligés {inf} · subis {sub} · attaques touchées {t} sur {n} (chance moyenne affichée {pct} %)",
    "blessures_restantes": "Blessures qui resteraient jusqu'aux soins : {liste}",
    "plaie": "Plaie perforante : risque d'infection si non soignée.",
    "nouveau": "Nouveau combat",
    "arreter": "Arrêter"
  },
  "zones": { "gorge": "la gorge", "flanc": "le flanc", "pattes": "les pattes" },
  "zones_a": { "gorge": "à la gorge", "flanc": "au flanc", "pattes": "aux pattes" },
  "blessures": { "saignement": "saignement", "fracture": "fracture", "boiterie": "boiterie", "plaie_perforante": "plaie perforante" }
}
```

**Accords et articles :** les noms d'espèces portent leur article (`nom_defini` : « le Stégosaure », « l'Ornitholestes ») pour éviter « L'Stégosaure » ; les effets garantis ont un texte par blessure pour l'accord (« saignement garanti », « fracture garantie »). la zone précédée de « à » a sa propre liste (`zones_a` : « à la gorge », « au flanc », « aux pattes ») ; aucune contraction n'est calculée dans le code.

**Phrase de l'Ornitholestes au choix :** « Rien ne le protège, sauf ses jambes » est une note d'humour sec, conforme au ton ; à revoir en 2.3 avec le reste des textes.
