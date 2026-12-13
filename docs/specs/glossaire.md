# Glossaire — « Crétacé Noir » (POC)
 
*Tenu à jour par le Producteur. Les termes ne changent pas d'une spec à l'autre. Dernière mise à jour : 10 décembre 2026 (session P.2 : termes du prototype et du développement, D-066 à D-069). Avant : 9 décembre (termes de P.1, D-062 à D-065).*
 
## Caractéristiques (sur 100)
 
| Terme | Définition | Source |
|---|---|---|
| **Vigueur** | Détermine les points de vie : PV = Vigueur × 2 | Fiche v2.3 §6.2 |
| **Force** | Puissance des attaques (anciennement « Morsure ») | Fiche v2.3 §6.2 |
| **Agilité** | Ordre de jeu, esquive ; décide si une fuite coûte un coup gratuit (le plus lent le subit) | Fiche v2.3 §6.2, spec 1 R9 |
| **Carapace** | Réduit les dégâts reçus | Fiche v2.3 §6.2 |
| **Budget de points** | Somme des quatre caractéristiques, selon le rang : commun 200, alpha 260, boss 310 | Fiche v2.3 §6.2 |
 
## Combat
 
| Terme | Définition |
|---|---|
| **PV** | Points de vie |
| **Endurance** | Ressource de 10 points par dinosaure, régénérée de 3 par tour ; sert aux attaques |
| **Souffler** | Action qui passe le tour et récupère 5 points d'endurance (8 au total avec la régénération) |
| **Attaque basique** | Attaque coûtant 2 points d'endurance ; peut blesser si elle inflige au moins 20 % des PV max (tirage à 40 %) |
| **Attaque signature** | Attaque propre à l'espèce, coûtant 5 points d'endurance, dont l'effet dépend de l'espèce (D-050) ; celle de l'adversaire est annoncée un tour avant (télégraphe) |
| **Capacité** | Action propre à une espèce, distincte de sa signature, qui coûte 5 points d'endurance et ne fait pas de dégâts. Le Dryosaurus en a une : la Foulée de fuite (D-059) |
| **Fuite assurée (capacité)** | Capacité qui termine le combat sans vainqueur, à coup sûr (100 %), sans attaque gratuite de l'adversaire ; une fois par combat ; impossible contre le rival et l'alpha ; sort toute l'équipe, à condition que le dinosaure qui la possède soit actif (D-065) |
| **Foulée de fuite** | Nom provisoire de la capacité de fuite du Dryosaurus (D-059). À valider avec les textes de la phase 2 |
| **Ruade lourde** | Nom provisoire de la signature de dégâts du Dryosaurus (blessure de zone, puissance 10, précision + 10, D-059) |
| **Bonus de précision** | Précision ajoutée à la signature d'une espèce (Ornitholestes : +15 ; Dryosaurus : +10), plafonnée à 95 % |
| **Télégraphe** | Annonce d'une signature adverse **et de sa zone** au tour N, exécutée au tour N+1 à cette même zone, même si la cible a changé (D-052, D-063) : le joueur peut réagir (changer, souffler, attaquer, fuir) |
| **Bannière d'annonce** | Bandeau de l'écran de combat qui affiche le télégraphe : signature, zone, effet, « dans 1 tour » (repère de tours, pas un chronomètre) |
| **Zone** | Partie du corps visée : **gorge**, **flanc**, **pattes** |
| **Zone blindée** | Zone où la Carapace compte pour × 1,5 |
| **Zone vulnérable** | Zone où la Carapace compte pour × 0,85 (réglage 1.4-A, D-053) |
| **Zone de toucher** | Surface cliquable ou tactile d'une zone ; au moins 48 × 48 px CSS (D-065, R-019) |
| **Sélection en deux temps** | Mode de visée, sur ordinateur et sur mobile : le premier toucher choisit la zone et ouvre l'aperçu sans rien jouer ; le second, sur Basique ou Signature, confirme l'attaque (D-064) |
| **Aperçu** | Ligne affichée sur chaque bouton d'attaque avant confirmation : coût d'endurance, chance de toucher, dégâts exacts si l'attaque touche, effet de blessure (D-062) |
| **Rapide** | Type qui bat **Colosse** (esquive et harcèlement) |
| **Colosse** | Type qui bat **Cuirassé** (écrase et brise) |
| **Cuirassé** | Type qui bat **Rapide** (encaisse et contre) |
| **Avantage de type** | Dégâts × 1,25 (réglage 1.4-A, D-053) |
| **Désavantage de type** | Dégâts × 0,80 (réglage 1.4-A, D-053) |
| **Triangle à 52 % (remplacé)** | Ancienne cible du Dryosaurus contre le Diplodocus, mesurée avant D-056 ; remplacée par l'option B de D-059 |
| **Plafond de type × zone** | Le produit des deux multiplicateurs ne dépasse pas × 2,0 (D-044) |
| **Fuir** | Action qui termine le combat sans vainqueur ; **jamais tirée au hasard**. Si ton dinosaure est plus lent, l'adversaire lui porte d'abord une attaque basique gratuite (en plus de son action du tour, R-032). Impossible contre le rival et l'alpha, bloquée par la boiterie |
| **Fuite coûteuse** | Avertissement affiché quand le coup gratuit d'une fuite peut mettre ton dinosaure K.O. ; la fuite demande alors une confirmation |
| **Journal de combat** | Liste à l'écran des événements du combat, une ligne factuelle et chiffrée par événement |
| **Journal de partie** | Enregistrement automatique exporté pour le playtest (protocole §6) : combats lancés, tours, `temps_visee_s`, `erreurs_visee`, `temps_decision_s`, graines… Ne pas confondre avec le journal de combat |
| **Règle spéciale** | Comportement conditionnel propre à un dinosaure, défini dans les données (ex. frénésie de l'Allosaurus) |
| **Frénésie** | Règle spéciale de l'Allosaurus : sous 50 % de PV, Force × 1,25 et Agilité × 0,85, une fois par combat |
 
## Ressenti (game feel)
 
| Terme | Définition |
|---|---|
| **Arrêt sur impact** | Pause de 80 à 120 ms de l'animation quand une attaque touche, selon la part des PV retirés (en anglais : hit-stop) |
| **Tremblement** | Secousse de la zone des dessins après l'impact, de 2 à 12 px selon la part des PV retirés ; le panneau d'actions ne tremble jamais |
| **Barre fantôme** | Partie claire de la barre de PV qui rattrape la nouvelle valeur en 400 ms, pour montrer la perte |
| **Mouvement réduit** | Respect de la préférence « réduire les animations » de l'appareil : tremblement, zoom et respiration coupés. Ce n'est pas un réglage d'intensité (D-023) |
| **Respiration** | Légère animation de repos des dessins (× 1,02, période 2,4 s), pour qu'ils semblent vivants |
 
## Blessures
 
| Terme | Effet |
|---|---|
| **Blessure de zone** | Blessure appliquée selon la zone visée : gorge → saignement, flanc → fracture, pattes → boiterie |
| **Saignement** | Perte de PV à chaque tour (4 % des PV max, 3 tours ; deux au plus) ; s'arrête à la fin du combat (D-053) |
| **Saignement profond** | Saignement de l'Allosaurus : 10 % des PV max par tour, 3 tours |
| **Boiterie** | Agilité réduite (× 0,75), régénération − 1, fuite bloquée ; persiste jusqu'aux soins |
| **Boiterie garantie** | Boiterie appliquée sans tirage par une attaque basique aux pattes (D-053) ; bloque la fuite, sauf la capacité de fuite du Dryosaurus (D-056) |
| **Fracture** | Force réduite (× 0,75) ; persiste jusqu'aux soins |
| **Plaie perforante** | Plaie de la signature du Stégosaure ; si elle n'est pas soignée à la fin du combat, elle déclenche une infection (pas dans le prototype : combats indépendants, D-068) |
| **Infection** | PV max réduits (× 0,85, puis × 0,70) ; s'aggrave si on ne soigne pas au camp |
| **Étourdissement** | Le dinosaure perd sa prochaine action, puis est immunisé un tour (signature du Diplodocus) |
| **Blessure grave** | Dinosaure à 0 PV en mode Normal : hors de combat, reprise à 50 % des PV max jusqu'aux soins |
| **Cicatrice** | Trace visible sur la fiche du dinosaure après un combat |
 
## Croissance
 
| Terme | Définition |
|---|---|
| **Œuf** | Stade initial, obtenu par vol de nid |
| **Juvénile** | Caractéristiques × 0,6 |
| **Adulte** | Caractéristiques × 1 |
| **Vétéran** | Bonus après plusieurs victoires |
| **Rang** | Commun, alpha, boss (détermine le budget de points) |
 
## Capture
 
| Terme | Définition |
|---|---|
| **Pistage** | Lecture des indices (empreintes, branches cassées, traces) avant la rencontre |
| **Indice** | Information sur l'espèce, la taille ou le poids |
| **Fourchette d'estimation** | Intervalle affiché au joueur (ex. « entre 3 et 5 tonnes ») ; se resserre avec le niveau de savoir |
| **Dose** | Quantité de tranquillisant choisie |
| **Fenêtre de dose sûre** | Plage de doses qui endort sans tuer ni réveiller ; se réduit quand l'animal est blessé |
| **Surdose** | Dose excessive : l'animal meurt (dépouille vendable, réputation touchée) |
| **Réveil** | Dose insuffisante : l'animal se réveille pendant le transport et force un nouveau combat |
| **Nid** | Lieu où se trouvent les œufs |
| **Retour des parents** | Risque qui augmente avec chaque œuf volé |
 
## Exploration et carnet
 
| Terme | Définition |
|---|---|
| **Carnet du naturaliste** | Collection de savoir du joueur : une fiche par espèce, qui progresse sur 4 niveaux (D-033, D-034) ; 20 déblocages dans le POC (D-057) |
| **Niveau de savoir** | Niveau d'une fiche du carnet : 0 **Silhouette**, 1 **Traces identifiées**, 2 **Observé**, 3 **Étudié de près** (règles à calibrer en 1.5) |
| **Collection de savoir** | Collection où observer fait progresser, par opposition à la collection de possession (seule la capture compte) |
| **Lieu à découvrir** | Endroit du Morrison (point d'eau, carcasse, nid, gisement de plantes…) qui donne un indice ou déclenche une rencontre ; 5 à 6 dans le POC |
| **Retour carnet** | Retour volontaire du joueur vers un lieu ou une fiche incomplète ; mesuré dans le journal de partie (`retour_carnet`) |
| **Observer** | Action de regarder l'animal sans se faire repérer, qui fait avancer le carnet sans engager de combat |
 
## Profil moral
 
| Terme | Définition |
|---|---|
| **Compassion, Cupidité, Cruauté** | Les trois jauges du profil |
| **Libérateur** | Profil issu de la Compassion dominante |
| **Braconnier cynique** | Profil issu de la Cupidité dominante |
| **Prédateur** | Profil issu de la Cruauté dominante |
| **Dilemme** | Situation concrète avec options et effets sur les jauges |
| **Loyauté** | Note de 0 à 100 par dinosaure ; sous 30, refus possible d'un ordre ; sous 10, fuite au camp suivant |
| **Modificateur de profil** | Coefficient appliqué à l'économie selon le profil (valeur neutre 1,0) |
 
## Personnages et contenu
 
| Terme | Définition |
|---|---|
| **Le Doc** | Vétérinaire véreux, commentateur et marchand du camp (voix du jeu) |
| **Le rival** | Braconnier concurrent qui apparaît deux fois dans le POC |
| **Alpha** | Dinosaure de rang alpha, avec une règle spéciale (Allosaurus dans le POC) |
| **Dex** | Nom de l'écran 7 : silhouettes à compléter et fiches scientifiques du carnet du naturaliste. Dans l'interface, le Dex et le carnet ne forment qu'un seul écran. Les hypothèses et les discordances y sont signalées (D-051) |
| **Épilogue** | Fin courte, une des trois variantes selon le profil |
| **Camp** | Lieu de repos : soins, croissance, vente, achats, Dex et carnet |
| **Morrison** | Zone unique du POC (Jurassique supérieur, environ 150 millions d'années) |
| **Messages de mort** | Textes annonçant la mort d'un animal (surdose, achèvement). Une seule version dans le POC (D-023) |
 
## Plateforme, langue et public
 
| Terme | Définition |
|---|---|
| **Ordinateur et mobile** | Les deux plateformes du POC, dans le navigateur (D-021) |
| **Mise en page souple** | Affichage qui s'adapte à la taille de l'écran (colonne sur mobile) sans réécrire l'interface |
| **Avertissement de lancement** | Écran qui précise le ton et le public adulte avant de jouer. Seul réglage de ce type dans le POC : pas de réglage d'intensité (D-023) |
| **Textes en JSON** | Tous les textes du jeu sont dans des fichiers séparés du code, en français (D-022) ; une traduction future ne demande pas de modifier le code |
| **Public adulte** | Le jeu s'adresse uniquement aux adultes (D-035) |
 
## Prototype et développement
 
| Terme | Définition |
|---|---|
| **Prototype** | Version jouable du combat seul (étape 1 de la fiche v2) : Stégosaure et Ornitholestes adultes, un dinosaure par camp, graphismes provisoires, ordinateur et mobile (D-066) |
| **Combats indépendants** | Dans le prototype, chaque combat repart à PV et endurance pleins, sans blessure ; aucune blessure ne persiste d'un combat à l'autre (D-068) |
| **Rencontre** | Écran du prototype qui annonce l'adversaire sauvage tiré au sort avant le combat (« Un Ornitholestes sauvage surgit. », D-068) |
| **Pack de relais** | Dossier qui permet à Claude Code de développer sans poser de question : périmètre, conventions, architecture, données, backlog, plan de tests (`relais_prototype/`, D-069) |
| **Moteur pur** | Partie du code qui calcule le combat sans rien savoir du navigateur : mêmes entrées, mêmes sorties (`resoudreTour`, `apercuAttaque`, `choisirActionIA`) |
| **Graine** | Nombre de départ du générateur aléatoire. La **graine de session** est fixée à l'ouverture du jeu ; la **graine de combat** en découle. Les deux sont écrites dans le journal de partie pour rejouer un combat à l'identique |
| **Parité statistique** | Vérification que le moteur JavaScript se comporte comme le simulateur Python : valeurs exactes pour les calculs déterministes, taux de victoire et durées à ± 2,5 points sur 4 000 combats (D-069, R-033) |
| **Politique `ai`** | Comportement simulé de l'adversaire (R35 à R38), appliqué aux deux camps pour la mesure symétrique des équilibres |
| **Joueur glouton** | Comportement simulé d'un joueur qui choisit toujours la meilleure option immédiate, sans annonce ni fuite ; sert à estimer ce que vivra un bon joueur |
| **Go / no-go** | Décision à la fin du prototype : continuer ou retravailler le combat |
| **Testeur n°X** | Désignation d'un testeur dans les documents (Testeur n°1, n°2…) ; Pierre tient la liste nominative à part (D-032) |
 
## Modes et produit
 
| Terme | Définition |
|---|---|
| **Mode Normal** | Mode du POC : pas de mort définitive |
| **Mode Sauvage** | Mode après POC : mort définitive possible |
| **Les cinq moteurs de plaisir** | « Encore un combat », « la bonne dose », « mon dinosaure a une histoire », « mon profil, mes choix », « le carnet se remplit » |
| **POC** | Périmètre de cette première version jouable |
| **Après POC** | Hors périmètre, à traiter après validation de la boucle |
 