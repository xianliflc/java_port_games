# Demon Realm Chronicle: The Witch's Fate

[中文](README.md) · [Introduction and features](INTRO.en.md) · [Original and port](COMPARE.en.md)

This is an unofficial port. It has no connection with the original developer or publisher. The rights to the original belong to their owners.

The English title and names are translations. All text in the game is Chinese.

Version: 0.1.17

Port status: preview, porting in progress.

## Controls

| Action | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Move, move the cursor | Arrow keys, or W A S D | D-pad, or left stick | Direction pad |
| Attack, confirm | Space, Z, J | A | Large button |
| Open the game menu, confirm | Enter, keypad Enter | Start | Menu button |
| Go back. On a map, open the paid menu (free in this version) | Esc, X, Backspace | B | Back button |
| Skills 1, 3, 7, 9 | Number keys 1, 3, 7, 9 (also on the keypad) | X, Y, left shoulder, right shoulder | Four skill buttons |
| Quick item * | Q, * | Push the left stick | * button |
| Quick item # | E, # | Push the right stick | # button |
| Speed (1× to 4×) | Tab | No default | Speed button |
| Settings page of the port | F10 | None | Gear |
| Quick save, save page, quick load | F5, F6, F9 | None | Gear, then "存档" (Save) |
| Full screen | F11 | None | None |

You can change the keyboard keys and gamepad buttons in "按键设置……" (Key settings) on the settings page.
A desktop computer does not show the touch buttons by default. To show them, set "触屏操作" (Touch controls) to "开" (On).

## Saves

- "继续游戏" (Continue) in the title menu loads the original save.
- Before the first use of "即时存储" (Instant save) on the "系统" (System) tab, you must confirm it. It is free.
- The port also has 3 manual save slots and 1 autosave slot. F6 opens the save page.
- On the load page, you can export and import save files. An import replaces the selected slot and does not ask again.

## Known problems

- Web version: if you reload or close the page within a few seconds after a save, that save is lost. After a save, wait more than 10 seconds before you close the page.
- With only a gamepad, you cannot open the settings page of the port. You also cannot push the buttons on the pages of the port. Use a keyboard or touch.
- Web version: some or all touch buttons can be off the screen. It is possible that you cannot play in a phone browser. Use a desktop browser and a keyboard. This problem was seen only in a simulation on a computer, not on a real phone.
- After you change "触屏操作" (Touch controls), close the settings page and open it again. Then the "虚拟按键……" (Touch layout) button shows.
- After you enter with "继续游戏" (Continue), the play time on the save page starts again from 0.
- In some story scenes, the picture stops if a monster blocks the way. Then start the game again and load your save. The original does this too.
- Some key names on the key settings page are in English, for example `Kp 1` and `Asterisk`.

## Changelog

### 0.1.17 (2026-12-23)
- The game shows all dialog and text, with no empty boxes for missing characters.
- Saves are compatible: not confirmed

### 0.1.16 (2026-12-23)
- The game speed agrees with the original.
- Paid features of the original are free.
- The event scripts were compared with the original.

### 0.1.14 to 0.1.15 (2026-12-23)
- New save page: 3 save slots, 1 autosave slot, and a small picture for each slot.
- You can export and import save files.
- The game keeps a backup of each save and checks it.
- The advertisements and the SMS billing of the original are removed.
- The web version pauses and autosaves when its window loses focus.

### 0.1.12 to 0.1.13 (2026-12-22)
- New touch keys, settings page, key binding page, and layout page for the touch keys.
- New game speed from 1x to 4x.
- The web version plays music again.

### 0.1.3 to 0.1.9 (2026-12-14 to 2026-12-15)
- The music loop has no gap. The hit sound is quieter.
- Some map tiles no longer show over a black screen in a scene.

### 0.1.0 to 0.1.2 (2026-12-14)
- First packages. New application icon. The web version starts in a browser.

## Third-party licenses

Godot (MIT) and the Fusion Pixel 12px font (SIL OFL 1.1). The packages of this version do not contain the full license texts.
