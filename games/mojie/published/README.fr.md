# Chronique du royaume démoniaque : le destin de la sorcière

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le titre et les noms français sont des traductions. Tout le texte du jeu est en chinois.

Version : 0.1.17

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
| Réglages du portage | F10 | Aucune | Engrenage |
| Sauvegarde rapide, page des sauvegardes, chargement rapide | F5, F6, F9 | Aucune | Engrenage, puis « 存档 » (Sauvegarde) |
| Plein écran | F11 | Aucune | Aucune |

Vous pouvez changer les touches et les boutons dans « 按键设置…… » (Réglage des touches), sur la page des réglages.
Un ordinateur de bureau n'affiche pas les boutons tactiles par défaut. Pour les afficher, mettez « 触屏操作 » (Commandes tactiles) sur « 开 » (Activé).

## Sauvegardes

- « 继续游戏 » (Continuer), dans le menu titre, charge la sauvegarde d'origine.
- Avant le premier usage de « 即时存储 » (Sauvegarde instantanée), dans l'onglet « 系统 » (Système), vous devez confirmer. C'est gratuit.
- Le portage a aussi 3 emplacements manuels et 1 automatique. F6 ouvre la page des sauvegardes.
- Sur la page de chargement, vous pouvez exporter et importer des fichiers de sauvegarde. Un import remplace l'emplacement choisi sans nouvelle demande.

## Problèmes connus

- Version web : si vous rechargez ou fermez la page quelques secondes après une sauvegarde, cette sauvegarde est perdue. Attendez plus de 10 secondes avant de fermer la page.
- Avec une manette seule, vous ne pouvez pas ouvrir la page des réglages du portage, ni appuyer sur les boutons des pages du portage. Utilisez un clavier ou le tactile.
- Version web : certains ou tous les boutons tactiles peuvent sortir de l'écran. Il est possible que vous ne puissiez pas jouer dans un navigateur de téléphone. Utilisez un ordinateur et un clavier. Ce problème n'a été vu qu'en simulation sur ordinateur, pas sur un vrai téléphone.
- Après un changement de « 触屏操作 » (Commandes tactiles), fermez la page des réglages et rouvrez-la. Le bouton « 虚拟按键…… » (Disposition tactile) apparaît alors.
- Après une entrée par « 继续游戏 » (Continuer), le temps de jeu de la page des sauvegardes repart de 0.
- Dans certaines scènes, l'image se fige si un monstre barre le chemin. Relancez le jeu et chargez votre sauvegarde. L'original fait de même.
- Certains noms de touches sont en anglais, par exemple `Kp 1` et `Asterisk`.

## Historique des versions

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

Godot (MIT) et la police Fusion Pixel 12px (SIL OFL 1.1). Les paquets de cette version ne contiennent pas le texte complet de ces licences.
