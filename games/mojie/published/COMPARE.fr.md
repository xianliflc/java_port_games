# Chronique du royaume démoniaque : le destin de la sorcière : original et portage

[English](COMPARE.en.md) · [À propos du jeu](INTRO.fr.md) · [Commandes](README.fr.md)

Ceci est un portage non officiel, sans lien avec le développeur ou l'éditeur d'origine.

## Original et portage

| Aspect | Original | Portage | Changement |
|---|---|---|---|
| Plateformes | Téléphones Java | Web, Windows, Linux, macOS, Android. Les versions Windows et Linux n'ont pas été lancées en test. La version Android n'a tourné que sur émulateur | Nouveau |
| Image | Pixel art 240×320 | Comme l'original par défaut. En option : écran large (on voit plus de carte) et HD (vue large, images 4×, police vectorielle). Mise à l'échelle et plein écran | Amélioré |
| Fluidité | 12 pas de logique par seconde | Même vitesse de jeu. « Mouvement fluide », activé par défaut, ajoute des images entre deux pas | Amélioré |
| Son | 1 musique et 1 bruit de coup | Les deux mêmes. Le son est synthétisé par l'ordinateur, le timbre diffère. Banque de sons en option pour la musique. Volumes séparés pour la musique et les effets | Modifié |
| Commandes | Touches du téléphone | Clavier, manette et tactile. Touches modifiables, boutons tactiles réglables, marche par pression | Nouveau |
| Sauvegardes | L'enregistrement d'origine. La sauvegarde instantanée était payante | « Continuer » reste. En plus : 3 emplacements manuels et 1 automatique, avec export, import et suppression | Amélioré |
| Langue | Chinois simplifié | Chinois simplifié, avec une autre police | Identique |
| Vitesse et réglages | Pas d'accélération | Vitesse de 1× à 4×. Page de réglages du portage, avec l'aide des commandes et les licences | Nouveau |
| Paiement | Messages de paiement avec prix | Tout est gratuit. Ni prix, ni numéro de téléphone, ni SMS | Retiré |
| Difficulté | Règles d'origine | Mêmes règles. Les objets et fonctions autrefois payants sont réutilisables sans paiement | Modifié |
| Bogues d'origine | Dans certaines scènes, des monstres bloquent le passage et l'écran s'arrête. Une sauvegarde faite sur une carte ne se charge pas | Avec « 过场卡住时放行 » activé, la scène continue (désactivé par défaut). Cette sauvegarde se charge | Corrigé |
| Nouveau contenu | Aucun | Aucun niveau, monstre ou équipement nouveau | Identique |
| État | Jeu complet | En développement. Écrans et dialogues portés, un test automatique avec les touches seules a atteint la fin. Personne n'a joué le jeu en entier | Pas fait |

## Fonctions ajoutées

Cette version n'ajoute ni niveau, ni monstre, ni équipement. Elle ajoute les fonctions suivantes. Vous les activez ou les changez sur la page des réglages du portage (F10).

- Image : classique, écran large et HD. Classique est le choix par défaut. L'écran large et la HD montrent plus de carte seulement dans une fenêtre large.
- Les images HD sont les images d'origine agrandies 4 fois. Les contours sont plus lisses, sans détail nouveau.
- Mise à l'échelle, plein écran, mouvement fluide, contraste élevé et taille du texte des pages du portage.
- 3 emplacements manuels et 1 automatique, avec vignettes. Vous pouvez exporter, importer et supprimer des sauvegardes.
- Vitesse de jeu de 1× à 4×.
- Touches modifiables au clavier et à la manette. Position, taille et opacité des boutons tactiles.
- Marche par pression, répétition des touches dans les menus et plusieurs touches à la fois. Les trois sont désactivées par défaut.
- Banque de sons en option pour la musique. Volumes séparés pour la musique et les effets.
- La version web se met en pause et sauvegarde si la fenêtre perd le focus.

## Bogues d'origine corrigés

- Dans certaines scènes, l'original s'arrête si un monstre barre le chemin. Par défaut, le portage fait de même. Activez « 过场卡住时放行 » (Laisser passer une scène bloquée). La scène continue alors après environ 10 secondes. La vérification de cette publication n'a pas atteint une telle scène.
- Sur une carte de la fin du jeu, l'original ne peut pas charger une sauvegarde faite à cet endroit. Il reste sur l'écran de chargement. Le portage peut la charger. La vérification de cette publication n'a pas atteint cette carte.
