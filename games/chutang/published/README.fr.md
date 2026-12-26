# Chroniques du début des Tang

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le titre original est 初唐风云录. Le titre français est une traduction.

Version : 0.20.71

## Captures d'écran

![Écran titre](screenshots/en/1-title.png)
![Carte](screenshots/en/2-map.png)
![Combat](screenshots/en/3-battle.png)
![Menu](screenshots/en/4-menu.png)

## Commandes

| Action | Clavier | Manette | Tactile |
|---|---|---|---|
| Se déplacer, choisir | Flèches, W A S D | Croix, stick | Croix à gauche |
| Valider, parler | Entrée, Espace, Z | A, Start | OK |
| Retour | Échap, X, Retour arrière | B | Back |
| Menu du jeu (sur une carte) | Échap, X, Retour arrière | B | Back |
| Menu pause (sur une carte) | Entrée, Espace, Z | A, Start | OK |
| Accélérer | Tab | Gâchette haute droite | » |
| Réglages du portage | F10 | — | ≡ |
| Sauvegarde rapide, chargement rapide | F5, F9 | — | — |
| Liste des sauvegardes | F6 | — | — |
| Mode d'image, mouvement fluide, plein écran | F1, F2, F11 | — | — |
| Ressusciter en combat | 7 | À définir dans les réglages des touches | Revive |
| Victoire immédiate en combat | 9 | À définir dans les réglages des touches | La sixième commande |

Vous pouvez changer les touches et les boutons de manette dans les réglages. La manette et le tactile ne sont pas testés sur du matériel réel.

Vous pouvez aussi ouvrir les réglages sans F10. Choisissez Settings dans le menu titre ou dans le menu pause.

Au premier démarrage, le jeu suit la langue du système : chinois sur un système en chinois, anglais sur les autres. Il n'est pas traduit en français. La langue choisie dans les réglages est prioritaire.

L'entrée More Games du menu titre ouvre la page web de ce projet de portage.

## Téléchargement et installation

Téléchargez les paquets en haut de la page web du jeu, ou sur la page de la version sur GitHub. Cette dernière contient aussi `SHA256SUMS.txt`, pour vérifier un fichier.

### Navigateur web

- Jouez dans le navigateur, sans installation. Le navigateur doit prendre en charge WebGL2. Le son démarre après votre premier clic.
- Les sauvegardes restent dans ce navigateur seulement. Si vous effacez les données du navigateur, vous les perdez. Un autre navigateur ou appareil ne les a pas.
- Pour copier une sauvegarde, choisissez Export save file sur la page de chargement. Pour la remettre, choisissez Import save file.
- `chutang-0.20.71-web.zip` contient les fichiers de la version web. Placez-les sur un serveur web statique.
- Elle a été vérifiée seulement dans Chrome sur un ordinateur. Elle n'est pas testée sur un vrai téléphone, ni dans Safari ou Firefox.

### Windows

1. Téléchargez `chutang-0.20.71-windows.zip` et décompressez-le.
2. Lancez `chutang.exe`.
3. Le programme n'est pas signé. Si SmartScreen le bloque, cliquez sur « Informations complémentaires », puis « Exécuter quand même ».

Cette version n'a jamais été lancée sous Windows.

### macOS

1. Téléchargez `chutang-0.20.71-macos.zip` et décompressez-le.
2. Ouvrez l'application.
3. L'application n'est ni signée ni notariée. Si macOS la bloque, ouvrez Réglages Système, puis Confidentialité et sécurité, puis « Ouvrir quand même ».

Elle fonctionne sur Intel (macOS 10.13 ou plus) et sur puces Apple (macOS 11 ou plus). Elle a été lancée sur un Mac lors de la création du paquet. Le premier lancement d'une copie téléchargée n'est pas testé.

### Linux

Choisissez le paquet selon votre processeur.

1. Pour x64 (Intel, AMD), téléchargez `chutang-0.20.71-linux.zip`. Pour ARM64, téléchargez `chutang-0.20.71-linux_arm64.zip`.
2. Décompressez-le.
3. Lancez `./chutang.x86_64`. Pour ARM64, lancez `./chutang.arm64`.
4. Le programme n'est pas signé. S'il ne démarre pas, rendez le fichier exécutable avec `chmod +x`.

Les deux versions ont démarré sans écran dans un conteneur Linux lors de la création des paquets. Personne n'y a joué sur un bureau Linux. La version ARM64 n'a jamais été lancée sur un vrai appareil ARM.

### Android

1. Téléchargez `chutang-0.20.71-android.apk`.
2. Autorisez les sources inconnues quand le système le demande.
3. Installez l'application.

Il faut Android 7.0 ou plus. Une clé de débogage signe le paquet. Si une version future a une autre clé, désinstallez d'abord l'ancienne. Cela efface vos sauvegardes : exportez-les avant.

Sur un émulateur Android, seuls la page des réglages, la langue de démarrage et More Games ont été testés. Cette version n'est pas testée sur un vrai appareil.

## Problèmes connus

- Dans la version web, Import Original Save ne peut pas choisir un fichier sur votre ordinateur. La fenêtre dépasse l'écran. Appuyez sur « Cancel » pour la fermer.
- Dans la version web, l'image se fige après le choix de Quit Game (quitter). Rechargez la page pour recommencer.
- Les tests complets sur émulateur de téléphone n'ont pas été lancés pour cette version.

## Historique des versions

### 0.20.71 (2026-12-26)

- Au premier démarrage, le jeu suit la langue du système : chinois sur un système en chinois, anglais sur les autres. La langue choisie est prioritaire.
- Dans le menu titre chinois, l'entrée des réglages du son s'appelle maintenant Réglages.
- L'entrée More Games du menu titre ouvre la page web de ce projet de portage.
- Il y a une nouvelle version Linux ARM64. L'ancienne version Linux est la version x64.
- Compatibilité des sauvegardes : non confirmée

### 0.20.70 (2026-12-25)

- La page About affiche le texte complet des licences tierces.
- Dans la version web, les boutons tactiles n'empiètent plus sur l'image.
- La page des touches ne dépasse plus la largeur de l'écran.
- La manette peut appuyer sur les boutons des pages ajoutées par le portage. Ce point n'est pas testé avec une vraie manette.
- En haute définition, le texte ne devient plus parfois des blocs blancs.
- Compatibilité des sauvegardes : non confirmée

### 0.20.69 (2026-12-19)

- Deux appuis rapides sur F11 ne laissent plus la fenêtre en plein écran.
- Compatibilité des sauvegardes : non confirmée

## Licences tierces

Le paquet utilise le moteur Godot (MIT) et ses composants, les polices Fusion Pixel et LXGW WenKai (SIL OFL 1.1), la banque de sons GeneralUser GS et quelques bibliothèques d'exécution. Les textes complets sont dans le jeu : choisissez About dans le menu titre.
