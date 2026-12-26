# Hammer of the War God: Darkness Revived

[中文](README.md) · [Introduction and features](INTRO.en.md) · [Original and port](COMPARE.en.md)

This is an unofficial port. It has no connection with the original developer or publisher. The rights to the original belong to their owners.

The English title and names are translations. The text in the game is Chinese only.

Version: 0.2.0

Port status: preview, porting in progress.

## Controls

| Action | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Move | Arrow keys, W A S D, 2 4 6 8 | D-pad, left stick | Direction pad |
| Attack, talk, confirm | Space, Z, J, Enter, 5 | A (bottom button) | "攻击" (attack) |
| Open the game menu | M | Start | "菜单" (menu) |
| Back, open or close the menu, skip a dialogue | Esc, X, Backspace | B | "返回" (back) |
| Change weapon | L, 1 | X (left button) | "武器" (weapon) |
| Use skill | K, 3 | Y (top button) | "技能" (skill) |
| Quick item 7 | 7 | Left shoulder | "7" |
| Quick item * | Q, * | Right shoulder | "*" |
| Quick item 0 | 0 | Left stick button | "0" |
| Quick item 9 | 9 | Right stick button | "9" |
| Quick item # | E, # | Back / Select | "#" |
| Game speed (1× to 4×) | Tab | Right trigger | Fast-forward button |
| Settings page of the port | F10 | Left trigger | Icon at the top right |
| Key settings | F2 | From the settings page | From the settings page |
| Save list | F6 | From the settings page | From the settings page |
| Full screen | F11 | None | None |

- In the game menu, press left or right to change the page: status, bag, equipment upgrade, quest, system.
- At start, the game asks if you want music. The confirm key means yes. The back key means no.
- On the logo, story, and pause screens, press any key to continue.
- "更多游戏" (more games) in the title menu shows the address of the web site of this porting project. Press confirm to open it.
- You can change the keys, the gamepad buttons, and the two triggers on the key settings page. The table shows the defaults.

## Settings page of the port

Press F10.

| Item | Content |
|---|---|
| Text size | Text on the pages of the port: standard, large, extra large |
| Touch controls | Automatic, on, off. When on, the settings page also has an entry for the virtual keys: size, opacity, left-handed mode, and vibration |
| Game speed | 1× to 4× |
| Key repeat in menus | Off by default |
| Fixes for the stop at a map change and for the closed exits late in the game | On by default |
| Autosave at a map change, timed autosave | Off by default |
| High contrast | Off by default |
| Tap to walk | Off by default. When on, press a direction once and the hero keeps walking |
| Screen reader | Off by default |
| Sound | Mute, music volume |
| Display | Scaling, full screen, widescreen, clear text, high-definition textures |
| Saves | Load a game. During play you can also save. You can import a save of the original |
| Key settings | Keyboard and gamepad |

## Saves

- The save point of the original still works. Go to the statue in the first village and press the attack key. The game saves to slot 1 and replaces the old progress there without a question.
- The port lets you save at any time: press F6 and select a slot. To replace a save, press a second time to confirm. Use slot 2 or 3 for manual saves.
- You cannot save in the prologue, before some story events, or while there is a boss to fight. The save page shows the reason.
- To load, press F6 on the title screen and select a slot. During play, press F6 and then select "转到读取" (go to load).
- To import a save of the original, select "导入原版存档" (import original save) on the save page. Select a slot. Then select the three record files at the same time. Their names start with cat2, HeroBag, and fast.

## Known problems

- **The east exit of Ross village.** This occurs before the quest is done. If you attack toward the exit and then walk on, the hero can go off the map. He cannot walk back. Load a save to return.
- Gamepads, touch screens, and phone browsers are not tested on real devices.
- Nobody has listened to the screen reader. Its quality is not confirmed.

## Changelog

### 0.2.0 (2026-12-26)
- "More games" is back in the title menu. It opens the web site of this porting project.
- When the storage is full, the saves and settings that you have stay as they are.
- The buttons are larger in the web version on phones.
- On some phone screens, the arrow keys could not reach the "default" button on the key settings page. This is corrected.
- New package for Linux ARM64.
- Saves are compatible: not confirmed

### 0.1.14 (2026-12-25)
- New settings: high contrast, tap to walk, and screen reader. Off by default.
- New setting: fix for the closed exits late in the game. On by default.
- You can change the two gamepad triggers.
- Web: a save is no longer lost when you reload or close the page immediately.
- You can no longer save while there is a boss to fight. This stops a load from skipping the boss.
- A load no longer replaces the autosave immediately. The settings page closes after a load.
- On the key settings page, the "default" button of one action no longer takes the last key of a different action.
- Touch: buttons react more reliably, also on a page that has just opened.
- In a phone browser and on an iPad, you can return to the settings page after you turn touch controls off.
- In left-handed mode, the number item keys keep their order.
- The gear icon no longer covers the game picture.
- Keys act on dialog text in the same way as in the original.
- Saves are compatible: not confirmed

### 0.1.13 (2026-12-25)
- New setting: high-definition textures. Off by default.
- The position of the touch keys in the web version is corrected.
- Saves are compatible: not confirmed

### 0.1.12 (2026-12-24)
- New widescreen view and sharp text.

### 0.1.11 (2026-12-24)
- Any key closes the pause page, the logo animation, and the story pages.
- The web version pauses when its window loses focus.

### 0.1.8 to 0.1.10 (2026-12-24)
- The menu pages fit on the screen and work with a gamepad.
- The screen shake now matches the original.
- The save page shows why you cannot save.
- The key that resumes the game no longer also acts in the game.

### 0.1.6 to 0.1.7 (2026-12-23 to 2026-12-24)
- New music rendering. You can mute and set the music volume. The game has no sound effects.
- Battle, dialog, shop, and screens passed the port checks.
- You can change the keys for keyboard, gamepad, and touch.
- You can import a save of the original game.
- The order of the shop pop-up windows is corrected.

### 0.1.5 (2026-12-22)
- An automatic test played from the title to the ending.
- Differences between the picture and the original are corrected.
- The packages include the full text of the third-party licenses.

### 0.1.0 to 0.1.4 (2026-12-21)
- First packages. The web version came first, then the other platforms and the application icon.

## Third-party licenses

Godot (MIT), the fonts Fusion Pixel and LXGW WenKai (SIL Open Font License 1.1), and music rendered with the GeneralUser GS sound bank. The full texts are in the package.
