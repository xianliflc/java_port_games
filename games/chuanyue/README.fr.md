# Héros du temps et de l'espace : la guerrière venue du futur

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le titre et les noms français sont des traductions. Le titre original est 时空英雄之穿越侠女传.

Version : 0.13.31

État du portage : aperçu, portage en cours.

## Commandes

| Action | Clavier | Manette | Tactile |
|---|---|---|---|
| Se déplacer, choisir dans les menus | Flèches, WASD, 2/4/6/8 | Croix, stick gauche | Non pris en charge |
| Attaquer, valider, page de dialogue suivante | Entrée, Espace, Z, 5 | A, Start | Non pris en charge |
| Retour, passer l'ouverture | Échap, X, Retour arrière | B | Non pris en charge |
| Ruée avec bouclier | 1 | Non pris en charge | Non pris en charge |
| Attaque puissante (utilise la jauge de rage) | 3 | Non pris en charge | Non pris en charge |
| Réponse pour un coup final (général étourdi) | 1–9 | Non pris en charge | Non pris en charge |
| Sauvegarde rapide | F5 | Non pris en charge | Non pris en charge |
| Page des sauvegardes | F6 | Non pris en charge | Non pris en charge |
| Chargement rapide | F9 | Non pris en charge | Non pris en charge |

Au démarrage, le jeu pose une question sur le son. Cette version n'a pas de son.

## Problèmes connus

- Version web : si vous rechargez la page quelques secondes après une sauvegarde, elle est perdue. Attendez au moins 10 secondes avant de recharger ou de fermer la page.
- Il n'y a pas de son.
- Vous ne pouvez jouer que jusqu'au milieu du niveau 3. Les généraux du niveau 3 n'attaquent pas.
- Certaines entrées de menu affichent 尚未移植 (« pas encore porté »). Dans le menu principal, ce sont Aide, Réglages et À propos.
- Dans le menu avant un niveau, le choix du héros (选择武将) et les attributs (人物属性) affichent le même texte.
- Dans un niveau, Échap et les icônes du bas de l'écran n'ouvrent pas de menu.
- La petite image de la sauvegarde automatique montre le menu avant le niveau, pas le champ de bataille.
- Une manette n'a pas de touches numériques : ni coups finaux ni attaques à touches numériques.
- Il n'y a pas de commandes tactiles. Vous ne pouvez pas vraiment jouer sur un téléphone.
- Nous n'avons exécuté que la version web. Les versions Windows, Linux, macOS et Android ne sont pas testées sur du matériel réel.

## Historique des versions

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

Godot (MIT) et la police en pixels Fusion Pixel 12px (SIL OFL 1.1). Le paquet de cette version ne contient pas le texte complet de ces licences.
