# Chronique des Enfers : le conte de la sorcière : original et portage

[English](COMPARE.en.md) · [À propos du jeu](INTRO.fr.md) · [Commandes](README.fr.md)

Ceci est un portage non officiel, sans lien avec le développeur ou l'éditeur d'origine.

## Original et portage

| Aspect | Original | Portage | Changement |
|---|---|---|---|
| Plateformes | Téléphones Java | Web, Windows, Linux (x64 et ARM64), macOS, Android. Les versions Windows, Linux et Android n'ont pas été testées sur des appareils réels | Nouveau |
| Image | Pixel art 240×320 | Comme l'original par défaut. En option : écran large (on voit plus de carte) et HD (vue large, textures 4×, police vectorielle). Mise à l'échelle et plein écran | Amélioré |
| Fluidité | 12 mises à jour logiques par seconde | Même vitesse de jeu. « Mouvement fluide », activé par défaut, ajoute des images entre deux mises à jour | Amélioré |
| Son | 1 musique et 1 bruit de coup | Les deux mêmes. Le son est synthétisé par l'ordinateur, le timbre diffère. Banque de sons en option pour la musique. Volumes séparés pour la musique et les effets | Modifié |
| Commandes | Touches du téléphone | Clavier, manette et tactile. Sur ordinateur, on peut aussi jouer à la souris seule. Touches modifiables, boutons tactiles réglables, marche par pression | Nouveau |
| Sauvegardes | L'enregistrement d'origine. La sauvegarde instantanée était payante | « Continuer » reste. En plus : 3 emplacements manuels et 1 automatique, avec export, import et suppression | Amélioré |
| Langue | Chinois simplifié | Chinois simplifié et traditionnel, anglais, japonais, français, russe et espagnol. Sauf le chinois simplifié, les textes viennent du portage, sans relecture par un locuteur natif | Nouveau |
| Vitesse et réglages | Pas d'accélération | Vitesse de 1× à 4×, et un mode lent à la moitié de la vitesse. Page de réglages du portage, rangée par catégories, avec l'aide des commandes et les licences | Nouveau |
| Paiement | Messages de paiement avec prix | Tout est gratuit. Ni prix, ni numéro de téléphone, ni SMS | Retiré |
| Difficulté | Règles d'origine | Mêmes règles par défaut. Les objets et fonctions autrefois payants sont réutilisables sans paiement. Un mode difficile est proposé en pack de contenu | Modifié |
| Bogues d'origine | Dans certaines scènes, des monstres bloquent le passage et l'image se fige. Sur une certaine carte, la sauvegarde ne peut pas être rechargée | Avec « Let stuck cutscenes continue » activé, la scène continue (désactivé par défaut). Cette sauvegarde se charge | Corrigé |
| Nouveau contenu | Aucun | 4 packs de contenu désactivés par défaut, plus des défis, un bestiaire, des succès et un résumé de l'histoire. Aucun nouveau niveau ni nouvelle carte | Nouveau |
| Histoire | Histoire complète | Histoire complète. Un test automatique avec les touches seules a atteint la fin. Aucune partie complète jouée par une personne n'est consignée | Identique |

## Fonctions ajoutées

Cette version n'ajoute ni niveau ni carte. Elle ajoute le contenu et les fonctions ci-dessous. Vous les activez ou les changez sur la page des réglages du portage. Appuyez sur F10, ou choisissez « Settings » dans un menu.

### Packs de contenu

Ils sont tous désactivés par défaut. Un réglage prend effet à la prochaine nouvelle partie. Personne n'a joué ce contenu en entier.

- Équipement et objets : 9 pièces d'équipement et 4 objets de soin.
- Compétences : 3 compétences actives sous l'arbre de compétences.
- Monstres d'élite : certains monstres sauvages deviennent des élites plus fortes, avec plus de récompenses.
- Mode difficile : les monstres frappent plus fort, et vous gagnez plus d'expérience et d'or. Pas de résurrection sur place.

### Défis et archives

- Revanches contre les boss, combats de boss à la suite, y compris les boss de l'histoire. Ils s'ouvrent après ces combats.
- Arène des ténèbres et défis par vagues. Ils s'ouvrent après la fin.
- Vous pouvez ajouter une restriction : temps limité, pas de potions ou pas de compétences. Les défis ne donnent aucune récompense et ne changent pas la sauvegarde.
- Un bestiaire, des succès et un résumé de l'histoire.

### Fonctions


- Image : classique, écran large et HD. Classique est le choix par défaut. L'écran large et la HD montrent une plus grande partie de la carte seulement dans une fenêtre large.
- Les images HD sont les images d'origine agrandies 4 fois. Les contours sont plus lisses, sans détail nouveau.
- Mise à l'échelle, plein écran, mouvement fluide, contraste élevé et taille du texte des pages du portage.
- 3 emplacements manuels et 1 automatique, avec vignettes. Vous pouvez exporter, importer et supprimer des sauvegardes.
- Sur ordinateur, on peut jouer à la souris seule.
- Vitesse de jeu de 1× à 4×. Le mode lent est à la moitié de la vitesse, désactivé par défaut.
- Attaque automatique : appuyez sur la touche d'attaque pour la lancer, touchez de nouveau pour l'arrêter. Désactivée par défaut.
- Limite d'images par seconde : appareil, 60 ou 30.
- Touches modifiables au clavier et à la manette. Position, taille et opacité des boutons tactiles.
- Marche par pression, répétition des touches dans les menus et plusieurs touches à la fois. Les trois sont désactivées par défaut.
- Banque de sons en option pour la musique. Volumes séparés pour la musique et les effets.
- La version web se met en pause et sauvegarde si la fenêtre perd le focus.
- Six autres langues. Au premier lancement, le jeu prend la langue du système. Vous pouvez la changer sur la page des réglages.
- « More Games », au menu titre, ouvre la page web de ce projet de portage.

## Bogues d'origine corrigés

- Dans certaines scènes, l'original s'arrête si un monstre barre le chemin. Par défaut, le portage fait de même. Activez « Let stuck cutscenes continue ». La scène continue alors après environ 10 secondes. La vérification de cette publication n'a pas atteint une telle scène.
- Sur une carte de la fin du jeu, l'original ne peut pas charger une sauvegarde faite à cet endroit. Il reste sur l'écran de chargement. Le portage peut la charger. La vérification de cette publication n'a pas atteint cette carte.
