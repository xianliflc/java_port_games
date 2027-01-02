# Le Marteau du dieu de la guerre : le réveil des ténèbres

[中文](README.md) · [Présentation](INTRO.fr.md) · [Original et portage](COMPARE.fr.md)

Ceci est un portage non officiel. Il n'a aucun lien avec le développeur ou l'éditeur d'origine. Les droits sur l'original appartiennent à leurs détenteurs.

Le jeu existe en chinois simplifié, chinois traditionnel, anglais, japonais, français, russe et espagnol. Sauf le chinois simplifié, les textes viennent du portage, et aucun locuteur natif ne les a relus.

Version : 0.4.3

État du portage : portage terminé (2027-01-02). Le dernier test de jeu et le bilan du portage ne sont pas finis.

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
- `zhanshen-0.4.3-web.zip` contient les fichiers web. Placez-les sur un serveur web statique.
- Vérifié seulement dans Chrome sur un ordinateur. Pas vérifié sur un vrai téléphone, Safari ou Firefox.

### Windows

1. Téléchargez `zhanshen-0.4.3-windows.zip` et décompressez-le.
2. Lancez `zhanshen.exe`.
3. Le programme n'est pas signé. Si SmartScreen s'affiche, cliquez sur « Informations complémentaires », puis sur « Exécuter quand même ».

Nous ne l'avons pas lancé sur un ordinateur Windows avant cette publication.

### macOS

1. Téléchargez `zhanshen-0.4.3-macos.zip` et décompressez-le.
2. Ouvrez l'application.
3. L'application n'est ni signée ni notariée. Si macOS la bloque, ouvrez « Réglages Système », puis « Confidentialité et sécurité », et cliquez sur « Ouvrir quand même ».

Elle prend en charge Intel (macOS 10.13 ou plus récent) et les puces Apple (macOS 11 ou plus récent). Elle a démarré sur un Mac lors de la création du paquet. Le premier lancement après téléchargement n'a pas été testé.

### Linux

Choisissez le paquet selon votre processeur.

1. Pour x64 (Intel, AMD), téléchargez `zhanshen-0.4.3-linux.zip`. Pour ARM64, téléchargez `zhanshen-0.4.3-linux_arm64.zip`.
2. Décompressez-le.
3. Lancez `./zhanshen.x86_64`. Pour ARM64, lancez `./zhanshen.arm64`.
4. Le programme n'est pas signé. S'il ne démarre pas, ajoutez le droit d'exécution avec `chmod +x`.

Nous n'y avons pas joué sur un bureau Linux avant cette publication.

### Android

1. Téléchargez `zhanshen-0.4.3-android.apk`.
2. Quand le système le demande, autorisez les applications de sources inconnues.
3. Installez-le.

Il faut Android 7.0 ou plus récent. Le paquet est signé avec une clé de débogage. Si la clé change plus tard, vous devrez d'abord supprimer l'ancienne version. Cela supprime les sauvegardes : exportez-les avant.

Cette version n'a pas été testée sur un appareil réel. Il n'y a pas de paquet iOS.

## Commandes

| Action | Clavier | Manette | Tactile |
|---|---|---|---|
| Se déplacer | Flèches, W A S D, 2 4 6 8 | Croix, stick gauche | Croix directionnelle |
| Attaquer, parler, valider | Espace, Z, J, Entrée, 5 | A (bouton du bas) | « 攻击 » (attaque) |
| Ouvrir le menu du jeu | M | Start | « 菜单 » (menu) |
| Retour, ouvrir ou fermer le menu, passer un dialogue | Échap, X, Retour arrière | B | « 返回 » (retour) |
| Changer d'arme | L, 1 | X (bouton de gauche) | « 武器 » (arme) |
| Utiliser la compétence | K, 3 | Y (bouton du haut) | « 技能 » (compétence) |
| Objet rapide 7 | 7 | Gâchette haute gauche | « 7 » |
| Objet rapide * | Q, * | Gâchette haute droite | « * » |
| Objet rapide 0 | 0 | Clic du stick gauche | « 0 » |
| Objet rapide 9 | 9 | Clic du stick droit | « 9 » |
| Objet rapide # | E, # | Back / Select | « # » |
| Vitesse (1× à 4×) | Tab | Gâchette droite | Bouton d'avance rapide |
| Réglages du portage | F10 | Gâchette gauche | « 游戏设置 » dans le menu |
| Réglage des touches | F2 | Depuis les réglages | Depuis les réglages |
| Liste des sauvegardes | F6 | Depuis les réglages | Depuis les réglages |
| Sauvegarde rapide | F5 | Aucune | Aucune |
| Chargement rapide (deux appuis) | F9 | Aucune | Aucune |
| Plein écran | F11 | Aucune | Aucune |

- Dans le menu du jeu, gauche et droite changent de page : état, sac, amélioration, quêtes, système.
- Au démarrage, le jeu demande si vous voulez la musique. La touche de validation signifie oui, la touche retour signifie non. Sur écran tactile, « 攻击 » signifie oui et « 返回 » signifie non.
- Sur les écrans de logo, d'histoire et de pause, une touche quelconque fait continuer.
- « 更多游戏 » (autres jeux), au menu titre, affiche l'adresse du site de ce projet de portage. Validez pour l'ouvrir.
- Vous pouvez changer les touches, les boutons et les deux gâchettes sur la page de réglage des touches. Le tableau donne les valeurs par défaut.
- Souris : maintenez le bouton gauche pour marcher vers le pointeur. Un clic droit, ou un clic sur le héros, attaque et parle. Dans un menu, un premier clic déplace le curseur et un second valide. Le clic droit revient en arrière. Cliquez sur la barre du bas pour changer d'arme, utiliser objets et techniques ou ouvrir le menu. À la question sur la musique, le coin en bas à gauche signifie oui et le coin en bas à droite non.

## Page des réglages du portage

Appuyez sur F10, ou choisissez « 游戏设置 » (réglages du jeu) dans le menu titre ou sur la page système du menu du jeu. La première page liste les catégories : affichage, son, commandes, jeu, sauvegardes, à propos et licences.

| Élément | Contenu |
|---|---|
| Taille du texte | Texte des pages du portage : standard, grand, très grand |
| Commandes tactiles | Automatique, activé, désactivé. Si elles sont activées, la page des réglages propose aussi les touches virtuelles : taille, opacité, mode gaucher et vibration |
| Vitesse de jeu | 1× à 4× |
| Répétition des touches dans les menus | Désactivée par défaut |
| Correctifs du blocage au changement de carte et des sorties fermées vers la fin | Activés par défaut |
| Sauvegarde auto au changement de carte, sauvegarde auto périodique | Désactivées par défaut |
| Contraste élevé | Désactivé par défaut |
| Marche par simple appui | Désactivée par défaut. Activée, un appui sur une direction suffit et le héros continue de marcher |
| Plusieurs touches en même temps | Activé par défaut |
| Attaque automatique | Désactivée par défaut. Activée, un appui sur la touche de validation lance une attaque continue, un second appui arrête |
| Son | Muet, volume de la musique |
| Affichage | Mise à l'échelle, plein écran, écran large, texte net, textures haute définition |
| Sauvegardes | Charger et sauvegarder. Importer une sauvegarde d'origine. Exporter et importer le fichier de sauvegarde de ce jeu |
| Réglage des touches | Clavier et manette |
| À propos et licences | Version, développeur d'origine et textes des licences |

La difficulté, le mode défi et les registres sont dans la catégorie du jeu. La langue se change sur la première page des réglages.

## Sauvegardes

- Le point de sauvegarde de l'original fonctionne toujours. Allez à la statue du premier village et appuyez sur attaque. Le jeu sauvegarde dans l'emplacement 1 et remplace l'ancienne progression sans demander.
- Le portage permet de sauvegarder à tout moment : F6, puis choisissez un emplacement. Pour remplacer une sauvegarde, appuyez une deuxième fois. Utilisez les emplacements 2 ou 3 pour les sauvegardes manuelles.
- Vous ne pouvez pas sauvegarder pendant le prologue, avant certains événements ou quand un boss reste à combattre. La page indique la raison.
- Pour charger, appuyez sur F6 à l'écran titre et choisissez un emplacement. En jeu, appuyez sur F6 puis choisissez « 转到读取 » (aller au chargement).
- Pour importer une sauvegarde d'origine, choisissez « 导入原版存档 » (importer une sauvegarde d'origine) sur la page des sauvegardes. Choisissez un emplacement, puis les trois fichiers en même temps. Leurs noms commencent par cat2, HeroBag et fast.
- Sauvegarde rapide : F5. Pour la charger, appuyez deux fois sur F9. Dans le navigateur, F5 n'a été essayé que dans un Chrome sans interface. Si F5 recharge la page, sauvegardez avec F6.
- La version navigateur garde les sauvegardes dans ce navigateur. Effacer les données du navigateur les supprime.
- Pour déplacer ou copier une sauvegarde, choisissez « 导出存档文件 » (exporter la sauvegarde) sur la page de chargement. Le navigateur télécharge un fichier. Ailleurs, choisissez « 导入存档文件 » (importer la sauvegarde).

## Problèmes connus

- **La sortie est du village de Ross.** Cela arrive avant la fin de la quête. Si vous attaquez vers la sortie puis avancez, le héros peut sortir de la carte. Il ne peut pas revenir à pied. Chargez une sauvegarde pour revenir.
- Les manettes, les écrans tactiles et les navigateurs de téléphone ne sont pas testés sur de vrais appareils.
- Personne n'a écouté le son.

## Historique des versions

### 0.4.3 (2027-01-02)
- Corrigé : un rectangle translucide sur le haut de l'écran-titre et du menu avec les textures HD.
- Corrigé : le texte de copyright déformé sur l'image-titre avec les textures HD.
- Licences et « À propos » réécrits : le code du portage est sous MIT, les ressources d'origine restent à leurs ayants droit.

### 0.4.2 (2027-01-02)
- Les textures HD sont refaites. 9 illustrations et 13 portraits sont agrandis par IA.
- Ajout d'un écran de lancement et d'une politique de confidentialité dans « À propos ».
- Corrigé : l'espagnol et le russe en grand texte, et le texte qui restait clair pendant les fondus.
- Corrigé : l'icône de niveau qui tressautait, et les touches à l'écran sans réponse ou bloquées.
- Ajout des téléchargements pour Windows, macOS, Linux et Android.

### 0.4.0 (2027-01-01)
- Le texte du jeu existe aussi en chinois traditionnel, anglais, japonais, français, espagnol et russe. La langue se change dans les réglages.
- Deux niveaux de difficulté en plus, Difficile et Extrême. Le niveau d'origine reste par défaut.
- Mode défi : revanches de boss, enchaînements, vagues et contraintes.
- Pages du bestiaire, des succès et de l'histoire.

### 0.3.0 (2026-12-29)
- Sur ordinateur, la souris suffit pour jouer.
- Les noms des touches dans les messages suivent le clavier, la manette ou le tactile. La question sur la musique indique la touche à presser.
- Les réglages sont classés par catégorie, avec une nouvelle page « à propos et licences ».
- Les réglages s'ouvrent par « 游戏设置 » dans le menu. L'icône dans le coin de l'image a disparu.
- Nouvelle icône d'application.
- Corrigé : problèmes de chargement, de glissement à deux doigts et de touches par défaut.
- Compatibilité des sauvegardes : non confirmée

### 0.2.1 (2026-12-26)
- Sur la page de chargement, une sauvegarde peut être exportée dans un fichier puis importée.
- F5 sauvegarde rapidement. F9 charge rapidement, après deux appuis.
- Nouveau réglage : plusieurs touches en même temps, activé par défaut.
- Nouveau réglage : attaque automatique, désactivé par défaut.
- Les grands et très grands caractères sont plus nets.
- Si une sauvegarde automatique échoue, le jeu affiche un message.
- Corrigé : quand la fenêtre perdait le focus sur la page de sauvegarde, la sauvegarde pouvait échouer.
- Corrigé : une sauvegarde faite sur la page de pause avait la page de pause pour vignette.
- Corrigé : avec la marche par simple appui, le héros continuait après le relâchement d'une touche.
- Corrigé : le stick de la manette déplaçait le focus pendant que la page des touches attendait une touche.
- Corrigé : dans les navigateurs de téléphone et d'iPad, l'image pouvait sortir de l'écran, et les boutons la couvrir ou être petits.
- Dans le navigateur, « 退出游戏 » (quitter) recharge la page. La dernière image ne reste plus figée.
- La version navigateur n'affiche plus l'interrupteur du lecteur d'écran, qui n'avait pas d'effet.
- Compatibilité des sauvegardes : non confirmée

### 0.2.0 (2026-12-26)
- « Autres jeux » revient au menu titre et ouvre le site de ce projet de portage.
- Quand le stockage est plein, les sauvegardes et les réglages existants restent intacts.
- Les boutons sont plus grands dans la version web sur téléphone.
- Sur certains écrans de téléphone, les flèches n'atteignaient pas le bouton « par défaut » de la page des touches. C'est corrigé.
- Nouveau paquet pour Linux ARM64.
- Compatibilité des sauvegardes : non confirmée

### 0.1.14 (2026-12-25)
- Nouveaux réglages : contraste élevé, marche par simple appui et lecteur d'écran. Désactivés par défaut.
- Nouveau réglage : correctif des sorties fermées vers la fin, activé par défaut.
- Les deux gâchettes de la manette sont modifiables.
- Web : une sauvegarde n'est plus perdue quand vous rechargez ou fermez la page aussitôt.
- Vous ne pouvez plus sauvegarder quand un boss reste à combattre. Un chargement ne peut donc plus sauter le boss.
- Un chargement ne remplace plus aussitôt la sauvegarde automatique. La page des réglages se ferme après un chargement.
- Sur la page des touches, le bouton « par défaut » d'une action ne retire plus la dernière touche d'une autre.
- Tactile : les boutons réagissent mieux, même sur une page qui vient de s'ouvrir.
- Dans un navigateur de téléphone et sur iPad, vous pouvez revenir aux réglages après avoir désactivé les commandes tactiles.
- En mode gaucher, les touches d'objets numérotées gardent leur ordre.
- L'icône d'engrenage ne couvre plus l'image du jeu.
- Les touches agissent sur le texte des dialogues comme dans l'original.
- Compatibilité des sauvegardes : non confirmée

### 0.1.13 (2026-12-25)
- Nouveau réglage : textures haute définition, désactivé par défaut.
- La position des touches tactiles de la version web est corrigée.
- Compatibilité des sauvegardes : non confirmée

### 0.1.12 (2026-12-24)
- Nouvel affichage écran large et texte net.

### 0.1.11 (2026-12-24)
- Une touche quelconque ferme la pause, l'animation du logo et les pages d'histoire.
- La version web se met en pause quand sa fenêtre perd le focus.

### 0.1.8 à 0.1.10 (2026-12-24)
- Les pages de menu tiennent à l'écran et fonctionnent avec une manette.
- La secousse d'écran suit maintenant l'original.
- La page des sauvegardes indique pourquoi la sauvegarde est impossible.
- La touche qui reprend le jeu n'agit plus aussi dans le jeu.

### 0.1.6 à 0.1.7 (2026-12-23 à 2026-12-24)
- Nouveau rendu de la musique. Coupure du son et volume de la musique. Le jeu n'a pas d'effets sonores.
- Combats, dialogues, boutique et écrans sont portés et vérifiés.
- Touches modifiables au clavier, à la manette et au tactile.
- Import d'une sauvegarde du jeu d'origine.
- L'ordre des fenêtres de la boutique est corrigé.

### 0.1.5 (2026-12-22)
- Un test automatique a joué de l'écran titre à la fin.
- Des différences d'image avec l'original sont corrigées.
- Les paquets contiennent le texte complet des licences tierces.

### 0.1.0 à 0.1.4 (2026-12-21)
- Premiers paquets. La version web d'abord, puis les autres plateformes et l'icône.

## Licences tierces

Godot (MIT), les polices Fusion Pixel et LXGW WenKai (SIL Open Font License 1.1) et la musique rendue avec la banque de sons GeneralUser GS. Les fichiers du jeu contiennent les textes complets des licences.
