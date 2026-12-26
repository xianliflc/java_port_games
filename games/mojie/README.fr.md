# Chronique du royaume démoniaque : le destin de la sorcière

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le titre et les noms français sont des traductions. Tout le texte du jeu est en chinois.

Version : 0.1.19

État du portage : aperçu, portage en cours.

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
| Sauvegarde rapide, page des sauvegardes, chargement rapide | F5, F6, F9 | « 存档 » (Sauvegarde) sur la page des réglages | Engrenage, puis « 存档 » (Sauvegarde) |
| Plein écran | F11 | « 全屏 » (Plein écran) sur la page des réglages | « 全屏 » sur la page des réglages |

Souris : la molette déplace le curseur du menu. Le bouton droit revient en arrière.
Vous pouvez changer les touches et les boutons dans « 按键设置…… » (Réglage des touches), sur la page des réglages.
« 操作说明 » (Aide des commandes), sur la page des réglages, donne les touches actuelles.
« 触屏操作 » (Commandes tactiles) est sur « 自动 » (Automatique) par défaut. Un ordinateur sans écran tactile n'affiche pas les boutons tactiles. Pour les afficher, choisissez « 开 » (Activé).
Les commandes à la manette n'ont pas été testées avec une vraie manette.

## Image

« 画面 » (Image), sur la page des réglages, propose trois choix :

- « 经典 » (Classique) : l'image 240×320 de l'original. C'est le choix par défaut.
- « 宽屏 » (Écran large) : une fenêtre plus large montre plus de carte.
- « 高清 » (HD) : la même vue que l'écran large, avec des images 4× et une police vectorielle.

Pendant les scènes de l'histoire, l'écran large et la HD montrent aussi l'image à la taille d'origine, entourée de noir.

## Sauvegardes

- « 继续游戏 » (Continuer), dans le menu titre, charge la sauvegarde d'origine.
- Avant le premier usage de « 即时存储 » (Sauvegarde instantanée), dans l'onglet « 系统 » (Système), vous devez confirmer. C'est gratuit.
- Le portage a aussi 3 emplacements manuels et 1 automatique. F6 ouvre la page des sauvegardes. Chaque emplacement montre une vignette, le nom de la carte, le niveau et le temps de jeu.
- F5 sauvegarde dans l'emplacement actuel. F9 charge l'emplacement actuel.
- Après un chargement, le héros est à l'endroit où vous êtes entré dans la carte actuelle.
- Le portage sauvegarde seul quand vous entrez dans une nouvelle carte, à intervalles, et quand la fenêtre perd le focus. Vous pouvez désactiver « 自动存档 » (Sauvegarde automatique) sur la page des réglages.
- Sur la page de chargement, vous pouvez exporter, importer et supprimer des sauvegardes. Validez une deuxième fois pour remplacer une sauvegarde sur la page de sauvegarde, pour importer dans un emplacement occupé ou pour supprimer.

## Problèmes connus

- Version web : si vous tournez le téléphone ou changez la taille de la fenêtre pendant le jeu, certains boutons tactiles peuvent sortir de l'écran. Sauvegardez d'abord. Puis rechargez la page. Ce problème n'a été vu qu'en simulation sur ordinateur.
- Navigateur de téléphone : il est possible que le clavier du système ne s'affiche pas quand vous nommez le héros. Vous pouvez garder le nom par défaut. Cela n'a pas été essayé sur un vrai téléphone.
- Version Android : après une pression sur certaines touches multimédias d'un casque, la page des réglages peut encore montrer un bouton « 按键设置…… » (Réglage des touches) en plus.
- Version Android : les boutons tactiles ne vibrent pas. L'interrupteur de vibration n'a aucun effet.
- Téléphones : une encoche ou la barre de gestes peut couvrir le haut et le bas des pages des réglages, des touches, des sauvegardes et « À propos ».
- Version web sur iPad : après avoir mis « 触屏操作 » (Commandes tactiles) sur « 关 » (Désactivé), il est possible que vous ne puissiez plus ouvrir la page des réglages.
- Les quatre problèmes ci-dessus n'ont pas été essayés sur un vrai appareil.
- La version Android reste en mode portrait.
- Au chapitre 30, vous devez porter trois objets de collection et le sac peut être trop petit. Agrandissez d'abord le sac dans le menu payant (gratuit dans cette version).
- Une sortie, vers la fin du jeu, mène à une carte que l'on ne peut pas quitter. L'original fait de même. Après l'entrée, la sauvegarde automatique est sur cette carte. Chargez un emplacement manuel. Sauvegardez souvent dans un emplacement manuel.
- Dans certaines scènes, l'image se fige si un monstre barre le chemin. L'original fait de même. Activez « 过场卡住时放行 » (Laisser passer une scène bloquée) sur la page des réglages.

## Historique des versions

### 0.1.19 (2026-12-25)
- Corrigé : dans la version Android, une touche de volume, de sourdine, de lecture du casque ou la touche retour faisait apparaître le bouton « 按键设置…… » (Réglage des touches) sur la page des réglages.
- Compatibilité des sauvegardes : non confirmée

### 0.1.18 (2026-12-25)
- Nouvelles images : écran large et HD.
- Nouveau : mouvement fluide, contraste élevé, suppression des sauvegardes, aide des commandes et page des licences.
- Nouvelle option « 过场卡住时放行 » (Laisser passer une scène bloquée), désactivée par défaut.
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

Godot (MIT) et les composants tiers du moteur, les polices Fusion Pixel 12px et LXGW WenKai (SIL OFL 1.1), la banque de sons GeneralUser GS et des bibliothèques d'exécution (Apache 2.0, MIT). Le code écrit pour le portage est sous licence MIT. Le contenu d'origine ne l'est pas. Le texte complet est dans le paquet. Voir « 关于与许可 » (À propos et licences) sur la page des réglages.
