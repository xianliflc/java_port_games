# Héros du temps et de l'espace : la guerrière venue du futur

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le titre et les noms français sont des traductions. Le titre original est 时空英雄之穿越侠女传.

Version : 0.13.34

État du portage : aperçu, portage en cours.

## Commandes

| Action | Clavier | Manette | Tactile |
|---|---|---|---|
| Se déplacer, choisir dans les menus | Flèches, WASD, 2/4/6/8 | Croix, stick gauche | Non pris en charge |
| Attaquer, valider, page de dialogue suivante | Entrée, Espace, Z, 5 | A, Start | Non pris en charge |
| Retour, passer l'ouverture | Échap, X, Retour arrière | B | Non pris en charge |
| Renfort d'un clone (jauge de renfort pleine) | 1 | Non pris en charge | Non pris en charge |
| Attaque puissante (utilise la jauge de rage) | 3 | Non pris en charge | Non pris en charge |
| Réponse pour un coup final (général étourdi) | 1–9 | Non pris en charge | Non pris en charge |
| Sauvegarde rapide | F5 | Non pris en charge | Non pris en charge |
| Page des sauvegardes | F6 | Non pris en charge | Non pris en charge |
| Chargement rapide | F9 | Non pris en charge | Non pris en charge |

Au démarrage, le jeu pose une question sur le son. Cette version n'a pas de son.

## Problèmes connus

- Il n'y a pas de son.
- Seuls les niveaux 1 à 3 se terminent. Les niveaux suivants ne sont pas encore portés.
- Certaines entrées de menu affichent 尚未移植 (« pas encore porté »). Dans le menu principal, ce sont Aide et Réglages.
- Dans le menu avant un niveau, le choix du héros (选择武将) et les attributs (人物属性) affichent aussi 尚未移植.
- Quand vous choisissez une nouvelle partie (新的征途), le jeu annonce qu'il efface les sauvegardes. Les 3 emplacements manuels restent.
- Dans un niveau, Échap et les icônes du bas de l'écran n'ouvrent pas de menu.
- Certains coups n'ont pas tous les effets de l'original. Par exemple, l'attaque ultime n'a ni éclair noir et rouge ni grande image.
- La petite image de la sauvegarde automatique montre le menu avant le niveau, pas le champ de bataille.
- Une manette n'a pas de touches numériques : ni coups finaux ni attaques à touches numériques.
- Il n'y a pas de commandes tactiles. Vous ne pouvez pas vraiment jouer sur un téléphone.
- Nous n'avons exécuté que la version web. Les versions Windows, Linux, macOS et Android ne sont pas testées sur du matériel réel.

## Historique des versions

### 0.13.34 (2026-12-26)
- Le renfort d'un clone (touche 1) fonctionne : l'écran s'assombrit, un clone arrive et attaque.
- La force d'attaque du héros reprend la valeur d'origine. Elle est plus élevée qu'à la version précédente.
- Le moment des dialogues, des portails, de la caméra et des messages d'attente est plus proche de l'original.
- Un paquet Linux ARM64 est ajouté.
- Compatibilité des sauvegardes : non confirmée

### 0.13.33 (2026-12-25)
Cette partie inclut aussi les changements de la version 0.13.32.
- Vous pouvez terminer le niveau 3. Les généraux attaquent et la sortie fonctionne.
- Les généraux, les projectiles, les portails et la pluie du niveau 3 sont conformes à l'original.
- Le déplacement du héros est refait d'après l'original. Les portails, les arènes, la marche des ennemis et les attaques ultimes sont plus proches de l'original.
- L'entrée « À propos » (关于) du menu principal s'ouvre. Elle contient le texte complet des licences.
- Compatibilité des sauvegardes : non confirmée

### 0.13.31 (2026-12-25)
- Vous pouvez atteindre le niveau 3.
- Cette version ajoute la scène d'ouverture, l'écran titre et le menu principal.
- L'écran de combat affiche les barres de vie des ennemis, le compteur d'enchaînement, la flèche d'avance et des messages défilants.
- Il affiche aussi l'effet de montée de niveau et la marque d'un général étourdi.
- Compatibilité des sauvegardes : non confirmée

### 0.13.30 (2026-12-25)
- Vous pouvez jouer le niveau 1 du départ à la page de victoire avec le clavier seul.
- Nouveaux portails, interrupteurs, arène, ruée, enchaînements et coups finaux contre les généraux.

### 0.13.27 à 0.13.29 (2026-12-24)
- Après le niveau 1, le jeu continue au niveau 2 avec ses scènes d'histoire.
- Les dialogues de scène s'affichent, se tournent et se ferment.
- Deux pages de publicité de tiers au démarrage sont supprimées.
- Entrée, Espace, Z et les boutons A et Start de la manette attaquent et valident les dialogues.

### 0.10.0 à 0.13.26 (2026-12-20 à 2026-12-24)
- Nouvelle sauvegarde rapide, chargement rapide, sauvegarde automatique et images de sauvegarde.
- Vous pouvez terminer le niveau 2 en suivant son parcours.
- Nouvel affichage d'état sur l'écran de combat.

### 0.1.0 à 0.9.0 (2026-12-19 à 2026-12-20)
- Premiers paquets. Écrans de démarrage, carte, déplacements, ennemis et combat rapproché arrivent pas à pas.

## Licences tierces

Godot (MIT) et la police en pixels Fusion Pixel 12px (SIL OFL 1.1). Le texte complet est dans le paquet. La page « À propos » (关于) du jeu permet de le lire.
