# Chronique des Enfers : le conte de la sorcière

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le jeu existe en chinois simplifié, chinois traditionnel, anglais, japonais, français, russe et espagnol. Sauf le chinois simplifié, les textes viennent du portage, et aucun locuteur natif ne les a relus. Les noms de menus ci-dessous sont les noms anglais.

Version : 0.1.24

État du portage : portage terminé (2026-12-27). Le dernier test de jeu n'est pas fait.

## Où jouer

Jouez dans le navigateur, ou téléchargez la version pour Windows, macOS, Linux ou Android.

- Ordinateur : utilisez un clavier, une manette ou la souris seule.
- Téléphone et tablette : utilisez les boutons à l'écran. Vous n'avez pas besoin d'un clavier. Nous l'avons essayé seulement dans une simulation de téléphone sur ordinateur.
- Le navigateur garde vos sauvegardes. Si vous effacez les données du navigateur, vous les perdez.
- Au premier lancement, le jeu prend la langue du navigateur. Pour la changer, utilisez « Language » sur la page des réglages.

## Téléchargement et installation

Téléchargez un paquet en haut de la page du jeu ou sur la page de la version sur GitHub. Cette page a aussi `SHA256SUMS.txt` pour vérifier le fichier.

### Navigateur

- Jouez dans le navigateur, sans installation. Le navigateur doit prendre en charge WebGL2.
- `mojie-0.1.24-web.zip` contient les fichiers web. Placez-les sur un serveur web statique.
- Vérifié seulement dans Chrome sur un ordinateur. Pas vérifié sur un vrai téléphone, Safari ou Firefox.

### Windows

1. Téléchargez `mojie-0.1.24-windows.zip` et décompressez-le.
2. Lancez `project-2.exe`.
3. Le programme n'est pas signé. Si SmartScreen s'affiche, cliquez sur « Informations complémentaires », puis sur « Exécuter quand même ».

Nous ne l'avons pas lancé sur un ordinateur Windows avant cette publication.

### macOS

1. Téléchargez `mojie-0.1.24-macos.zip` et décompressez-le.
2. Ouvrez l'application.
3. L'application n'est ni signée ni notariée. Si macOS la bloque, ouvrez « Réglages Système », puis « Confidentialité et sécurité », et cliquez sur « Ouvrir quand même ».

Elle prend en charge Intel (macOS 10.13 ou plus récent) et les puces Apple (macOS 11 ou plus récent). Elle a démarré sur un Mac lors de la création du paquet. Le premier lancement après téléchargement n'a pas été testé.

### Linux

Choisissez le paquet selon votre processeur.

1. Pour x64 (Intel, AMD), téléchargez `mojie-0.1.24-linux.zip`. Pour ARM64, téléchargez `mojie-0.1.24-linux_arm64.zip`.
2. Décompressez-le.
3. Lancez `./project-2.x86_64`. Pour ARM64, lancez `./project-2.arm64`.
4. Le programme n'est pas signé. S'il ne démarre pas, ajoutez le droit d'exécution avec `chmod +x`.

Nous n'y avons pas joué sur un bureau Linux avant cette publication.

### Android

1. Téléchargez `mojie-0.1.24-android.apk`.
2. Quand le système le demande, autorisez les applications de sources inconnues.
3. Installez-le.

Il faut Android 7.0 ou plus récent. Le paquet est signé avec une clé de débogage. Si la clé change plus tard, vous devrez d'abord supprimer l'ancienne version. Cela supprime les sauvegardes : exportez-les avant.

Cette version n'a pas été testée sur un appareil réel. Il n'y a pas de paquet iOS.

## Commandes

| Action | Clavier | Manette | Tactile |
|---|---|---|---|
| Se déplacer, déplacer le curseur | Flèches, ou W A S D | Croix, ou stick gauche | Croix directionnelle |
| Attaquer, valider | Espace, Z, J | A | Grand bouton |
| Ouvrir le menu du jeu, valider | Entrée, Entrée du pavé numérique | Start | Bouton menu |
| Retour. Sur une carte, ouvre le menu payant (gratuit dans cette version) | Échap, X, Retour arrière | B | Bouton retour |
| Compétences 1, 3, 7, 9 | Touches 1, 3, 7, 9 (aussi au pavé numérique) | X, Y, gâchettes hautes gauche et droite | Quatre boutons |
| Objet rapide 1 | Q, * | Enfoncer le stick gauche | Bouton * |
| Objet rapide 2 | E, # | Enfoncer le stick droit | Bouton # |
| Vitesse (1× à 4×) | Tab | Aucune par défaut | Bouton vitesse |
| Réglages du portage | F10 | Gâchette gauche | « Settings » au menu titre ou dans l'onglet « System » |
| Sauvegarde rapide, page des sauvegardes, chargement rapide | F5, F6, F9 | « Saves » sur la page des réglages | « Settings », puis « Saves » |
| Plein écran | F11 | « Fullscreen » sous « Display » | « Fullscreen » sous « Display » |

Souris (on peut jouer à la souris seule) :
- Maintenez le bouton gauche pour marcher vers le pointeur. Cliquez deux fois pour courir.
- Cliquez avec le bouton droit, ou sur votre héros, pour attaquer et parler.
- Cliquez sur un emplacement de compétence ou d'objet pour l'utiliser. Cliquez sur l'icône en bas à gauche pour ouvrir le menu.
- Dans les menus et les dialogues, le bouton gauche choisit, la molette déplace le curseur et le bouton droit revient en arrière. Les cases et les options de « System » demandent deux clics.
Vous pouvez changer les touches et les boutons dans « Key bindings... », sur la page des réglages. Sur un téléphone, cet élément s'affiche seulement après l'usage d'un vrai clavier ou d'une manette.
« How to play », sur la page des réglages, donne les touches actuelles.
« Touch controls » est sur « Auto » par défaut. Un ordinateur sans écran tactile n'affiche pas les boutons tactiles. Pour les afficher, choisissez « On ».
Les commandes à la manette n'ont pas été testées avec une vraie manette.

## Image

« Display mode », sous « Display » sur la page des réglages, propose trois choix :

- « Classic » : l'image 240×320 de l'original.
- « Widescreen » : une fenêtre plus large montre une plus grande partie de la carte.
- « HD » : la même vue que l'écran large, avec des images 4× et une police vectorielle.

Pendant les scènes de l'histoire, l'écran large et la HD montrent aussi l'image à la taille d'origine, entourée de noir.

## Accessibilité

Ces deux réglages sont désactivés par défaut. Activez-les sur la page des réglages.

- Attaque automatique : appuyez une fois sur la touche d'attaque pour attaquer sans arrêt. Quand le héros est immobile, appuyez de nouveau pour arrêter.
- Mode lent : le jeu tourne à la moitié de la vitesse.

## Packs de contenu et défis

- « Content packs », sur la page des réglages, a 4 réglages, tous désactivés par défaut : équipement et objets, compétences, monstres d'élite et mode difficile.
- Un réglage prend effet à la prochaine nouvelle partie. Une sauvegarde chargée garde ses propres packs.
- « Challenges and records », sur la page des réglages, contient les revanches, les défis, le bestiaire, les succès et le résumé de l'histoire.
- Le mode difficile n'a pas de résurrection sur place. Sauvegardez souvent.

## Sauvegardes

- « Continue », dans le menu titre, charge la sauvegarde d'origine.
- Avant le premier usage de « Quick Save », dans l'onglet « System », vous devez confirmer. C'est gratuit.
- Le portage a aussi 3 emplacements manuels et 1 automatique. F6 ouvre la page des sauvegardes. Chaque emplacement montre une vignette, le nom de la carte, le niveau et le temps de jeu.
- F5 sauvegarde dans l'emplacement actuel. F9 charge l'emplacement actuel.
- Après un chargement, le héros est à l'endroit par lequel il est entré sur la carte actuelle.
- Le portage sauvegarde seul quand vous entrez dans une nouvelle carte, à intervalles, et quand la fenêtre perd le focus. Vous pouvez désactiver « Autosave » sur la page des réglages.
- Sur la page de chargement, vous pouvez exporter, importer et supprimer des sauvegardes. Validez une deuxième fois pour remplacer une sauvegarde sur la page de sauvegarde, pour importer dans un emplacement occupé ou pour supprimer.

## Problèmes connus

- Le dernier test de jeu complet n'est pas fait.
- La question sur le son au démarrage s'affiche en chinois. Nous l'avons vu dans un navigateur en japonais.
- Navigateur de téléphone : il est possible que le clavier du système ne s'affiche pas quand vous nommez le héros. Vous pouvez garder le nom par défaut. Cela n'a pas été essayé sur un vrai téléphone.
- Safari, iPhone, iPad et les vrais téléphones n'ont pas été testés.
- Au chapitre 31, vous devez porter trois objets de collection et le sac peut être trop petit. Ouvrez « System » dans le menu du jeu, puis « Game Cheats », puis « Bigger Item Bag » (gratuit dans cette version). Le jeu affiche un conseil quand la place va manquer.
- Une sortie, vers la fin du jeu, mène à une carte que l'on ne peut pas quitter. L'original fait de même. Le portage n'écrit plus de sauvegarde automatique sur cette carte. Chargez une sauvegarde automatique antérieure ou un emplacement manuel.
- Dans certaines scènes, l'image se fige si un monstre barre le chemin. L'original fait de même. Activez « Let stuck cutscenes continue » sur la page des réglages.

## Historique des versions

### 0.1.24 (2027-01-02)
- Licences et « À propos » réécrits : le code du portage est sous MIT, les ressources d'origine restent à leurs ayants droit.

### 0.1.23 (2026-12-29)
- Ajout du chinois traditionnel, du japonais, du français, du russe et de l'espagnol. Le jeu a maintenant sept langues.
- La musique de fond a été refaite.
- Compatibilité des sauvegardes : non confirmée

### 0.1.22 (2026-12-28)
- L'écran titre affiche le numéro de version en haut à droite.
- Le démarrage n'affiche plus la page qui conseillait de jouer discrètement.
- Les portraits et les personnages du mode HD sont refaits.
- La page des touches montre et modifie les boutons de la manette. Quand une manette est connectée, vous pouvez ouvrir la page de la manette.
- Le texte anglais de l'interface a été relu.
- Compatibilité des sauvegardes : non confirmée

### 0.1.21 (2026-12-27)
- Portage terminé. À partir de cette version, ce site propose des téléchargements pour Windows, macOS, Linux et Android.
- 4 packs de contenu désactivés par défaut : équipement et objets, compétences, monstres d'élite et mode difficile.
- Revanches contre les boss, enchaînements de boss, défis par vagues et défis avec restrictions.
- Bestiaire, succès et résumé de l'histoire.
- Sur ordinateur, on peut jouer à la souris seule.
- La question sur le son, au démarrage, indique la touche à presser.
- La page des réglages a des catégories. « Settings », au menu titre et dans l'onglet « System », l'ouvre. Le coin de l'écran n'a plus de bouton.
- Au clavier et à la manette, les deux objets rapides affichent les noms des touches de l'appareil.
- Texte anglais relu.
- En anglais, l'écran titre affiche le titre en anglais : « Netherworld Chronicle: The Witch's Tale ».
- Correction de la reprise de la musique après un arrêt, et de son volume.
- Correction de la saisie du nom du héros.
- Correction du changement de langue avec une page ouverte.
- Correction du héros qui continuait à marcher après le relâchement de la souris.
- Compatibilité des sauvegardes : non confirmée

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
- Le portage n'écrit plus de sauvegarde automatique sur la carte que l'on ne peut pas quitter.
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
- La musique boucle désormais sans blanc. Le son des coups est moins fort.
- Certaines tuiles de premier plan n'apparaissent plus sur l'écran noir d'une scène.

### 0.1.0 à 0.1.2 (2026-12-14)
- Premiers paquets. Nouvelle icône. La version web démarre dans un navigateur.

## Licences tierces

Godot (MIT) et les composants tiers du moteur, les polices Fusion Pixel 12px et LXGW WenKai (SIL OFL 1.1), la banque de sons GeneralUser GS et des bibliothèques d'exécution (Apache 2.0, MIT). Le code écrit pour le portage est sous licence MIT. Le contenu d'origine ne l'est pas. Le texte complet est dans le jeu. Voir « About and licenses » sur la page des réglages.
