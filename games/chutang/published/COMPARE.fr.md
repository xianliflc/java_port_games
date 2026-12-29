# Chroniques des débuts des Tang : original et portage

[English](COMPARE.en.md) · [À propos du jeu](INTRO.fr.md) · [Commandes](README.fr.md)

Ceci est un portage non officiel, sans lien avec le développeur ou l'éditeur d'origine.

## Original et portage

| Aspect | Original | Portage | Changement |
|---|---|---|---|
| Plateformes | Téléphones Java | Web, Windows, Linux (x64 et ARM64), macOS, Android. Les versions Windows, Linux et Android n'ont pas été testées sur des appareils réels | Nouveau |
| Modes d'image | 240×320, vertical | Classique, écran large et haute définition. Plein écran et mise à l'échelle | Amélioré |
| Graphismes | Pixel art en basse résolution | En haute définition, un algorithme agrandit 4 fois personnages, portraits et cartes. Le texte est plus net | Amélioré |
| Fluidité | Déplacement à cadence fixe | Le héros et la caméra se déplacent avec plus de fluidité | Amélioré |
| Son | Musique MIDI, sans effets sonores | Les mêmes airs avec un choix de sonorités. Nouveaux effets et volumes séparés | Amélioré |
| Commandes | Touches du téléphone | Clavier, manette et tactile. Tout le jeu se joue aussi à la souris seule. Touches modifiables, boutons tactiles déplaçables | Nouveau |
| Sauvegardes | 3 emplacements | En plus : sauvegarde automatique, vignettes, sauvegarde rapide, export et import | Amélioré |
| Langue | Chinois simplifié | Sept langues : chinois simplifié, chinois traditionnel, anglais, japonais, français, russe et espagnol. Le premier démarrage suit la langue du système. L'anglais, le japonais, le français, le russe et l'espagnol sont traduits et relus par IA, le chinois traditionnel est converti par un programme, sans vérification par un locuteur natif. Les panneaux et drapeaux des décors restent en chinois | Nouveau |
| Vitesse et affichage | Pas d'accélération | Vitesse jusqu'à 4×. Réglages de taille du texte et de contraste | Nouveau |
| Paiement et publicité | Achats par SMS, limite d'essai, pages de publicité au démarrage | Le contenu payant est gratuit. La limite d'essai, les pages et le lien de publicité sont retirés. L'entrée More Games du menu titre ouvre maintenant la page web du projet de portage | Retiré |
| Difficulté | La résurrection et la victoire instantanée étaient payantes | Les valeurs de base ne changent pas. Résurrection, victoire instantanée, montée de niveau, or et niveau maximal plus élevé peuvent être utilisés librement et gratuitement | Modifié |
| Bogues d'origine | Plusieurs bogues | Corrigés, voir la liste ci-dessous | Corrigé |
| Nouveau contenu | Aucun | 12 packs de contenu, désactivés par défaut | Nouveau |
| Histoire | Histoire complète | Histoire complète sans partie payante. La version 0.20.73 n'a pas de partie complète enregistrée | Identique |

## Contenu ajouté

Cette version a 12 packs de contenu. Tous sont désactivés par défaut.

| Pack de contenu | Ce qu'il ajoute |
|---|---|
| Elite monsters (monstres d'élite) | 22 monstres sauvages plus forts |
| Champion monsters (monstres champions) | 22 monstres sauvages plus forts que les élites |
| Rare beasts (bêtes rares) | 8 nouveaux monstres : 烈风狼, 迷雾术士, 毒刀客, 赤焰狐, 金甲卫, 夜行刺客, 雷法师, 狂刀兵 |
| Fine gear (équipement raffiné) | 28 armes, armures et bottes |
| Fine trinkets (parures raffinées) | 8 accessoires |
| Fine medicine (remèdes raffinés) | 8 remèdes |
| Relics (reliques) | 11 objets plus forts que les meilleurs d'origine |
| Fine pills (pilules raffinées) | 7 pilules, dont des pilules de résurrection |
| Fine charms (talismans raffinés) | 6 pilules et talismans qui augmentent l'attaque ou la défense en combat |
| New skills (nouvelles techniques) | 6 techniques d'attaque renforcées |
| New support skills (nouveaux soins) | 6 techniques de soin renforcées |
| Tactics skills (tactiques) | 6 techniques : hausse d'attaque et de défense, paralysie, poison |

Pour activer un pack :

1. Appuyez sur F10. Vous pouvez aussi choisir Settings (réglages) dans le menu titre ou dans le menu pause.
2. Ouvrez la catégorie des packs de contenu et activez le pack.
3. Commencez une nouvelle partie.

Avant d'utiliser les packs :

- Les héros apprennent les 18 nouvelles techniques après le niveau 30. Le niveau maximal d'origine est 20. Activez d'abord Level cap (niveau maximal) dans Mall (boutique).
- New skills et New support skills ne peuvent pas être actifs en même temps.
- Si Elite monsters et Fine gear sont actifs, les élites laissent de l'équipement raffiné.
- Si Champion monsters et Relics sont actifs, les champions laissent des reliques.
- Les packs n'ajoutent ni carte, ni quête, ni histoire. Les nouveaux monstres reprennent les images d'origine avec d'autres couleurs.
- Personne n'a testé la difficulté des packs en jouant.

## Bogues d'origine corrigés

- Les remèdes et les soins ne sont plus perdus sur un personnage en pleine santé.
- Les techniques d'attaque et de défense du héros ont maintenant un effet.
- Les techniques 状态恢复 et 解除异常状态 n'aboutissaient jamais. Elles fonctionnent maintenant.
- Les effets de 强效利矛 et 坚盾符 correspondent désormais à leurs noms.
- La page du butin affiche la bonne quantité.
- Les fondus couvrent tout l'écran. Le long d'un mur, la caméra va dans le bon sens.
- Deux situations qui bloquaient ou faisaient échouer un combat sont corrigées.
- Des erreurs de texte dans les dialogues sont corrigées.
- Le jeu demande confirmation avant de remplacer une sauvegarde.
