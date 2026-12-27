# Chronique du royaume démoniaque : le destin de la sorcière

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le jeu existe en chinois et en anglais, pas en français. Le texte anglais vient du portage, et aucun locuteur natif ne l'a relu. Le titre et les noms français sont des traductions. Les noms de menus ci-dessous sont les noms anglais.

Version : 0.1.20

État du portage : aperçu, portage en cours.

## Où jouer

Ce site propose seulement la version navigateur. Les paquets pour chaque plateforme viendront quand le portage sera terminé.

- Ordinateur : utilisez un clavier ou une manette.
- Téléphone et tablette : utilisez les boutons à l'écran. Vous n'avez pas besoin d'un clavier. Nous l'avons essayé seulement dans une simulation de téléphone sur ordinateur.
- Le navigateur garde vos sauvegardes. Si vous effacez les données du navigateur, vous les perdez.
- Au premier lancement, le jeu prend la langue du navigateur. Pour la changer, utilisez « Language » sur la page des réglages.

## Commandes

| Action | Clavier | Manette | Tactile |
|---|---|---|---|
| Se déplacer, déplacer le curseur | Flèches, ou W A S D | Croix, ou stick gauche | Croix directionnelle |
| Attaquer, valider | Espace, Z, J | A | Grand bouton |
| Ouvrir le menu du jeu, valider | Entrée, Entrée du pavé numérique | Start | Bouton menu |
| Retour. Sur une carte, ouvre le menu payant (gratuit dans cette version) | Échap, X, Retour arrière | B | Bouton retour |
| Compétences 1, 3, 7, 9 | Touches 1, 3, 7, 9 (aussi au pavé numérique) | X, Y, gâchettes hautes gauche et droite | Quatre boutons |
| Objet rapide * | Q, * | Enfoncer le stick gauche | Bouton * |
| Objet rapide # | E, # | Enfoncer le stick droit | Bouton # |
| Vitesse (1× à 4×) | Tab | Aucune par défaut | Bouton vitesse |
| Réglages du portage | F10 | Gâchette gauche | Engrenage |
| Sauvegarde rapide, page des sauvegardes, chargement rapide | F5, F6, F9 | « Saves » sur la page des réglages | Engrenage, puis « Saves » |
| Plein écran | F11 | « Fullscreen » sur la page des réglages | « Fullscreen » sur la page des réglages |

Souris : la molette déplace le curseur du menu. Le bouton droit revient en arrière.
Vous pouvez changer les touches et les boutons dans « Key bindings... », sur la page des réglages. Sur un téléphone, cet élément s'affiche seulement après l'usage d'un vrai clavier ou d'une manette.
« Controls », sur la page des réglages, donne les touches actuelles.
« Touch controls » est sur « Auto » par défaut. Un ordinateur sans écran tactile n'affiche pas les boutons tactiles. Pour les afficher, choisissez « On ».
Les commandes à la manette n'ont pas été testées avec une vraie manette.

## Image

« Display », sur la page des réglages, propose trois choix :

- « Classic » : l'image 240×320 de l'original.
- « Widescreen » : une fenêtre plus large montre plus de carte.
- « HD » : la même vue que l'écran large, avec des images 4× et une police vectorielle.

Pendant les scènes de l'histoire, l'écran large et la HD montrent aussi l'image à la taille d'origine, entourée de noir.

## Accessibilité

Ces deux réglages sont désactivés par défaut. Activez-les sur la page des réglages.

- Attaque automatique : touchez une fois le bouton d'attaque pour attaquer sans arrêt. Quand le héros est immobile, touchez de nouveau pour arrêter.
- Mode lent : le jeu tourne à la moitié de la vitesse.

## Sauvegardes

- « Continue », dans le menu titre, charge la sauvegarde d'origine.
- Avant le premier usage de « Quick Save », dans l'onglet « System », vous devez confirmer. C'est gratuit.
- Le portage a aussi 3 emplacements manuels et 1 automatique. F6 ouvre la page des sauvegardes. Chaque emplacement montre une vignette, le nom de la carte, le niveau et le temps de jeu.
- F5 sauvegarde dans l'emplacement actuel. F9 charge l'emplacement actuel.
- Après un chargement, le héros est à l'endroit où vous êtes entré dans la carte actuelle.
- Le portage sauvegarde seul quand vous entrez dans une nouvelle carte, à intervalles, et quand la fenêtre perd le focus. Vous pouvez désactiver « Autosave » sur la page des réglages.
- Sur la page de chargement, vous pouvez exporter, importer et supprimer des sauvegardes. Validez une deuxième fois pour remplacer une sauvegarde sur la page de sauvegarde, pour importer dans un emplacement occupé ou pour supprimer.

## Problèmes connus

- Navigateur de téléphone : il est possible que le clavier du système ne s'affiche pas quand vous nommez le héros. Vous pouvez garder le nom par défaut. Cela n'a pas été essayé sur un vrai téléphone.
- Safari, iPhone, iPad et les vrais téléphones n'ont pas été testés.
- Au chapitre 31, vous devez porter trois objets de collection et le sac peut être trop petit. Ouvrez « System » dans le menu du jeu, puis « Game Cheats », puis « Bigger Item Bag » (gratuit dans cette version). Le jeu affiche un conseil quand la place manque.
- Une sortie, vers la fin du jeu, mène à une carte que l'on ne peut pas quitter. L'original fait de même. Le portage n'écrit pas de sauvegarde automatique sur cette carte. Chargez une sauvegarde automatique antérieure ou un emplacement manuel.
- Dans certaines scènes, l'image se fige si un monstre barre le chemin. L'original fait de même. Activez « Let stuck cutscenes continue » sur la page des réglages.

## Historique des versions

### 0.1.20 (2026-12-26)
- Nouvelle version anglaise. Au premier lancement, le jeu prend la langue du système. Vous pouvez la changer sur la page des réglages.
- Nouvel élément « More Games » au menu titre. Il ouvre la page web de ce projet de portage.
- Nouveau : attaque automatique et mode lent, désactivés par défaut.
- Nouvelle option de limite d'images par seconde.
- Dans la version web, « Exit » recharge maintenant la page.
- Dans les navigateurs de téléphone et de tablette, les boutons de la page des réglages sont plus grands.
- Corrigé : dans la version web, des boutons tactiles sortaient de l'écran après une rotation du téléphone ou un changement de taille de la fenêtre.
- Corrigé : dans la version web sur iPad, la page des réglages ne s'ouvrait plus après la désactivation des commandes tactiles.
- Corrigé : une encoche ou la barre de gestes couvrait des pages du portage.
- Le portage n'écrit pas de sauvegarde automatique sur la carte que l'on ne peut pas quitter.
- Le jeu affiche un conseil quand le sac est presque trop petit pour les objets de collection.
- Ce site propose la version navigateur à partir de cette version.
- Compatibilité des sauvegardes : non confirmée

### 0.1.19 (2026-12-25)
- Corrigé : dans la version Android, une touche de volume, de sourdine, de lecture du casque ou la touche retour faisait apparaître le bouton de réglage des touches sur la page des réglages.
- Compatibilité des sauvegardes : non confirmée

### 0.1.18 (2026-12-25)
- Nouvelles images : écran large et HD.
- Nouveau : mouvement fluide, contraste élevé, suppression des sauvegardes, aide des commandes et page des licences.
- Nouvelle option « Let stuck cutscenes continue », désactivée par défaut.
- Volumes séparés pour la musique et les effets. Banque de sons en option pour la musique.
- Avec une manette seule, la gâchette gauche ouvre la page des réglages, et les boutons des pages répondent.
- Corrigé : dans la version web, une sauvegarde était perdue si la page était rechargée trop tôt.
- Corrigé : une sauvegarde rapide juste après un chargement pouvait écraser la sauvegarde chargée.
- Corrigé : dans la version web aux tailles d'un téléphone, les boutons tactiles étaient mal placés.
- Corrigé : les couleurs de certaines cartes grises.
- Les vignettes des sauvegardes ne montrent plus l'engrenage ni les messages.
- Les paquets contiennent maintenant le texte complet des licences tierces.
- Compatibilité des sauvegardes : non confirmée

### 0.1.17 (2026-12-23)
- Tous les dialogues et textes s'affichent, sans carrés à la place de caractères manquants.
- Compatibilité des sauvegardes : non confirmée

### 0.1.16 (2026-12-23)
- La vitesse du jeu correspond à celle de l'original.
- Les fonctions payantes de l'original sont gratuites.
- Les scripts d'événements ont été comparés à ceux de l'original.

### 0.1.14 à 0.1.15 (2026-12-23)
- Nouvelle page de sauvegarde : 3 emplacements, 1 automatique et une petite image par emplacement.
- Export et import des fichiers de sauvegarde.
- Le jeu garde une copie de chaque sauvegarde et la vérifie.
- La publicité et la facturation par SMS de l'original sont supprimées.
- La version web se met en pause et sauvegarde quand sa fenêtre perd le focus.

### 0.1.12 à 0.1.13 (2026-12-22)
- Nouveaux boutons tactiles, page de réglages, page des touches et page de disposition tactile.
- Vitesse de jeu de 1x à 4x.
- La version web joue de nouveau la musique.

### 0.1.3 à 0.1.9 (2026-12-14 à 2026-12-15)
- La boucle musicale n'a plus de silence. Le son des coups est moins fort.
- Des tuiles de la carte n'apparaissent plus sur l'écran noir d'une scène.

### 0.1.0 à 0.1.2 (2026-12-14)
- Premiers paquets. Nouvelle icône. La version web démarre dans un navigateur.

## Licences tierces

Godot (MIT) et les composants tiers du moteur, les polices Fusion Pixel 12px et LXGW WenKai (SIL OFL 1.1), la banque de sons GeneralUser GS et des bibliothèques d'exécution (Apache 2.0, MIT). Le code écrit pour le portage est sous licence MIT. Le contenu d'origine ne l'est pas. Le texte complet est dans le jeu. Voir « About and licenses » sur la page des réglages.
